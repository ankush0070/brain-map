import database

database.initialize_database()

# Create
note_id = database.create_note(
    "Python",
    "Learning Python and building projects."
)

print("Created note:", note_id)

# Read
notes = database.get_all_notes()
print("All notes:", notes)

# Update
database.update_note(
    note_id,
    "Python Basics",
    "Learning Python, SQLite and CustomTkinter."
)

print("Updated:", database.get_all_notes())

# Delete
database.delete_note(note_id)

print("After deletion:", database.get_all_notes())
