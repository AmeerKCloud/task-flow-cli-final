# task-flow-cli

A Python-based Command Line Interface (CLI) app where users add tasks, mark them done, track recurring habits, and save/load their data to a file — with a small stats report at the end.

Project Structure
taskflow/

├── main.py # entry point, menu loop, user I/O

├── task_utils.py # module: helper functions, constants

├── tasks.py # task classes (Task, RecurringTask)

└── data.txt # saved tasks (created at runtime)

## How to run

**Requirements:** Python 3.8 or newer. No extra packages are needed, since the app only uses Python's standard library.

1. Get the code:
   ```
   git clone https://github.com/<your-username>/task-flow-cli.git
   cd task-flow-cli
   ```
2. Start the app from inside the project folder:
   ```
   python main.py
   ```
   On Mac or Linux, use `python3 main.py` if `python` isn't found.

### How it works

The main menu has five options: add a task, list tasks, mark a task done, show stats, and exit.

- You can store up to 20 tasks. Each has a priority of low, medium or high, and can be one-time or recurring (daily or weekly).
- Your tasks are saved to `data.txt` **only when you choose Exit** from the main menu. Closing the window without exiting loses that session's changes.
- The next time you start the app, it loads your saved tasks automatically. If `data.txt` doesn't exist yet, it is created the first time you exit.
- `data.txt` is plain text, with one task per line and `|` between the fields, so you can open it in any text editor.
