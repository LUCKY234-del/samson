from borrowbooks import borrow_book
TEST_BOOKS_INITIAL = ["Moby Dick", "1984", "Pride and Prejudice"]



def test_borrow_available_book():
    
    books = list(TEST_BOOKS_INITIAL)
    
    
    title_to_borrow = "1984"
    message = borrow_book(title_to_borrow, books)

    expected_message = f"You have borrowed '{title_to_borrow}'."
    assert message == expected_message, f"Expected message: {expected_message}, Got: {message}"
    
   
    assert title_to_borrow not in books, f"Book '{title_to_borrow}' should have been removed from the list."
    

    assert len(books) == 2, "List length should be 2 after borrowing one book."


def test_borrow_unavailable_book():
    books = list(TEST_BOOKS_INITIAL) 
    initial_length = len(books)
    
   
    title_to_borrow = "The Hobbit"
    message = borrow_book(title_to_borrow, books)
    
    
    expected_message = f"Sorry, '{title_to_borrow}' is not available."
    assert message == expected_message, f"Expected message: {expected_message}, Got: {message}"
    
    
    assert len(books) == initial_length, "The list should not change if the book is unavailable."
    


def test_borrow_from_empty_list():
    books = []
    initial_length = len(books)
    
    
    title_to_borrow = "Zen and the Art of Motorcycle Maintenance"
    message = borrow_book(title_to_borrow, books)
    
    
    expected_message = f"Sorry, '{title_to_borrow}' is not available."
    assert message == expected_message, f"Expected message: {expected_message}, Got: {message}"
    
   
    assert len(books) == 0, "The empty list should remain empty."



if __name__ == "__main__":
    test_borrow_available_book()
    test_borrow_unavailable_book()
    test_borrow_from_empty_list()
    
    print("\n✅ All tests passed successfully!")
    print("The borrow_book function works as expected.")