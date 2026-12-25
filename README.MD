Quick Note Application

Project Description

Quick Note Application is a simple web application that allows users to create and save notes using a Python Flask backend and SQLite database.

Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- Fetch API

Features

- Create and save notes.
- Display all saved notes.
- Show newest notes first.
- Store notes permanently using SQLite.
- Reject empty notes using server-side validation.
- Update notes without refreshing the page.

API Endpoints

POST /notes

Saves a new note.

GET /notes

Returns all saved notes in JSON format.

Project Structure

QuickNoteApplication/
├── app.py
├── requirements.txt
├── README.md
└── templates/
    └── index.html

Installation

Install dependencies:

pip install -r requirements.txt

Run the Application

python app.py

Open your browser:

http://127.0.0.1:5000

Database

SQLite automatically creates a database named "notes.db" and a table named "notes".

Author

Quick Note Application – Internship Project