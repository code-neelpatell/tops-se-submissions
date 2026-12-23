# Write 'library_register.py' that starts with a list `shelf` of 8 fictional book titles and runs a while-loop menu with Show shelf, Issue a book and Exit. Issuing removes the typed title with `remove()`, and the program prints a message if the title is not on the shelf. Hint: `remove()` fails for a missing item, so check `if title in shelf:` first. Constraint: Do not use try/except.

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