books = []


def add_book():
    book = input("Enter Book Name: ")
    books.append(book)
    print("Book Added Successfully")


def display_books():
    if books:
        print("\nAvailable Books:")
        for book in books:
            print(book)
    else:
        print("No Books Available")


def search_book():
    book = input("Enter Book Name: ")
    if book in books:
        print("Book Found")
    else:
        print("Book Not Found")


while True:
    print("\n1. Add Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        add_book()
    elif choice == 2:
        display_books()
    elif choice == 3:
        search_book()
    elif choice == 4:
        break
    else:
        print("Invalid Choice")
