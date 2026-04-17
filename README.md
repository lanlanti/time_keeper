# Time Keeper

Simple GUI tool to track working hours. Saves clock-in/out times to a CSV file.

## Setup

**1. Check your Python version**
```bash
python3 --version
```

**2. Install tkinter (macOS with Homebrew Python only)**
```bash
brew install python-tk@3.14
```
Replace `3.14` with your actual Python version.

**3. Run the app**
```bash
python3 time_keeper.py
```

## Usage

| Button | Action |
|--------|--------|
| **Clock In** (green) | Starts a new time entry |
| **Clock Out** (red) | Ends the current entry and saves duration |

- If you restart the app while clocked in, it remembers your state.
- You cannot clock in twice without clocking out first.

## Output

Times are saved to `time_log.csv` in the same folder:

```
date,clock_in,clock_out,duration_minutes
2026-04-17,09:00:00,12:30:00,210.0
```
