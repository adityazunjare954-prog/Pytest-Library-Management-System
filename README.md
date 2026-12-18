# Library Management System – Pytest Testing Suite

## Project Overview
A Python-based Library Management System with comprehensive
automated testing using Pytest.

## Features
- Add new books
- View all books
- Search books
- Update book information
- Delete books
- Borrow books
- Return books
- Input validation
- Error handling
- Automated unit testing

## Technology Stack
- Python
- SQLite
- Pytest
- Pytest-Cov
- Pytest-HTML
- GitHub Actions

## Project Structure
```text
Pytest-Library-Management-System/
│
├── library_system.py
├── main.py
├── conftest.py
├── pytest.ini
├── requirements.txt
├── README.md
├── .gitignore
│
├── tests/
│   └── test_library_system.py
│
└── .github/
    └── workflows/
        └── tests.yml
```

## Installation

```bash
python -m venv venv
```

Activate environment:

Windows:
```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Application

```bash
python main.py
```

## Run Tests

```bash
python -m pytest -v
```

## Generate Coverage Report

```bash
python -m pytest --cov=library_system --cov-report=term-missing --cov-fail-under=85
```

## Generate HTML Coverage Report

```bash
python -m pytest --cov=library_system --cov-report=html
```

Open:

```text
htmlcov/index.html
```

## Generate HTML Test Report

```bash
python -m pytest --html=report.html --self-contained-html
```

## Automation

GitHub Actions automatically executes tests when code is
pushed to the main or master branch.

## Author
Aditya Zunjare

## Project
Day 8 – Task 1: Unit Testing Suites with Pytest