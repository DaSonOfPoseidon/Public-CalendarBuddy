# Consultation Crusher - Demo Version

**⚠️ IMPORTANT: This is a demonstration/example version of a proprietary task automation tool. Internal systems, authentication endpoints, and business-specific logic have been removed or redacted.**

This tool demonstrates automated task extraction, processing, and completion workflows using modern web automation and classification techniques.

---

## 🎯 Purpose of This Demo

This repository showcases:
- **Web scraping patterns** for task management systems
- **Job classification algorithms** using fuzzy string matching
- **Automated form completion** with detailed note generation
- **Session management** with persistent browser state
- **Progress tracking** with comprehensive logging systems
- **Task processing pipelines** with error handling and recovery

---

## Overview (Demo Features)

- **Task Extraction**: Demonstrates automated loading of due tasks from web systems
- **Classification Logic**: Shows fuzzy matching for job type categorization (Free/Billable/Unknown)
- **Summary Generation**: Automated dispatch summary creation from linked work orders
- **Form Automation**: Automated task completion with generated notes
- **Session Persistence**: Browser state management across runs
- **Comprehensive Logging**: Detailed progress tracking with timestamps

---

## Demo Architecture

- **Headless Browser Automation** using Playwright for web interaction demonstrations
- **Environment-based Configuration** with secure credential management patterns
- **Dynamic Popup Handling** for modal dialogs and overlay dismissal
- **Fuzzy Classification** using RapidFuzz for robust job type matching
- **HTML Processing** with sanitization for clean summary generation
- **Error Recovery** with debugging helpers for troubleshooting

---

## Demo Workflow

1. **Setup & Configuration**  
   - Review `.env` file structure in `Misc` directory
   - Examine credential management patterns

2. **Launch Process** (Demo Only)  
   - Run `backend.py` to see the automation framework
   - **Note**: Will not connect to real systems in demo mode

3. **Processing Pipeline** (Conceptual)  
   - Session restoration or credential-based login
   - Task extraction with filtering logic
   - Job type classification using fuzzy matching
   - Summary generation from linked resources
   - Automated form completion and task finalization

---

## Demo Configuration

- **Environment Variables**: `.env` file demonstrates secure storage patterns
  - `USERNAME`, `PASSWORD` for authentication (placeholders)
- **Browser Management**: Automatic Playwright Chromium installation
- **Logging System**: Timestamped logs to `logs/consultation_log.txt`
- **Classification Rules**: Fuzzy matching patterns for job categorization

---

## Requirements

- Python 3.10+
- Dependencies in `requirements.txt`:
  - `playwright` (web automation)
  - `python-dotenv` (configuration management)
  - `rapidfuzz` (fuzzy string matching)
  - `tqdm` (progress bars)
  - `pandas`, `numpy`, `openpyxl` (optional data processing)

---

## Demo Limitations

🚫 **This demo version will not function as a complete application because:**
- Internal task management URLs have been replaced with `inside.example.com` placeholders
- Authentication systems are non-functional without real endpoints
- Task classification rules are generalized examples
- Summary generation logic requires actual work order systems
- Business-specific workflow logic has been removed

---

## Learning Opportunities

1. **Web Automation**: Study Playwright patterns for complex web application interaction
2. **Classification Systems**: Examine fuzzy matching techniques for automated categorization
3. **Session Management**: Learn browser state persistence and login handling
4. **Form Automation**: Review automated form filling and submission patterns
5. **Error Handling**: Study robust exception handling in web automation contexts
6. **Logging Systems**: Understand comprehensive progress tracking and debugging

---

## Adaptation Guidelines

- Replace `inside.example.com` with your actual internal system URLs
- Implement your authentication logic in the login functions
- Customize job classification rules for your specific task types
- Adapt summary generation logic for your work order format
- Configure logging paths and formats for your environment

---

## Development Patterns Demonstrated

- **Synchronous Playwright API** wrapped in Python classes for state management
- **Centralized Logging** via custom logging functions with file and console output
- **Configuration-Driven** operation with environment variable management
- **Modular Design** with separation of concerns for different automation tasks
- **Error Recovery** with graceful failure handling and debugging information

---

## Notable Features

- **Popup Dismissal** automated handling of modal dialogs and overlays
- **Progress Tracking** with detailed status updates during processing
- **Task Filtering** consultation-specific task extraction with date filtering
- **HTML Sanitization** clean text extraction from web content
- **Session Persistence** login state preservation across runs
- **Configurable Timeouts** for handling slow network or UI delays

---

## CLI Support

- `--version` flag for version information display
- `--update` stub for future update functionality integration
- Command-line argument parsing for operational flexibility

---

## Legal & Disclaimer

This is a **demonstration version** of proprietary task automation software. The code structure, automation patterns, and classification techniques are provided for educational purposes. Proprietary business logic, internal system URLs, and authentication mechanisms have been removed.

**No warranties provided. This tool is intended for learning purposes. Adapt responsibly for your specific automation requirements.**

---

## Contact

For questions about the automation patterns, classification techniques, or architecture demonstrated here, please submit a GitHub Issue.