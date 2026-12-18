import pytest
from library_system import create_database, add_book


@pytest.fixture
def db_path(tmp_path):
    database = str(tmp_path / "test_library.db")
    create_database(database)

    add_book(
        "Python Programming",
        "Aditya Zunjare",
        "ISBN-1001",
        database
    )

    return database