class Book:
  def __init__(self,book_name,isbn,author):
    self.book_name = book_name
    self.author = author
    self.isbn = isbn
    self.avi = True

def __str__(self):
  status = "Availabe" if self.avi else "Browwed"
  return f"{self.book_name} by {self.author}| ISBN::{self.isbn}|status::{status}"

class Member:
  def __init__(self,name,member_id):
    self.name = name
    self.member_id = member_id

  def __str__(self):
    return f"{self.name}::ID{self.member_id}"
  
books = []
members = []

def add_books():
  book_name = input("Enter book title")
  author = input("Enter the authors name")
  isbn = input("Enter the books isbn")

  books.append(Book(book_name,author,isbn))
  print("____Book added!____")

def remove_books():
  isbn = input("Enter the isbn of the book you want to remove")
  
  if book in books:
    if book.isbn == isbn:
      books.remove(book)
      print("____book reomoved___")
      return
  
print("book not found")

def view_books():
  if not books:
    print("book not found")
  else:
    print("book libery")
    for book in books:
      print(books)

def add_members():
  name = input("Enter the new members name")
  member_id = input("Enter the member id")

  members.append(Member(name,member_id))

def view_member():
  if not members:
    print("No memebers")
  else:
    print("Members found")
    for member in members:
      print(member)

class Book:
    def __init__(self, book_name, author, isbn):
        self.name = book_name
        self.author = author
        self.isbn = isbn
        self.available = True

    def __str__(self):
        status = "Available" if self.available else "Borrowed"
        return f"{self.name} by {self.author} | ISBN: {self.isbn} | {status}"


class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id

    def __str__(self):
        return f"{self.name} | ID: {self.member_id}"


books = []
members = []


def add_books():
    title = input("Enter the book title: ")
    author = input("Enter the book author: ")
    isbn = input("Enter the book ISBN: ")

    books.append(Book(title, author, isbn))
    print("Book added successfully!")


def remove_book():
    isbn = input("Enter the ISBN of the book to remove: ")

    for book in books:
        if book.isbn == isbn:
            books.remove(book)
            print("Book removed successfully!")
            return

    print("Book not found.")


def view_books():
    if not books:
        print("No books available.")
    else:
        print("\nBooks in Library:")
        for book in books:
            print(book)



def add_member():
    name = input("Enter the member's name: ")
    member_id = input("Enter the member ID: ")

    for member in members:
        if member.member_id == member_id:
            print("A member with this ID already exists.")
            return

    members.append(Member(name, member_id))
    print("Member added successfully!")

while True:
    print("\n========== Library Management System ==========")
    print("1. Add Book")
    print("2. Remove Book")
    print("3. View Books")
    print("4. Add Member")
    print("5. View Members")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_books()

    elif choice == "2":
        remove_book()

    elif choice == "3":
        view_books()

    elif choice == "4":
        add_member()

    elif choice == "5":
        view_members()

    elif choice == "6":
        print("Thank you for using the Library Management System!")
        break

    else:
        print("Invalid choice. Please try again.")








