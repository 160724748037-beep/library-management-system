library = []

def add_book():
    book = input("Enter book name: ")
    library.append(book)
    print("Book added successfully!\n")


def view_books():
    if len(library) == 0:
        print("No books available\n")
        return

    print("\nAvailable Books:")
    for b in library:
        print("-", b)


def borrow_book():
    book = input("Enter book name to borrow: ")

    if book in library:
        library.remove(book)
        print("You borrowed the book\n")
    else:
        print("Book not available\n")


def return_book():
    book = input("Enter book name to return: ")
    library.append(book)
    print("Book returned successfully\n")


while True:
    print("\nLibrary Menu")
    print("1. Add Book")
    print("2. View Books")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        borrow_book()

    elif choice == "4":
        return_book()

    elif choice == "5":
        print("Thank you for using library system")
        break

    else:
        print("Invalid choice")
