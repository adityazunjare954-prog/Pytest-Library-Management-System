import sqlite3


class LibraryError(Exception):
    """Base exception for library operations."""


class BookNotFoundError(LibraryError):
    """Raised when a book does not exist."""


class ValidationError(LibraryError):
    """Raised when supplied book data is invalid."""


def create_database(db_path="library.db"):
    """Create the library database and books table."""
    with sqlite3.connect(db_path) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                isbn TEXT UNIQUE NOT NULL,
                available INTEGER NOT NULL DEFAULT 1
            )
        """)
    return True


def validate_book(title, author, isbn):
    """Validate book input."""
    if not isinstance(title, str) or not title.strip():
        raise ValidationError("Title cannot be empty.")

    if not isinstance(author, str) or not author.strip():
        raise ValidationError("Author cannot be empty.")

    if not isinstance(isbn, str) or not isbn.strip():
        raise ValidationError("ISBN cannot be empty.")

    return True


def add_book(title, author, isbn, db_path="library.db"):
    validate_book(title, author, isbn)
    create_database(db_path)

    try:
        with sqlite3.connect(db_path) as conn:
            cursor = conn.execute(
                "INSERT INTO books (title, author, isbn) VALUES (?, ?, ?)",
                (title.strip(), author.strip(), isbn.strip())
            )
            return cursor.lastrowid
    except sqlite3.IntegrityError:
        raise ValidationError("ISBN already exists.")


def get_all_books(db_path="library.db"):
    create_database(db_path)

    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT * FROM books ORDER BY id"
        ).fetchall()

    return [dict(row) for row in rows]


def get_book(book_id, db_path="library.db"):
    if not isinstance(book_id, int) or book_id <= 0:
        raise ValidationError("Book ID must be a positive integer.")

    create_database(db_path)

    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute(
            "SELECT * FROM books WHERE id = ?", (book_id,)
        ).fetchone()

    if row is None:
        raise BookNotFoundError("Book not found.")

    return dict(row)


def search_books(keyword, db_path="library.db"):
    if not isinstance(keyword, str) or not keyword.strip():
        raise ValidationError("Search keyword cannot be empty.")

    create_database(db_path)

    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """SELECT * FROM books
               WHERE title LIKE ? OR author LIKE ?""",
            (f"%{keyword.strip()}%", f"%{keyword.strip()}%")
        ).fetchall()

    return [dict(row) for row in rows]


def update_book(book_id, title, author, isbn, db_path="library.db"):
    validate_book(title, author, isbn)
    get_book(book_id, db_path)

    try:
        with sqlite3.connect(db_path) as conn:
            conn.execute(
                """UPDATE books
                   SET title = ?, author = ?, isbn = ?
                   WHERE id = ?""",
                (title.strip(), author.strip(), isbn.strip(), book_id)
            )
        return True
    except sqlite3.IntegrityError:
        raise ValidationError("ISBN already exists.")


def delete_book(book_id, db_path="library.db"):
    get_book(book_id, db_path)

    with sqlite3.connect(db_path) as conn:
        conn.execute("DELETE FROM books WHERE id = ?", (book_id,))

    return True


def borrow_book(book_id, db_path="library.db"):
    book = get_book(book_id, db_path)

    if book["available"] == 0:
        raise LibraryError("Book is already borrowed.")

    with sqlite3.connect(db_path) as conn:
        conn.execute(
            "UPDATE books SET available = 0 WHERE id = ?",
            (book_id,)
        )

    return True


def return_book(book_id, db_path="library.db"):
    book = get_book(book_id, db_path)

    if book["available"] == 1:
        raise LibraryError("Book is already available.")

    with sqlite3.connect(db_path) as conn:
        conn.execute(
            "UPDATE books SET available = 1 WHERE id = ?",
            (book_id,)
        )

    return True