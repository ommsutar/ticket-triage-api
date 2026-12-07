
from sqlalchemy import text
from app.database import engine
from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()

# Temporary storage for tickets
tickets = []

# Define the structure of a ticket
class TicketCreate(BaseModel):
    title: str=Field(min_length=3, max_length=100)
    description:str= Field(min_length=10)
    customer_email: EmailStr


@app.get("/")
def home():
    return {
        "message": "Welcome to TicketFlow API",
        "status": "running"
    }


# Create a new ticket
@app.post("/tickets")
def create_ticket(ticket: TicketCreate):

    new_ticket = {
        "id": len(tickets) + 1,
        "title": ticket.title,
        "description": ticket.description,
        "customer_email": ticket.customer_email,
        "status": "open",
        "priority": "medium",
        "category": "general"
    }

    tickets.append(new_ticket)

    return {
        "message": "Ticket created successfully",
        "ticket": new_ticket
    }


# Get all tickets
@app.get("/tickets")
def get_tickets():
    return tickets


@app.get("/health/db")
def check_database():

    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))

    return {
        "message": "Database connected successfully",
        "result": result.scalar()
    }

