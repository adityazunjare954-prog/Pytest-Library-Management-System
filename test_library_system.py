import pytest

from library_system import (
    create_database,
    validate_book,
    add_book,
    get_all_books,
    get_book,
    search_books,
    update_book,
    delete_book,
    borrow_book,
    return_book,
    LibraryError,
    BookNotFoundError,
    ValidationError
)


# 1. Database tests

def test_database_creation(tmp_path):
    db = str(tmp_path / "new.db")
    assert create_database(db) is True


# 2. Input validation tests

def test_valid_book_data():
    assert validate_book(
        "Python", "Aditya", "ISBN-101"
    ) is True


@pytest.mark.parametrize("title", ["", "   ", None, 123])
def test_invalid_title(title):
    with pytest.raises(ValidationError):
        validate_book(title, "Aditya", "ISBN-101")


@pytest.mark.parametrize("author", ["", "   ", None, 123])
def test_invalid_author(author):
    with pytest.raises(ValidationError):
        validate_book("Python", author, "ISBN-101")


@pytest.mark.parametrize("isbn", ["", "   ", None, 123])
def test_invalid_isbn(isbn):
    with pytest.raises(ValidationError):
        validate_book("Python", "Aditya", isbn)


# 3. Add book tests

def test_add_book(db_path):
    book_id = add_book(
        "Java Programming", "James", "ISBN-102", db_path
    )

    assert book_id > 0


def test_duplicate_isbn(db_path):
    with pytest.raises(ValidationError):
        add_book(
            "Another Book", "Another Author",
            "ISBN-1001", db_path
        )


def test_add_book_with_whitespace(db_path):
    book_id = add_book(
        "  Java  ", "  James  ", " ISBN-103 ", db_path
    )

    book = get_book(book_id, db_path)
    assert book["title"] == "Java"
    assert book["author"] == "James"


# 4. Get book tests

def test_get_all_books(db_path):
    books = get_all_books(db_path)

    assert len(books) == 1
    assert books[0]["title"] == "Python Programming"


def test_get_book_by_id(db_path):
    book = get_book(1, db_path)

    assert book["id"] == 1
    assert book["author"] == "Aditya Zunjare"


def test_get_invalid_book_id(db_path):
    with pytest.raises(BookNotFoundError):
        get_book(999, db_path)


@pytest.mark.parametrize("book_id", [0, -1, "abc", None])
def test_invalid_book_id(book_id, db_path):
    with pytest.raises(ValidationError):
        get_book(book_id, db_path)


# 5. Search tests

def test_search_book_by_title(db_path):
    results = search_books("Python", db_path)

    assert len(results) == 1
    assert results[0]["title"] == "Python Programming"


def test_search_book_by_author(db_path):
    results = search_books("Aditya", db_path)

    assert len(results) == 1


def test_search_no_result(db_path):
    results = search_books("Unknown", db_path)

    assert results == []


def test_search_empty_keyword(db_path):
    with pytest.raises(ValidationError):
        search_books("   ", db_path)


# 6. Update tests

def test_update_book(db_path):
    result = update_book(
        1, "Advanced Python", "Aditya",
        "ISBN-2001", db_path
    )

    assert result is True
    assert get_book(1, db_path)["title"] == "Advanced Python"


def test_update_duplicate_isbn(db_path):
    add_book("Java", "James", "ISBN-2002", db_path)

    with pytest.raises(ValidationError):
        update_book(
            1, "New Title", "New Author",
            "ISBN-2002", db_path
        )


def test_update_nonexistent_book(db_path):
    with pytest.raises(BookNotFoundError):
        update_book(
            999, "New", "Author", "ISBN-999", db_path
        )


# 7. Delete tests

def test_delete_book(db_path):
    assert delete_book(1, db_path) is True
    assert get_all_books(db_path) == []


def test_delete_nonexistent_book(db_path):
    with pytest.raises(BookNotFoundError):
        delete_book(999, db_path)


# 8. Borrow tests

def test_borrow_book(db_path):
    assert borrow_book(1, db_path) is True
    assert get_book(1, db_path)["available"] == 0


def test_borrow_already_borrowed_book(db_path):
    borrow_book(1, db_path)

    with pytest.raises(LibraryError):
        borrow_book(1, db_path)


# 9. Return tests

def test_return_book(db_path):
    borrow_book(1, db_path)

    assert return_book(1, db_path) is True
    assert get_book(1, db_path)["available"] == 1


def test_return_already_available_book(db_path):
    with pytest.raises(LibraryError):
        return_book(1, db_path)


def test_borrow_nonexistent_book(db_path):
    with pytest.raises(BookNotFoundError):
        borrow_book(999, db_path)


def test_return_nonexistent_book(db_path):
    with pytest.raises(BookNotFoundError):
        return_book(999, db_path)