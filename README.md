Personal Notes and Receipts Manager

Project Description

A beginner Python project using Rizzbase as an encrypted database to store and retrieve personal notes and receipt information.

Features

- Save personal notes.
- Store receipt information.
- Retrieve saved records.
- Protect stored information using Rizzbase.

Technologies

- Python
- Rizzbase

Current Progress

- Successfully installed the Rizzbase Python SDK and engine.
- Created an encrypted Rizzbase database.
- Created separate sections for personal notes and receipts.
- Successfully saved and retrieved personal notes.
- Successfully saved and retrieved receipt information.
- Implemented handling for existing records by updating them.
- Improved how saved notes and receipts are displayed.

Developer

Computer Engineering Student
University of Uyo

Requirements

- Python 3.12 or later
- Rizzbase Engine

Installation

Clone this repository:
   ```bash
   git clone https://github.com/Freddy2p/personal-notes-receipts-manager.git
   cd personal-notes-receipts-manager
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```

 Rizzbase Engine Configuration

The Rizzbase Engine must be installed separately from the Python package.

On Windows PowerShell, set the engine path using:

```powershell
$env:RIZZBASE_BINARY="$env:USERPROFILE\.rizzbase\bin\rizzbase.exe"
```
If your engine is installed in a different location, replace the path with the correct location.

Running the Project

Run the program using:

```powershell
python notes_manager.py
```
On the first run, the program automatically creates the Rizzbase database if it does not already exist. On subsequent runs, it connects to the existing database and reuses the saved personal notes and receipts.

Enter your database passphrase when prompted.

