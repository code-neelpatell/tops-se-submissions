# Add an 'Add book' option to 'library_register.py' that asks for a title and a position: typing 0 puts the title at the top of the shelf using `insert(0, title)`, and any other number puts it at the end using `append()`. Show the shelf after the change.

# Variable containing all books title
shelf = [
    "moonlight",
    "lost world",
    "dark night",
    "blue sky",
    "dream land",
    "wild fire",
    "magic tree",
    "hidden truth"
]

# Display heading
print("==== WELCOME TO PAGE & CO. ====")

# Display available books
print("---- BOOK SHELF----")
book_index = 0
while book_index <= len(shelf)-1:
    print(f"{book_index+1}. {shelf[book_index].capitalize()}")
    book_index += 1

# Issue book
print()
print("---- ISSUE BOOK ----")
book_title = input("Enter book title: ")

if book_title.lower() in shelf:
    shelf.remove(book_title.lower())
    print("Book successfully issued.")
else:
    print(f"No book found with title: {book_title}!")

# Add book
print()
print("---- ADD BOOK ----")
new_book_title = input("Enter book title: ")
if new_book_title.lower() in shelf:
    print(f"Book with title \"{new_book_title}\" already exists!")
else:
    book_position = int(input("At which position book should be (0 for top / else for end)? "))
    if book_position == 0:
        shelf.insert(0, new_book_title)
    else:
        shelf.append(new_book_title)
    print("Book added successfully.")

# Show updated book shelf
print()
print("---- BOOK SHELF----")
book_index = 0
while book_index <= len(shelf)-1:
    print(f"{book_index+1}. {shelf[book_index].capitalize()}")
    book_index += 1
