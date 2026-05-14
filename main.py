import json
import os
from fastapi import FastAPI, HTTPException
from models import FAQCreate, FAQUpdate, FAQResponse
from typing import List, Optional

app = FastAPI(
    title="FAQ Chatbot CRUD API",
    description="A simple API to manage FAQ entries for a chatbot.",
    version="1.0.0"
)

# Path to the JSON file that stores FAQ data
FAQ_FILE = "faqs.json"


# ---------- Helper Functions ----------

def load_faqs() -> list:
    """Load FAQs from the JSON file. Returns an empty list if file doesn't exist."""
    if not os.path.exists(FAQ_FILE):
        return []
    with open(FAQ_FILE, "r") as file:
        return json.load(file)


def save_faqs(faqs: list):
    """Save the current list of FAQs to the JSON file."""
    with open(FAQ_FILE, "w") as file:
        json.dump(faqs, file, indent=4)


def get_next_id(faqs: list) -> int:
    """Generate the next available ID based on existing FAQs."""
    if not faqs:
        return 1
    return max(faq["id"] for faq in faqs) + 1


def resolve_faq(faqs: list, faq_id: Optional[int], question: Optional[str]) -> dict | None:
    """
    Find a FAQ by ID or by question text (case-insensitive exact match).
    Returns the FAQ dict or None if not found.
    """
    if faq_id is not None:
        for faq in faqs:
            if faq["id"] == faq_id:
                return faq
    elif question is not None:
        question_lower = question.strip().lower()
        for faq in faqs:
            if faq["question"].strip().lower() == question_lower:
                return faq
    return None


def validate_lookup(faq_id: Optional[int], question: Optional[str]):
    """Ensure exactly one of faq_id or question is provided."""
    if faq_id is None and question is None:
        raise HTTPException(status_code=400, detail="Please provide either 'faq_id' or 'question'.")
    if faq_id is not None and question is not None:
        raise HTTPException(status_code=400, detail="Provide only one: 'faq_id' or 'question', not both.")


# ---------- API Routes ----------

@app.get("/")
def root():
    """Welcome message for the API."""
    return {"message": "Welcome to the FAQ Chatbot CRUD API!"}


@app.post("/faqs", response_model=FAQResponse, status_code=201)
def create_faq(faq: FAQCreate):
    """
    Create a new FAQ entry.
    - Provide a question, answer, and optional category.
    """
    faqs = load_faqs()
    new_faq = {
        "id": get_next_id(faqs),
        "question": faq.question,
        "answer": faq.answer,
        "category": faq.category
    }
    faqs.append(new_faq)
    save_faqs(faqs)
    return new_faq


@app.get("/faqs", response_model=List[FAQResponse])
def get_all_faqs():
    """
    Get all FAQ entries.
    - Returns a list of all FAQs stored.
    """
    return load_faqs()


@app.get("/faqs/find", response_model=FAQResponse)
def get_faq(
    faq_id: Optional[int] = None,
    question: Optional[str] = None
):
    """
    Get a single FAQ by its ID or Question (provide one, not both).
    - Example by ID:       /faqs/find?faq_id=1
    - Example by question: /faqs/find?question=What are your business hours?
    """
    validate_lookup(faq_id, question)
    faqs = load_faqs()
    faq = resolve_faq(faqs, faq_id, question)
    if not faq:
        raise HTTPException(status_code=404, detail="FAQ not found.")
    return faq


@app.put("/faqs/update", response_model=FAQResponse)
def update_faq(
    updated_data: FAQUpdate,
    faq_id: Optional[int] = None,
    question: Optional[str] = None
):
    """
    Update an existing FAQ by its ID or Question (provide one, not both).
    - Example by ID:       /faqs/update?faq_id=1
    - Example by question: /faqs/update?question=What are your business hours?
    - Only include the fields you want to change in the request body.
    """
    validate_lookup(faq_id, question)
    faqs = load_faqs()
    faq = resolve_faq(faqs, faq_id, question)
    if not faq:
        raise HTTPException(status_code=404, detail="FAQ not found.")
    if updated_data.question is not None:
        faq["question"] = updated_data.question
    if updated_data.answer is not None:
        faq["answer"] = updated_data.answer
    if updated_data.category is not None:
        faq["category"] = updated_data.category
    save_faqs(faqs)
    return faq


@app.delete("/faqs/delete")
def delete_faq(
    faq_id: Optional[int] = None,
    question: Optional[str] = None
):
    """
    Delete a FAQ by its ID or Question (provide one, not both).
    - Example by ID:       /faqs/delete?faq_id=1
    - Example by question: /faqs/delete?question=What are your business hours?
    """
    validate_lookup(faq_id, question)
    faqs = load_faqs()
    for index, faq in enumerate(faqs):
        if faq_id is not None and faq["id"] == faq_id:
            faqs.pop(index)
            save_faqs(faqs)
            return {"message": f"FAQ with id '{faq_id}' deleted successfully."}
        if question is not None and faq["question"].strip().lower() == question.strip().lower():
            faqs.pop(index)
            save_faqs(faqs)
            return {"message": f"FAQ with question '{question}' deleted successfully."}
    raise HTTPException(status_code=404, detail="FAQ not found.")
