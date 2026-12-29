Personal Notes and Receipts Manager

Project Description

A beginner Python project using Rizzbase as an encrypted database to store, manage and retrieve personal notes and receipt information.

Features

- Add personal notes.
- Add receipt information.
- View all saved personal notes.
- View all saved receipts.
- Delete personal notes and receipts.
- Validate user input and prevent empty fields.
- Validate receipt amounts to ensure they are positive numbers.
- Protect stored information using Rizzbase.
- Interactive menu for easy navigation.

Technologies

- Python
- Rizzbase

Project Structure

- "notes_manager.py" – Main application and interactive menu.
- "validation.py" – Input and receipt amount validation functions.
- "test_script.py" – Automated tests for input validation.
- "requirements.txt" – Project dependencies.

Developer

Computer Engineering Student
University of Uyo

Requirements

- Python 3.12 or later.
- Rizzbase Python package (version 1.3.0).
- Rizzbase Engine.

Installation

Clone this repository:


```powershell
git clone https://github.com/Freddy2p/personal-notes-receipts-manager.git
cd personal-notes-receipts-manager
```

Create a virtual environment:

```powershell
python -m venv .venv
```
Activate the virtual environment and install the dependencies

```powershell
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

Run the application using:

```powershell
python notes_manager.py
```

Enter your database passphrase when prompted.

On the first run, the program creates the Rizzbase database if it does not already exist. On subsequent runs, it connects to the existing database and reuses saved personal notes and receipts.

Running Tests

Run the automated test script using:

```powershell
python test_script.py
```

The test script checks:

- Empty input validation.
- Invalid receipt amount validation.
- Zero and negative receipt amount validation.

Current Progress

- Successfully installed the Rizzbase Python SDK and engine.
- Upgraded the Rizzbase Python package to version 1.3.0.
- Created an encrypted Rizzbase database.
- Created separate sections for personal notes and receipts.
- Implemented an interactive menu.
- Implemented adding, viewing and deleting records.
- Added input validation.
- Created and successfully ran automated validation tests.

Project Status

Core application features, input validation, automated tests, and project documentation have been completed. The project has been tested and uploaded to GitHub.

## Test Results
Example test output:

```text
Testing input validation...
Test script is running successfully!
This field cannot be empty. Please try again.
Empty input validation test passed!
Please enter a valid number.
Receipt amount validation test passed!
Amount must be greater than zero.
Amount must be greater than zero.
Zero and negative amount test passed!
```