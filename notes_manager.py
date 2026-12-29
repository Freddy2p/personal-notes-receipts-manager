from getpass import getpass
from rizzbase import Rizzbase
from pathlib import Path
from validation import get_non_empty_input, get_valid_amount

        # Function to add a personal note
def add_note():
    print("\n===== ADD A PERSONAL NOTE =====")

    note_id = get_non_empty_input("Enter note ID: ")
    title = get_non_empty_input("Enter note title: ")
    message = get_non_empty_input("Enter note message: ")
    category = get_non_empty_input("Enter note category: ")

    note_data = {
        "title": title,
        "message": message,
        "category": category
    }

    db.create_yap(notes_lobby["id"], note_id, note_data)

    print("Personal note added successfully!")

    # Function to add a receipt
def add_receipt():
    print("\n===== ADD A RECEIPT =====")

    receipt_id = get_non_empty_input("Enter receipt ID: ")
    item = get_non_empty_input("Enter item name: ")
    amount = get_valid_amount()
    date = get_non_empty_input("Enter purchase date: ")
    store = get_non_empty_input("Enter store name: ")

    receipt_data = {
        "item": item,
        "amount": amount,
        "date": date,
        "store": store
    }

    db.create_yap(receipts_lobby["id"], receipt_id, receipt_data)

    print("Receipt added successfully!")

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

# Function to display all personal notes
def view_notes():
    notes = db.list_yaps(notes_lobby["id"])

    if not notes:
        print("\nNo personal notes found.")
        return

    print("\n===== ALL PERSONAL NOTES =====")

    for record in notes:
        print("\nID:", record["id"])
        print("Title:", record["data"]["title"])
        print("Message:", record["data"]["message"])
        print("Category:", record["data"]["category"])


# Function to display all receipts
def view_receipts():
    receipts = db.list_yaps(receipts_lobby["id"])

    if not receipts:
        print("\nNo receipts found.")
        return

    print("\n===== ALL RECEIPTS =====")

    for record in receipts:
        print("\nID:", record["id"])
        print("Item:", record["data"]["item"])
        print("Amount:", record["data"]["amount"])
        print("Date:", record["data"]["date"])
        print("Store:", record["data"]["store"])


# Function to delete a record
def delete_record():
    print("\n1. Delete a personal note")
    print("2. Delete a receipt")

    choice = input("Choose a record type: ").strip()

    if choice == "1":
        lobby = notes_lobby
    elif choice == "2":
        lobby = receipts_lobby
    else:
        print("Invalid choice.")
        return

    records = db.list_yaps(lobby["id"])

    if not records:
        print("No records found.")
        return

    print("\nAvailable records:")

    for record in records:
        print("ID:", record["id"])

    record_id = input("Enter the record ID to delete: ").strip()

    selected_record = next(
        (record for record in records
         if record["id"] == record_id),
        None
    )

    if selected_record is None:
        print("Record not found.")
        return

    confirmation = input(
        "Are you sure you want to delete this record? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":
        db.delete_yap(lobby["id"], record_id)
        print("Record deleted successfully!")
    else:
        print("Deletion cancelled.")

# Main menu
def main_menu():
    while True:
        print("\n===== PERSONAL NOTES AND RECEIPTS MANAGER =====")
        print("1. View all personal notes")
        print("2. View all receipts")
        print("3. Delete a record")
        print("4. Add a personal note")
        print("5. Add a receipt")
        print("6. Exit")
        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            view_notes()
        elif choice == "2":
            view_receipts()
        elif choice == "3":
            delete_record()
        elif choice == "4":
            add_note()
        elif choice == "5":
            add_receipt()
        elif choice == "6":
            print("Thank you for using the manager!")
            break
        else:
            print("Invalid choice. Please select 1, 2, 3, 4, 5 or 6.")
main_menu()