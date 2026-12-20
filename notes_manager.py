from getpass import getpass
from rizzbase import Rizzbase
from pathlib import Path

# Ask for the database password
password = getpass("Enter your database passphrase: ")

# Connect to our project database
database_path = Path("./notes_project.rizz")
db = Rizzbase(str(database_path), password)

# Create the database if it does not already exist
if not database_path.exists():
    db.create("Personal Notes and Receipts Manager")
    print("Database created successfully!")

# Create the database
#db.create("Personal Notes and Receipts Manager")

print("Connected to database successfully!")
# Check existing sections in the database
existing_lobbies = db.list_lobbies()

# Find the personal notes section
notes_lobby = next(
    (lobby for lobby in existing_lobbies
     if lobby["name"] == "personal_notes"),
    None
)

if notes_lobby is None:
    notes_lobby = db.create_lobby("personal_notes")
    print("Personal notes section created!")
else:
    print("Personal notes section already exists.")

# Find the receipts section
receipts_lobby = next(
    (lobby for lobby in existing_lobbies
     if lobby["name"] == "receipts"),
    None
)

if receipts_lobby is None:
    receipts_lobby = db.create_lobby("receipts")
    print("Receipts section created!")
else:
    print("Receipts section already exists.")

# Create our first receipt
receipt = {
    "item": "Wireless Mouse",
    "amount": 8500,
    "date": "2026-12-19",
    "store": "Tech Store"
}

# Save or update the receipt
try:
    db.create_yap(
        receipts_lobby["id"],
        "mouse_receipt",
        receipt
    )
    print("Receipt saved successfully!")

except Exception as error:
    if "already exists" in str(error).lower():
        db.update_yap(
            receipts_lobby["id"],
            "mouse_receipt",
            receipt
        )
        print("Receipt updated successfully!")
    else:
        raise

# Retrieve the saved receipt from Rizzbase
saved_receipt = db.get_yap(
    receipts_lobby["id"],
    "mouse_receipt"
)

print("\nRetrieved receipt:")
print("Item:", saved_receipt["item"])
print("Amount:", saved_receipt["amount"])
print("Date:", saved_receipt["date"])
print("Store:", saved_receipt["store"])

# Create our first personal note
note = {
    "title": "Groceries",
    "message": "Remember to buy rice, beans and milk.",
    "category": "Shopping"
}

# Save or update the personal note


try:
    db.create_yap(
        notes_lobby["id"],
        "groceries_note",
        note
    )
    print("Personal note saved successfully!")

except Exception as error:
    if "already exists" in str(error).lower():
        db.update_yap(
            notes_lobby["id"],
            "groceries_note",
            note
        )
        print("Personal note updated successfully!")
    else:
        raise
# Retrieve the saved note from Rizzbase
saved_note = db.get_yap(
    notes_lobby["id"],
    "groceries_note"
)

print("\nRetrieved personal note:")
print("Title:", saved_note["title"])
print("Message:", saved_note["message"])
print("Category:", saved_note["category"])

