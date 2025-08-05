#!/usr/bin/env python3
# ~/calendarbuddy_proxy/app.py

import os
import time
import jwt        # PyJWT[crypto]
import requests
import datetime
from flask import Flask, jsonify, abort, request

app = Flask(__name__)

if os.getenv('GH_APP_PRIVATE_KEY_PATH'):
    with open(os.getenv('GH_APP_PRIVATE_KEY_PATH')) as f:
        os.environ['GH_APP_PRIVATE_KEY'] = f.read()


USERS_FILE = "allowed_users.txt"

# Store: {user: {'token': ..., 'expires_at': ...}}
TOKEN_CACHE = {}

GH_APP_ID              = os.getenv("GH_APP_ID")
GH_APP_INSTALLATION_ID = os.getenv("GH_APP_INSTALLATION_ID")
GH_APP_PRIVATE_KEY     = os.getenv("GH_APP_PRIVATE_KEY")

if not (GH_APP_ID and GH_APP_INSTALLATION_ID and GH_APP_PRIVATE_KEY):
    raise RuntimeError(
        "Must set GH_APP_ID, GH_APP_INSTALLATION_ID, and GH_APP_PRIVATE_KEY in env"
    )


# Build a GitHub App JWT
def make_jwt() -> str:
    now = int(time.time())
    payload = {
        "iat": now,
        "exp": now + 600, # 10 minutes
        "iss": int(GH_APP_ID)
    }
    token = jwt.encode(
        payload,
        GH_APP_PRIVATE_KEY,
        algorithm="RS256"
    )
    # PyJWT>=2 returns a str; PyJWT<2 returns bytes
    return token if isinstance(token, str) else token.decode()


# Exchange JWT for an installation token
def get_installation_token():
    jwt_token = make_jwt()
    url = (
        f"https://api.github.com/app/installations/"
        f"{GH_APP_INSTALLATION_ID}/access_tokens"
    )
    headers = {
        "Authorization": f"Bearer {jwt_token}",
        "Accept": "application/vnd.github+json"
    }
    resp = requests.post(url, headers=headers, timeout=10)
    if resp.status_code != 201:
        abort(resp.status_code, f"Token request failed: {resp.text}")
    data = resp.json()
    token = data["token"]
    # expires_at is in ISO format, convert to epoch seconds
    expires_at = data["expires_at"]
    expires_epoch = int(datetime.datetime.strptime(
        expires_at, "%Y-%m-%dT%H:%M:%SZ").timestamp())
    return token, expires_epoch


# Return a fresh installation token on /token endpoint

@app.route("/token", methods=["GET"])
def token_endpoint():
    app.logger.info("Headers received:", dict(request.headers))
    unity_user = request.headers.get("X-KEY")
    app.logger.warning(f"Received UNITY_USER: {unity_user!r}")
    if not unity_user or not is_allowed_user(unity_user.lower()):
        app.logger.warning(f"Unauthorized access attempt: {unity_user!r}")
        abort(403, "Invalid UNITY_USER")

    now = int(time.time())
    cache_key = unity_user.lower()

    # Check for force_refresh flag (?force_refresh=1)
    force_refresh = request.args.get("force_refresh") in {"1", "true", "yes"}

    cache = TOKEN_CACHE.get(cache_key)
    if cache and cache['expires_at'] > now + 60 and not force_refresh:
        return jsonify(token=cache['token'], expires_in=cache['expires_at'] - now)

    token, expires_at = get_installation_token()
    TOKEN_CACHE[cache_key] = {
        'token': token,
        'expires_at': expires_at
    }
    return jsonify(token=token, expires_in=expires_at - now)

def load_allowed_users(filename=USERS_FILE):
    if not os.path.exists(filename):
        return set()
    with open(filename) as f:
        return {line.strip().lower() for line in f if line.strip()}

def is_allowed_user(user):
    allowed = load_allowed_users()
    return user in allowed

# Launch
if __name__ == "__main__":
    # Listen on all interfaces, port 5000
    # IRL this is running on a server with Caddy and dyanmic DNS
    app.run(host="0.0.0.0", port=5000)
