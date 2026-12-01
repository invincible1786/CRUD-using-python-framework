print("Welcome to the library !!")

books = []

with open('book') as f:
    books = f.read().splitlines()

def ask():
    print("\nPress 1 for getting the list of books")
    print("Press 2 for adding book to the list")
    print("Press 3 for exit")
    option = input("hukum mere aaka\n")

    if option == "1":
        foldd()
    elif option == "2":
        add()
    elif option == "3":
        print("Goodbye!")
        with open('book', 'w') as f:
            for b in books:
                f.write(b + "\n")
        return
    else:
        print("Invalid input! Please enter 1, 2, or 3.")
        ask()


def foldd():
    print(books)
    ask()


def add():
    name = input("gimme the book name :} ")
    books.append(name)
    ask()

ask()