from library_system import (
    create_database,
    add_book,
    get_all_books,
    search_books,
    LibraryError
)


def main():
    create_database()

    try:
        books = get_all_books()

        if not books:
            add_book(
                "Python Programming",
                "Aditya Zunjare",
                "ISBN-1001"
            )

        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")

        for book in get_all_books():
            status = "Available" if book["available"] else "Borrowed"

            print(f"""
ID: {book['id']}
Title: {book['title']}
Author: {book['author']}
ISBN: {book['isbn']}
Status: {status}
-----------------------------""")

        keyword = input("Search book (or press Enter to skip): ")

        if keyword.strip():
            results = search_books(keyword)

            print("\nSearch Results:")
            for book in results:
                print(book)

    except LibraryError as error:
        print("Library Error:", error)


if __name__ == "__main__":
    main()