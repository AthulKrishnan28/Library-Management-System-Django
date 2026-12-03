# Library Management System

A web-based Library Management System developed using Python, Django, MySQL, HTML and CSS.

## Project Overview

This project helps manage library operations through a simple web interface. Users can manage books and members, issue and return books, and monitor overdue books.

## Technologies Used

- Python
- Django
- MySQL
- HTML
- CSS
- Git and GitHub

## Features

- User Registration and Login
- Dashboard with library statistics
- Add, Edit, Delete and View Books
- Manage Library Members
- Issue Books to Members
- Record Book Returns
- View Issued Books
- Track Overdue Books
- Django Admin Panel

## Database

MySQL database with the following main tables:

- Categories
- Books
- Members
- Loans

## Project Structure

```text
Library_Management_Website/
├── books/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   └── urls.py
├── library_project/
│   ├── settings.py
│   └── urls.py
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

1. Clone this repository:

   `git clone YOUR_GITHUB_REPOSITORY_URL`

2. Navigate to the project folder:

   `cd Library_Management_Website`

3. Create and activate a virtual environment.

4. Install the required packages:

   `pip install -r requirements.txt`

5. Create a `.env` file in the project root and configure your database credentials and Django secret key.

6. Create the MySQL database and configure the required tables.

7. Run the Django development server:

   `python manage.py runserver`

8. Open `http://127.0.0.1:8000/` in your browser.

## Developer

Developed as a learning project to practise Python, Django, MySQL and web development.