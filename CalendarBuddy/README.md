# CalendarBuddy Launcher — Demo Version

**⚠️ IMPORTANT: This is a demonstration/example version of an internal automation suite. Sensitive business information, API endpoints, and proprietary system references have been removed or redacted.**

A centralized graphical launcher and updater designed to efficiently manage internal automation tools within a corporate environment.

---

## 🎯 Purpose of This Demo

This repository demonstrates:
- **Multi-application launcher architecture** with centralized GUI management
- **Automated update system** using GitHub releases and external updater executable
- **Credential management** with keyring integration and .env file configuration
- **Child process management** and inter-application communication patterns
- **Modular Python application design** with shared utilities and logging

---

## Overview

CalendarBuddy provides a simple graphical interface to manage and launch several internal automation tools, including:

- **ASSigner** — Automated job assignment tool (demo version)
- **JobScraper** — Job calendar scraper and updater (demo version)
- **ButterKnife** — Job spreader/reassignment tool (demo version) 
- **ConsultationCrusher** — Consultation task processor (demo version)

---

## Demo Features

- **Unified GUI Launcher** — Launch all automation tools from a single interface
- **Centralized Credential Management** — Configure `USERNAME`, `PASSWORD`, `EMAIL_RECIPIENTS` via launcher UI
- **Automated Environment Setup** — Downloads dependencies and app binaries on demand
- **CI/CD Update Process** — Updates managed via GitHub Actions and Releases
- **Detailed Logging** — Each app logs to dedicated files for auditing
- **GitHub Integration** — Demonstrates private repository authentication patterns

---

## Configuration & Environment (Demo)

- The `.env` file structure demonstrates credential storage patterns:
  - `USERNAME` and `PASSWORD` for authentication (placeholders)
  - `EMAIL_RECIPIENTS` for notification lists (examples)
  - `GITHUB_TOKEN` for accessing releases (configure with your token)
- Replace `YOUR_GITHUB_USERNAME` throughout the codebase with your actual GitHub username
- Update `TOKEN_ENDPOINT` in calendarbuddy.py with your token service URL

---

## Requirements

- Python 3.10+
- Dependencies in `requirements.txt`:
  - `tkinter`, `requests`, `keyring`
  - Additional dependencies for child applications

---

## Demo Limitations

🚫 **This demo version will not work out-of-the-box because:**
- Internal API endpoints have been redacted (`TOKEN_ENDPOINT = "REDACTED"`)
- Business-specific domain references have been replaced with examples
- Authentication systems are stripped down to demonstrate patterns only
- Child applications require configuration for your specific use case

---

## Usage for Learning/Adaptation

1. **Study the Architecture**: Examine how the launcher manages multiple child applications
2. **Credential Patterns**: Review keyring integration and .env file management
3. **Update Mechanism**: Understand the external updater pattern for live application updates
4. **GUI Design**: Learn from the tkinter interface and user interaction patterns
5. **Adapt for Your Needs**: Replace placeholder endpoints and authentication with your systems

---

## Development Notes

- The launcher uses `tkinter` for UI and `subprocess` for child process management
- Version tracking and updates handled via GitHub API integration
- External `Updater.exe` safely replaces running executables during updates
- Modular design allows easy addition of new child applications

---

## Legal & Disclaimer

This is a **demonstration version** of proprietary internal automation tools. The code structure and patterns are provided for educational purposes. Sensitive business logic, API endpoints, and proprietary system integrations have been removed.

**No warranties provided. Adapt responsibly for your own use cases.**

---

## Contact

For questions about this demo or the architectural patterns shown, please submit a GitHub Issue.