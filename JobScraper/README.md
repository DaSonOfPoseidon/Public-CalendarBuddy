# Job Scraper — Demo Version

**⚠️ IMPORTANT: This is a demonstration/example version of a proprietary job management tool. Internal URLs, authentication systems, and business-specific logic have been removed or redacted.**

This tool demonstrates automated web scraping, job processing, and assignment workflows using modern Python automation libraries.

---

## 🎯 Purpose of This Demo

This repository showcases:
- **Web automation patterns** using Playwright for browser control
- **Multi-threaded scraping architecture** with configurable worker pools
- **GUI design patterns** with tkinter and drag-and-drop functionality
- **Data export workflows** to Excel and email integration
- **Job assignment algorithms** with geographic and capacity-based rules
- **Session persistence** and login state management

---

## Overview (Demo Features)

- **Calendar Scraping**: Demonstrates extracting job data from web-based calendar systems
- **Job Processing**: Shows patterns for parsing and categorizing job information
- **Assignment Logic**: Example algorithms for distributing work based on rules
- **Export Systems**: Excel generation and email notification patterns
- **Multi-threading**: Configurable concurrent processing examples
- **GUI Framework**: Complete tkinter interface with modern UX patterns

---

## Demo Architecture

- **GUI Interface** built with tkinter and drag-and-drop support
- **Playwright Browser Automation** for web scraping demonstrations
- **Configurable Processing Rules** showing job assignment pattern examples
- **Robust Data Parsing** of various input formats and structures
- **Integrated Logging and Progress Tracking** for operation monitoring
- **Automatic Browser Management** with session persistence examples

---

## Demo Workflow

1. **Launch Interface**  
   - Run `main.py` to see the GUI framework
   - Explore drag-and-drop and date picker components

2. **Configuration Patterns**  
   - Review `.env` file structure for credential management
   - Examine `spreader_config.json` for rule-based assignment logic

3. **Processing Examples**  
   - Study multi-threaded processing patterns in the codebase
   - Review data export and email notification frameworks

---

## Demo Configuration

- **Environment Setup**: `.env` file demonstrates credential storage patterns
  - `USERNAME`, `PASSWORD` for authentication (placeholders)
  - Email SMTP configuration examples
- **Rule Configuration**: `spreader_config.json` shows assignment algorithm patterns
- **Browser Management**: Automatic Playwright installation and session handling

---

## Requirements

- Python 3.10+
- Dependencies in `requirements.txt`:
  - `playwright` (web automation)
  - `tkinterdnd2`, `tkcalendar` (GUI components)
  - `pandas`, `openpyxl` (data processing)
  - `python-dotenv` (configuration)
  - `tqdm`, `RapidFuzz` (utilities)

---

## Demo Limitations

🚫 **This demo version will not function as a complete application because:**
- Internal web calendar URLs have been removed/redacted
- Authentication endpoints replaced with example.com placeholders
- Business-specific job classification logic has been generalized
- Proprietary assignment algorithms have been simplified
- Email and notification systems require your SMTP configuration

---

## Learning Opportunities

1. **Web Automation**: Study Playwright usage patterns for complex web interactions
2. **Concurrency Design**: Examine multi-threaded processing with asyncio integration
3. **GUI Development**: Learn modern tkinter patterns with drag-and-drop support
4. **Data Processing**: Review pandas/Excel export workflows
5. **Configuration Management**: Understand .env and JSON config file patterns
6. **Error Handling**: See robust exception handling in web automation contexts

---

## Adaptation Notes

- Replace placeholder URLs with your target web applications
- Implement your authentication logic in the browser automation sections
- Customize job parsing rules for your specific data formats
- Configure email settings for your SMTP provider
- Adjust assignment algorithms for your business requirements

---

## Development Patterns Demonstrated

- **Modular Design**: Separation of GUI, scraping, and processing logic
- **Session Management**: Browser state persistence across runs
- **Progress Tracking**: User feedback during long-running operations
- **Configuration-Driven**: JSON and .env file based customization
- **Error Recovery**: Graceful handling of network and parsing failures

---

## Legal & Disclaimer

This is a **demonstration version** of proprietary job management automation. The code structure, design patterns, and automation techniques are provided for educational purposes. Proprietary business logic, internal URLs, and authentication systems have been removed.

**No warranties provided. Use responsibly and adapt for your specific requirements.**

---

## Contact

For questions about the automation patterns or architecture demonstrated here, please submit a GitHub Issue.