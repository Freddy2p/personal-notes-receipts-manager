from getpass import getpass
from rizzbase import Rizzbase

# Ask for a private database password
password = getpass("Enter your database passphrase: ")

# Connect to our practice database
db = Rizzbase("./practice.rizz", password)

# Create the database
db.create("My First Rizzbase Project")

# Create a section for notes
lobby = db.create_lobby("personal_notes")

# Save our first note
db.create_yap(
    lobby["id"],
    "first_note",
    {"message": "I created my first Rizzbase database!"}
)

# Retrieve the saved note
saved_note = db.get_yap(lobby["id"], "first_note")

print("\nSaved note:")
print(saved_note)