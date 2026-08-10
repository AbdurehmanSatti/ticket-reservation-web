# Online Ticket Reservation System — Full-Stack Web Version

A web-based rebuild of a 3rd-semester C++ Data Structures & Algorithms project, reimplemented as a 
full-stack application with real persistence. The original C++ console version lives in a separate 
repository: [dsa-ticket-reservation-system](https://github.com/AbdurehmanSatti/dsa-ticket-reservation-system).

## What's the same, what's new

The core logic — Circular Linked List (seats), Queue (waiting list), Stack (cancellations), and 
Binary Tree (ticket search) — is translated directly from the original C++ implementation into Python, 
preserving the same algorithms and structure.

New in this version:
- A real SQLite database, so bookings persist between runs (the original console version lost 
  everything on exit)
- A FastAPI backend exposing the reservation logic as a web API
- A browser-based frontend with live-updating panels for seats, the waiting list, and cancellations

## Tech Stack

- **Backend:** Python, FastAPI, SQLite
- **Frontend:** HTML, CSS, JavaScript, Tailwind CSS

## Project Structure

ticket-reservation-web/
├── README.md
├── backend/
│ ├── main.py
│ ├── data_structures.py
│ ├── database.py
│ ├── reservation_manager.py
│ └── requirements.txt
└── frontend/
├── index.html
├── style.css
└── script.js

## Setup Instructions

1. **Clone the repository**

git clone <your-repo-url>
cd ticket-reservation-web

2. **Set up the backend**

cd backend
pip install -r requirements.txt
uvicorn main:app --reload

This runs the API at `http://127.0.0.1:8000` and creates `reservations.db` automatically on first run.

3. **Open the frontend**
   Open `frontend/index.html` directly in your browser (with the backend running in a separate terminal)

## API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/book` | POST | Book a seat, or add to waiting list if taken |
| `/cancel/{seat_number}` | POST | Cancel a booked seat |
| `/reallocate` | POST | Assign the most recently cancelled seat to the next person waiting |
| `/seats` | GET | List all currently allocated seats |
| `/waiting-list` | GET | List everyone currently waiting |
| `/cancellations` | GET | List currently cancelled seats (stack order) |
| `/search/{seat_number}` | GET | Find who holds a given seat |

## Notes

Built as a personal follow-up project to demonstrate the same DSA concepts from the original coursework 
in a real, deployable full-stack format.

— Abdur Rehman