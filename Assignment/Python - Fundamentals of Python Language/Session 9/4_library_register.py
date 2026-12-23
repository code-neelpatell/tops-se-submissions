# Finish 'library_register.py' with a 'Sort shelf' option that first prints the titles from Z to A using `sorted(shelf, reverse=True)` without changing the shelf, then rearranges the stored shelf A to Z using `shelf.sort()`. Run one session using every option and paste the output as a comment at the end of the file. Hint: `sort()` returns None, so never write `shelf = shelf.sort()`.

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
    print(f"{book_index+1}. {shelf[book_index].title()}")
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
    print(f"{book_index+1}. {shelf[book_index].title()}")
    book_index += 1

# Remove last book
print()
print("---- REMOVE LAST BOOK ----")
if len(shelf) > 0:
    last_book_title = shelf.pop()
    print(f"Removed the last book: {last_book_title}.")
else:
    print("Shelf if empty!")

# Sort book shelf - Z to A
print()
print("---- BOOK SHELF : FROM Z-A ----")
shelf.sort(reverse=True)
book_index = 0
while book_index <= len(shelf)-1:
    print(f"{book_index+1}. {shelf[book_index].title()}")
    book_index += 1

# Sort book shelf - A to Z
print()
print("---- BOOK SHELF : FROM A-Z ----")
shelf.sort()
book_index = 0
while book_index <= len(shelf)-1:
    print(f"{book_index+1}. {shelf[book_index].title()}")
    book_index += 1

# Output:
# ==== WELCOME TO PAGE & CO. ====
# ---- BOOK SHELF----
# 1. Moonlight
# 2. Lost World
# 3. Dark Night
# 4. Blue Sky
# 5. Dream Land
# 6. Wild Fire
# 7. Magic Tree
# 8. Hidden Truth

# ---- ISSUE BOOK ----
# Enter book title: Moonlight
# Book successfully issued.

# ---- ADD BOOK ----
# Enter book title: Gray Shades
# At which position book should be (0 for top / else for end)? 5
# Book added successfully.

# ---- BOOK SHELF----
# 1. Lost World
# 2. Dark Night
# 3. Blue Sky
# 4. Dream Land
# 5. Wild Fire
# 6. Magic Tree
# 7. Hidden Truth
# 8. Gray Shades

# ---- REMOVE LAST BOOK ----
# Removed the last book: Gray Shades.

# ---- BOOK SHELF : FROM Z-A ----
# 1. Wild Fire
# 2. Magic Tree
# 3. Lost World
# 4. Hidden Truth
# 5. Dream Land
# 6. Dark Night
# 7. Blue Sky

# ---- BOOK SHELF : FROM A-Z ----
# 1. Blue Sky
# 2. Dark Night
# 3. Dream Land
# 4. Hidden Truth
# 5. Lost World
# 6. Magic Tree
# 7. Wild Fire