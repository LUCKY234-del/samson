def borrow_book(book_title, available_books):
    """
    Lets a user borrow a book from the library if it’s available.

    Args:
        book_title (str): The title of the book the user wants to borrow.
        available_books (list): A list of book titles currently available.

    Returns:
        str: A message indicating the result of the borrowing attempt.
    """
    
    if book_title in available_books:
        available_books.remove(book_title)
        return f"You have borrowed '{book_title}'."
    else:
        return f"Sorry, '{book_title}' is not available."




library_books = ["Moby Dick", "1984", "Pride and Prejudice"]
empty_list = []

print("--- Test 1: Borrowing an Available Book ---")
print(f"List BEFORE borrowing: {library_books}")
message_1 = borrow_book("1984", library_books)

print(f"Message: {message_1}")
print(f"List AFTER borrowing: {library_books}")

print("\n--- Test 2: Borrowing an Unavailable Book ---")
message_2 = borrow_book("The Hobbit", library_books)

print(f"Message: {message_2}")
print(f"List (should be unchanged): {library_books}")

print("\n--- Test 3: Borrowing from an Empty List ---")
message_3 = borrow_book("Any Book", empty_list)

print(f"Message: {message_3}")
print(f"Empty list (should be unchanged): {empty_list}")