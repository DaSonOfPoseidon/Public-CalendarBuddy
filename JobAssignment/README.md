# ASSigner - Demo Version

**⚠️ IMPORTANT: This is a demonstration/example version of a proprietary job assignment automation tool. Internal systems, authentication endpoints, and business-specific logic have been removed or redacted.**

This tool demonstrates automated email processing, job parsing, and web-based assignment workflows using modern Python automation techniques.

---

## 🎯 Purpose of This Demo

This repository showcases:
- **Email automation patterns** using IMAP for message processing
- **Multi-format data parsing** with contractor-specific parsing rules
- **Web automation workflows** using Playwright for form submission
- **Fuzzy matching algorithms** for name correction and data cleanup
- **GUI design patterns** with drag-and-drop and calendar components
- **Concurrent processing architecture** for efficient job handling

---

## Overview (Demo Features)

- **Email Integration**: Demonstrates IMAP-based email fetching and filtering
- **Format Parsing**: Shows multi-contractor schedule format handling
- **Job Assignment**: Web automation patterns for form-based job assignment
- **Data Validation**: Fuzzy matching for technician name correction
- **Report Generation**: HTML summary reports with automated opening
- **Session Management**: Browser state persistence and login handling

---

## Demo Architecture

- **Command-line Interface** for email fetching and batch processing
- **Drag-and-drop GUI** supporting Excel files and text input
- **Multi-format Parser** handling various contractor data formats
- **Playwright Integration** for automated web form submission
- **Intelligent Matching** using RapidFuzz for data correction
- **Comprehensive Logging** with organized output directories

---

## Demo Workflow

1. **Setup Configuration**  
   - Review `.env` file structure for credential management
   - Examine contractor mapping patterns in the code

2. **CLI Mode** (if configured)  
   - `python CLIrunner.py --date YYYY-MM-DD` demonstrates email processing
   - Shows batch processing and filtering patterns

3. **GUI Mode**  
   - `python ASSigner.py` launches interactive interface
   - Supports drag-and-drop file input and manual text entry
   - Demonstrates date selection and company filtering

4. **Processing Pipeline**  
   - Multi-format parsing based on contractor type
   - Fuzzy matching for technician name standardization
   - Automated job assignment via web form automation

---

## Demo Configuration

- **Environment Variables**: `.env` file demonstrates secure credential storage
  - `EMAIL_USER`, `EMAIL_PASS`, `IMAP_SERVER` for email access (examples)
  - `USERNAME`, `PASSWORD` for web system authentication (placeholders)
- **Contractor Mappings**: Editable parsing rules in the main code
- **Output Management**: Organized logging and report generation
- **Browser Management**: Automatic Playwright browser installation

---

## Requirements

- Python 3.8+
- Dependencies in `requirements.txt`:
  - `playwright` (web automation)
  - `python-dotenv` (configuration)
  - `pandas`, `openpyxl` (data processing)
  - `tkcalendar`, `tkinterdnd2` (GUI components)
  - `RapidFuzz` (fuzzy matching)
  - `python-dateutil`, `tqdm` (utilities)

---

## Demo Limitations

🚫 **This demo version will not function as a complete application because:**
- Internal job management system URLs have been removed/redacted
- Email server configurations are placeholder examples
- Authentication systems replaced with example.com references
- Contractor-specific parsing rules have been generalized
- Business logic for job assignment has been simplified

---

## Learning Opportunities

1. **Email Automation**: Study IMAP integration patterns for automated message processing
2. **Data Parsing**: Examine multi-format parsing strategies for varied input types
3. **Web Automation**: Learn Playwright patterns for complex form interactions
4. **Fuzzy Matching**: Understand name correction and data standardization techniques
5. **GUI Development**: Review tkinter patterns with modern UX components
6. **Concurrent Processing**: Study threading patterns for efficient job processing

---

## Adaptation Guidelines

- Configure your IMAP server settings in the `.env` file
- Replace placeholder authentication endpoints with your systems
- Customize contractor parsing rules for your specific data formats
- Implement your job assignment web forms in the Playwright automation
- Adjust fuzzy matching rules for your technician name database

---

## Development Patterns Demonstrated

- **Modular Architecture**: Clean separation of parsing, processing, and assignment logic
- **Error Handling**: Robust exception management for network and parsing failures
- **Progress Tracking**: User feedback during long-running batch operations
- **Session Persistence**: Browser login state management across operations
- **Configuration Management**: Environment-based credential and setting management

---

## Notable Features

- **Multi-threading Support** for concurrent job processing
- **Update Mode** for modifying existing assignments
- **Headless/Headed Browser** options for debugging and production use
- **Comprehensive Logging** with timestamped detailed logs
- **Interactive GUI** with drag-and-drop file handling
- **Automated Report Generation** with HTML output

---

## Legal & Disclaimer

This is a **demonstration version** of proprietary job assignment automation. The code structure, parsing techniques, and automation patterns are provided for educational purposes. Proprietary business logic, internal system URLs, and authentication mechanisms have been removed.

**No warranties provided. Adapt responsibly for your specific use cases.**

---

## Contact

For questions about the automation patterns, parsing techniques, or architecture demonstrated here, please submit a GitHub Issue.