import sys
import os
import subprocess
import threading
import datetime
import json
import requests
import shutil
import keyring
import tempfile
import tkinter as tk
from tkinter import messagebox, simpledialog

__version__ = '0.2.5'  # Update this version as needed - 'major.minor.patch'

# Can we pass the username from this GUI to the child programs for the keyring access? Argparse is my first thought since we're rocking --version already

TOKEN_ENDPOINT = "REDACTED" # Replace with the actual token endpoint URL (token_gen.py)
GITHUB_OWNER = 'YOUR_GITHUB_USERNAME'
GITHUB_REPO = 'CalendarBuddy'

class CalendarBuddyError(Exception):
    """Base exception for CalendarBuddy app."""
    pass

class TokenAccessError(CalendarBuddyError):
    """Raised when the token endpoint fails."""
    pass

class InvalidUnityUserError(CalendarBuddyError):
    """Raised for invalid UNITY_USER."""
    pass

SERVICE = "CalendarBuddy"

APPS = {
    'ASSigner': {
        'label': 'Run Assigner',
        'repo': ('YOUR_GITHUB_USERNAME', 'JobAssignment'),
    },
    'JobScraper': {
        'label': 'Run Scraper',
        'repo': ('YOUR_GITHUB_USERNAME', 'JobScraper'),
    },
    'ButterKnife': {
        'label': 'Run Spreader',
        'repo': ('YOUR_GITHUB_USERNAME', 'JobScraper'),
    },
    'Updater': {
        'repo': ('YOUR_GITHUB_USERNAME', 'CalendarBuddy'),
    },
}

def get_github_token(force_refresh=False):
    # add check for creds in pw manager or keychain here
    unity_user = App.unity_user.get().strip()
    if not unity_user:
        root = tk.Tk()
        root.withdraw()
        unity_user = simpledialog.askstring(
            "Username Required",
            "Enter your Username to proceed:"
        )
        root.destroy()

        if not unity_user:
            messagebox.showerror("Missing UNITY_USER", "A Username is required to authenticate.")
            raise RuntimeError("UNITY_USER not set")

        # add save to keychain here

    url = TOKEN_ENDPOINT
    if force_refresh:
        url += "?force_refresh=1"

    resp = requests.get(
        url,
        headers={"X-KEY": unity_user.lower()},
        timeout=5
    )
    resp.raise_for_status()
    data = resp.json()
    return data["token"]

if getattr(sys, 'frozen', False):
    APP_DIR = os.path.dirname(sys.executable)
    RESOURCE_DIR = getattr(sys, '_MEIPASS', APP_DIR)
else:
    APP_DIR = os.path.dirname(os.path.abspath(__file__))
    RESOURCE_DIR = APP_DIR

MISC_DIR     = os.path.join(APP_DIR, "Misc")
BIN_DIR      = os.path.join(APP_DIR, "bin")
LOGS_DIR     = os.path.join(APP_DIR, "logs")
PYCACHE_DIR  = os.path.join(LOGS_DIR, "pycache")
VERSION_FILE = os.path.join(MISC_DIR, "versions.json")

# Embedded interpreter path for backwards compatibility
INTERPRETER = os.path.join(RESOURCE_DIR, "embedded_python", "python.exe")
if not os.path.isfile(INTERPRETER):
    INTERPRETER = sys.executable

BRANCH = "main"
SYSTEM = "CalendarBuddy"

# Ensure required directories exist
os.makedirs(MISC_DIR, exist_ok=True)
os.makedirs(LOGS_DIR, exist_ok=True)
os.makedirs(PYCACHE_DIR, exist_ok=True)
os.makedirs(BIN_DIR, exist_ok=True)

# Set Python cache prefix for compiled files
os.environ["PYTHONPYCACHEPREFIX"] = PYCACHE_DIR

GITHUB_TOKEN = get_github_token()

class App:
    def __init__(self, root):
        self.root = root
        root.title(f'CalendarBuddy Launcher v{__version__}')
        self.buttons = {}

        # Settings frame
        settings = tk.LabelFrame(root, text='Settings')
        settings.pack(fill='x', padx=10, pady=5)

        tk.Label(settings, text='UNITY_USER').grid(row=0, column=0, sticky='e', padx=5, pady=2)
        self.unity_user = tk.Entry(settings, width=40)
        self.unity_user.grid(row=0, column=1, padx=5, pady=2)

        tk.Label(settings, text='PASSWORD').grid(row=1, column=0, sticky='e', padx=5, pady=2)
        self.password = tk.Entry(settings, width=40, show='*')
        self.password.grid(row=1, column=1, padx=5, pady=2)

        save_btn = tk.Button(settings, text='Save Settings', command=self.save_settings)
        save_btn.grid(row=3, column=0, columnspan=2, pady=5)

        tk.Label(root, text='Select a program to run:').pack(pady=(10, 0))

        labels = [v.get('label') for v in APPS.values() if v.get('label') is not None] # Loads labels from the APPS dict, filtering out any without a label.

        for label in labels:
            btn = tk.Button(root, text=label, width=25,
                            command=lambda l=label: self.start_task(l))
            btn.pack(pady=5)
            self.buttons[label] = btn

        self.status = tk.StringVar(value='Ready')
        tk.Label(root, textvariable=self.status, anchor='w').pack(fill='x', padx=10, pady=(5,10))
        root.geometry('360x420')

    def save_settings(self):
        keyring.set_password(SYSTEM, self.unity_user.get().strip(), self.password.get().strip())
        messagebox.showinfo('Settings Saved', 'Creds have been saved to Keyring.')

    def set_buttons_state(self, enabled):
        for btn in self.buttons.values():
            btn.config(state=tk.NORMAL if enabled else tk.DISABLED)

    def start_task(self, label):
        self.set_buttons_state(False)
        self.status.set(f"Running '{label}'…")
        threading.Thread(target=self.worker, args=(label,), daemon=True).start()

    def worker(self, label):
        try:
            result = run_job(label)
            self.write_log(label, result)
            self.root.after(0, lambda msg=result: self.finish(True, msg))
        except Exception as exc:
            self.write_log(label, str(exc))
            self.root.after(0, lambda msg=str(exc): self.finish(False, msg))

    def finish(self, success, message):
        self.set_buttons_state(True)
        self.status.set('Ready')
        (messagebox.showinfo if success else messagebox.showerror)('Result', message)

    def write_log(self, label, message):
        safe_label = label.replace(" ", "_").lower()
        log_file = os.path.join(LOGS_DIR, f"{safe_label}.log")
        ts = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(f"[{ts}] {label}\n{message}\n\n")

def load_versions():
    """Load the per-app version cache from Misc/versions.json."""
    try:
        with open(VERSION_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}

def save_versions(versions):
    """Save the per-app version cache to Misc/versions.json."""
    try:
        with open(VERSION_FILE, "w", encoding="utf-8") as f:
            json.dump(versions, f, indent=2)
    except Exception as e:
        print(f"[Cache] Failed to write {VERSION_FILE}: {e}")

def get_stored_credentials(untity_user=None):
    # username is stored under the fixed key "unity_user"
    username = keyring.get_password(SERVICE, untity_user)
    if not username:
        return None, None
    pwd = keyring.get_password(SERVICE, username)
    return (username, pwd) if pwd else (None, None)

def store_credentials(username, password, untity_user=None):
    # save username under a fixed key…
    keyring.set_password(SERVICE, untity_user, username)
    # …and the password under the username key
    keyring.set_password(SERVICE, username, password)

def run_job(label) -> str:
    # 1) Map button label → app_name
    for app_name, meta in APPS.items():
        if meta.get("label") == label:
            break
    else:
        return f"[Error] Unknown label: {label}"
    
    # 2) Determine exe path
    exe_path = os.path.join(BIN_DIR, f"{app_name}.exe")

    # 3) Load version cache
    versions = load_versions()

    # 4) Download if missing (and cache the tag)
    downloaded_tag = None
    if not os.path.isfile(exe_path):
        tag, url = get_latest_release_info(app_name)
        if tag and url:
            if download_update(url, exe_path):
                print(f"[Download] {app_name} {tag} → {exe_path}")
                downloaded_tag = tag
                versions[app_name] = tag
                save_versions(versions)
            else:
                return f"[Download] Failed to download {app_name}"
        else:
            return f"[Download] No .exe asset found for {app_name}"

    # 5) Determine current_version
    if downloaded_tag:
        current_version = downloaded_tag
    else:
        current_version = versions.get(app_name)
        if current_version is None:
            current_version = get_child_version(exe_path)

    # 6) Self-update; maybe_update now returns True if it replaced & relaunched
    update_happened = False
    if current_version:
        update_happened = maybe_update(app_name, current_version)
        if update_happened:
            # refresh cache if GitHub tag changed
            latest_tag, _ = get_latest_release_info(app_name)
            if latest_tag and latest_tag != current_version:
                versions[app_name] = latest_tag
                save_versions(versions)
            return f"[Update] {app_name} replaced and launched"
    else:
        print(f"[Update] Could not determine version for {app_name}, skipping update.")

    # 7) Normal launch (only if no update was performed)
    try:
        subprocess.Popen([exe_path], cwd=APP_DIR)
        return f"{app_name} started, please wait for GUI to appear."
    except Exception as e:
        return f"[Launch] Failed to run {app_name}: {e}"

def get_child_version(exe_path, timeout=30) -> str:
    if not os.path.isfile(exe_path):
        print(f"[Version] Executable not found: {exe_path}")
        return None

    if VERSION_FILE and os.path.exists(VERSION_FILE):
        cached_versions = load_versions()
        key = os.path.basename(exe_path).replace('.exe', '')
        cached_version = cached_versions.get(key)
        if cached_version:
            return cached_version
        # No cached version for this exe, fall through to subprocess

    try:
        result = subprocess.run(
            [exe_path, "--version"],
            capture_output=True,
            text=True,
            timeout=timeout
        )
        if result.returncode == 0:
            version = result.stdout.strip().splitlines()[0].strip()
            print(f"[Version] {os.path.basename(exe_path)} version: {version}")
            return version
        else:
            print(f"[Version] Non-zero exit from {exe_path} --version: {result.returncode}")
    except Exception as e:
        print(f"[Version] Error getting version from {exe_path}: {e}")

    return None

def get_latest_release_info(app_name: str):
    """
    Given an app_name (e.g. 'ASSigner' or 'CalendarBuddy'),
    look up its GitHub repo in APPS (or use the launcher repo if missing),
    then fetch /releases/latest and return (tag, download_url) or None, None if not found.
    """
    owner, repo = APPS.get(app_name, {}).get('repo', (GITHUB_OWNER, GITHUB_REPO))
    url = f"https://api.github.com/repos/{owner}/{repo}/releases/latest"
    headers = {}
    headers["Authorization"] = f"Bearer {GITHUB_TOKEN}"

    try:
        resp = requests.get(url, headers=headers, timeout=10)
        resp.raise_for_status()
    except requests.RequestException as e:
        raise TokenAccessError(f"Failed to access GitHub API: {e}")
    data = resp.json()
    tag_name = data.get("tag_name")

    for asset in data.get("assets", []):
        name = asset.get("name", "")
        base, ext = os.path.splitext(name)
        if ext.lower() == ".exe" and base.lower().startswith(app_name.lower()):
            asset_api_url = asset["url"] 
            return tag_name, asset_api_url
    return None, None

def download_update(url, dest_path):
    try:
        print(f"Downloading from: {url}")
        headers = {
            "Authorization": f"Bearer {GITHUB_TOKEN}",
            "Accept": "application/octet-stream"
        }
        with requests.get(url, headers=headers, stream=True, timeout=30) as r:
            print(f"Status code: {r.status_code}")
            r.raise_for_status()
            with open(dest_path, 'wb') as f:
                shutil.copyfileobj(r.raw, f)
        return True
    except Exception as e:
        print(f"[Update] Failed to download update: {e}")
        return False

def ensure_updater_installed():
    if getattr(sys, 'frozen', False):
        # If running as a frozen app, use the executable path
        updater_path = os.path.join(os.path.dirname(sys.executable), "bin", "Updater.exe")
    else:
        # If running as a script, use the script's directory
        updater_path = os.path.join(os.path.dirname(__file__), "bin", "updater.py")
    if not os.path.isfile(updater_path):
        tag, url = get_latest_release_info("Updater")
        if tag and url:
            if download_update(url, updater_path):
                print(f"[Setup] Updater.exe {tag} installed")
            else:
                print("[Setup] Failed to download Updater.exe")
        else:
            print("[Setup] No Updater.exe asset found")

def maybe_update(app_name, current_version, is_launcher=False) -> bool:
    """
    Returns True if an update was performed (and Updater.exe was run),
    False otherwise.
    """
    latest_version, download_url = get_latest_release_info(app_name)
    if not latest_version or not download_url:
        print(f"[Update] Could not find latest release info for {app_name}")
        return False

    def norm_ver(v): return v.lstrip('vV')
    if norm_ver(latest_version) <= norm_ver(current_version):
        print(f"[No Update] {app_name} is up to date ({current_version})")
        return False

    print(f"[Update] {app_name} update available: {current_version} → {latest_version}")

    app_dir = os.path.dirname(sys.executable) if getattr(sys, "frozen", False) else os.path.dirname(__file__)
    bin_folder = os.path.join(app_dir, "bin")
    os.makedirs(bin_folder, exist_ok=True)

    # paths for old/new exe
    if is_launcher:
        old_exe = os.path.join(app_dir, f"{app_name}.exe")
        new_exe = os.path.join(app_dir, f"{app_name}_update.exe")
    else:
        old_exe = os.path.join(bin_folder, f"{app_name}.exe")
        new_exe = os.path.join(bin_folder, f"{app_name}_update.exe")

    updater = os.path.join(bin_folder, "Updater.exe")

    # download the update
    if not download_update(download_url, new_exe):
        print("[Update] Failed to download update")
        return False

    print(f"[Update] Downloaded new version to {new_exe}")
    if not os.path.exists(updater):
        print(f"[Update] Updater.exe not found in {bin_folder}, cannot update now.")
        return False

    if is_launcher:
        # launcher: fire-and-exit so the file lock is released
        print(f"[Update] Launching Updater.exe to replace {old_exe}")
        subprocess.Popen([updater, old_exe, new_exe], cwd=bin_folder)
        print("[Update] Exiting launcher to allow update")
        sys.exit(0)
    else:
        # child: run updater synchronously and then return True
        try:
            print(f"[Update] Launching Updater.exe to replace {old_exe}")
            subprocess.run([updater, old_exe, new_exe], cwd=bin_folder, check=True)
            print(f"[Update] Replacement complete for {app_name}")
            return True
        except Exception as e:
            print(f"[Update] Error running Updater.exe: {e}")
            return False

if __name__ == '__main__':
    ensure_updater_installed() # This is what is triggering the Security Warning on every launch... (Fix would be to sign the exe i think, but that requires a code signing certificate)
    try:
        maybe_update('CalendarBuddy', __version__, True)
    except TokenAccessError as e:
        print(f"[Error] Failed to get access the API: {e}")
        GITHUB_TOKEN = get_github_token(force_refresh=True)
        try:
            maybe_update('CalendarBuddy', __version__, True)
        except CalendarBuddyError as e:
            print(f"[Error] Failed to update after refreshing token, continuing with current version: {e}")
    root = tk.Tk()
    App(root)
    root.mainloop()
