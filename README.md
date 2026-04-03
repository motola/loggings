# Logging Project

This project contains Python scripts for logging and log parsing, demonstrating how to use Python's built-in `logging` module and how to parse log files to analyze log levels.

## Project Structure

```
Logging/
├── log_parser.py       # Log file parser script
├── logger_file.py      # Logging setup and demonstration
├── app.log             # Generated log file output
├── stdout.log          # Standard output log
├── stdder.log          # Standard error log
└── __pycache__/        # Python cache directory
```

## Files Overview

### `logger_file.py`
Sets up Python logging with both console and file handlers.

**Features:**
- Configures logging with a custom format
- Logs at multiple levels: INFO, WARNING, ERROR, DEBUG, and CRITICAL
- Outputs logs to both console and `app.log` file
- Uses timestamp formatting (HH:MM:SS) in log messages

**Format:** `[LEVEL TIMESTAMP NAME] MESSAGE`

**Usage:**
```bash
python logger_file.py
```

### `log_parser.py`
Parses log files and generates statistics about log levels.

**Features:**
- Reads a log file from command-line argument
- Counts occurrences of each log level (INFO, WARNING, ERROR, DEBUG, CRITICAL)
- Displays results in a formatted table
- Supports custom log files as input

**Usage:**
```bash
python log_parser.py app.log
```

**Output Example:**
```
Level                    Count
_ _ _ _ _ _              _ _ _ _ _ _
INFO                     X
WARNING                  X
ERROR                    X
DEBUG                    X
CRITICAL                 X
```

## Log Levels

| Level | Purpose |
|-------|---------|
| **DEBUG** | Detailed information for debugging |
| **INFO** | General informational messages |
| **WARNING** | Warning messages for potential issues |
| **ERROR** | Error messages for serious issues |
| **CRITICAL** | Critical messages for very serious issues |

## Getting Started

1. **Generate logs:**
   ```bash
   python logger_file.py
   ```

2. **Parse the generated logs:**
   ```bash
   python log_parser.py app.log
   ```

## Learning Topics Covered

- Python's `logging` module configuration
- Log handlers (file and console)
- Log formatters
- Log level management
- File I/O and parsing
- Command-line arguments with `argparse`
