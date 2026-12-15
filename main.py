# AI Learning Assistant
# Version 1.0

import re


notes = []

def add_note():
    print("\n--- Add a New Note ---")

    title = input("Enter note title: ")
    content = input("Enter note content: ")
    category = input("Enter category: ")

    note = {
        "title": title,
        "content": content,
        "category": category
    }

    notes.append(note)

    print("\nNote added successfully!")

def view_notes():
    if not notes:
        print("No notes available.")
        return

    print("\n========== YOUR NOTES ==========")

    for note in notes:
        print("Title:", note["title"])
        print("Content:", note["content"])
        print("Category:", note["category"])
        print("--------------------------------")
# Call the function OUTSIDE its definition
def search_notes():
    if not notes:
        print("No notes available.")
        return

    keyword = input("Enter search keyword: ")

    found = False

    for note in notes:
        if keyword.lower() in note["title"].lower():
            print("\nTitle:", note["title"])
            print("Content:", note["content"])
            print("Category:", note["category"])
            found = True

    if not found:
        print("No matching notes found.")

def delete_note():
    if not notes:
        print("No notes available.")
        return

    title = input("Enter the title of the note to delete: ")

    found = False

    for note in notes:
        if note["title"].lower() == title.lower():
            notes.remove(note)
            found = True
            break

    if found:
        print("Note deleted successfully!")
    else:
        print("Note not found.")
def main_menu():
    while True:
        print("\n========== AI LEARNING ASSISTANT ==========")
        print("1. Add a note")
        print("2. View all notes")
        print("3. Search notes")
        print("4. Delete a note")
        print("5. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            add_note()

        elif choice == "2":
            view_notes()

        elif choice == "3":
            search_notes()

        elif choice == "4":
            delete_note()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

main_menu()
