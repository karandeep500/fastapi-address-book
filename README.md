# Address Book API

A simple and clean **Address Book REST API** built using **FastAPI** and **SQLite**.
The application allows users to create, update, delete, and query addresses based on geographic distance.

## Features
- CRUD operations for addresses
- Latitude & longitude validation
- Distance-based address search (Haversine formula)
- SQLite database
- Swagger UI documentation

## Tech Stack
- Python 3.10+
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Uvicorn

## Project Structure
address-book-api/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── utils.py
│   └── logging_conf.py
├── requirements.txt
└── README.md

## Setup (macOS)
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

## Run
uvicorn app.main:app --reload

Swagger UI:
http://127.0.0.1:8000/docs

## License
MIT
