def add_note():
    note = input("Enter your note: ")
    with open("notes.txt", "a") as file:
        file.write(note + "\n")
    print("Note added!")

def view_notes():
    try:
        with open("notes.txt", "r") as file:
            content = file.read()
            print("\n--- Notes ---")
            print(content)
    except FileNotFoundError:
        print("No notes found.")

def delete_notes():
    open("notes.txt", "w").close()
    print("All notes deleted.")

while True:
    print("\n--- File Tracking System ---")
    print("1. Add Note")
    print("2. View Notes")
    print("3. Delete Notes")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_note()
    elif choice == "2":
        view_notes()
    elif choice == "3":
        delete_notes()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
