# Student Management System

A web application built with Django and MySQL to manage student records.

## Features
- Login and logout
- Add, update and delete students
- Search student records
- Pagination
- Data stored in MySQL

## Tech Stack
Python, Django, MySQL, HTML, Bootstrap

## How to Run
1. Clone the repository
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `venv\Scripts\activate`
4. Install packages: `pip install -r requirements.txt`
5. Create a MySQL database named `student_db`
6. Put your MySQL password in `config/settings.py`
7. Run `python manage.py migrate`
8. Run `python manage.py createsuperuser`
9. Run `python manage.py runserver`
