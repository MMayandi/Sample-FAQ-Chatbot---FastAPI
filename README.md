# FAQ Chatbot CRUD API

A beginner-friendly REST API built with **FastAPI** to manage FAQ entries for a chatbot. Data is saved to a local `faqs.json` file, so it persists between restarts.

---

## Project Structure

```
Sample FAQ Chatbot - FastAPI/
├── main.py          # FastAPI app with all API routes
├── models.py        # Pydantic schema models
├── faqs.json        # Auto-created JSON file to store FAQ data
├── requirements.txt # Project dependencies
└── README.md        # This file
```

---

## Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the server
```bash
uvicorn main:app --reload
```

### 3. Open the interactive API docs
Visit: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## API Endpoints

| Method | Endpoint        | Description              |
|--------|-----------------|--------------------------|
| GET    | `/`             | Welcome message          |
| POST   | `/faqs`         | Create a new FAQ         |
| GET    | `/faqs`         | Get all FAQs             |
| GET    | `/faqs/{id}`    | Get a single FAQ by ID   |
| PUT    | `/faqs/{id}`    | Update a FAQ by ID       |
| DELETE | `/faqs/{id}`    | Delete a FAQ by ID       |

---

## Example Request & Response

### POST `/faqs`
**Request Body:**
```json
{
  "question": "What are your business hours?",
  "answer": "We are open Monday to Friday, 9 AM to 6 PM.",
  "category": "General"
}
```

**Response (201 Created):**
```json
{
  "id": 1,
  "question": "What are your business hours?",
  "answer": "We are open Monday to Friday, 9 AM to 6 PM.",
  "category": "General"
}
```

### PUT `/faqs/1`
**Request Body (only include fields to change):**
```json
{
  "answer": "We are open Monday to Saturday, 9 AM to 7 PM."
}
```

### DELETE `/faqs/1`
**Response:**
```json
{
  "message": "FAQ with id 1 has been deleted successfully."
}
```
