from app.schemas.tickets import TicketCreate, TicketUpdate
from datetime import datetime

tickets = []
next_ticket_id = 1

# Create ticket function
def create_ticket(ticket: TicketCreate):
    global next_ticket_id

    ticket_data = ticket.model_dump()

    ticket_data["id"] = next_ticket_id
    next_ticket_id += 1

    ticket_data["status"] = "open"
    ticket_data["created_at"] = datetime.now()

    tickets.append(ticket_data)

    return ticket_data

# Show all tickets function with filter option on priority and status 
def show_tickets(priority: str | None = None, status: str | None = None):
    filtered_tickets = tickets

    if priority is not None:
        filtered_tickets = [
            ticket for ticket in filtered_tickets
            if ticket["priority"] == priority
        ]

    if status is not None:
        filtered_tickets = [
            ticket for ticket in filtered_tickets
            if ticket["status"] == status
        ]

    return filtered_tickets

# Show one ticket by it's id
def show_ticket(ticket_id: int):
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            return ticket

    return None

# Update the ticket by id it also partial updation 
def update_ticket(ticket_id: int, ticket_u: TicketUpdate):
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            update_data = ticket_u.model_dump(exclude_unset=True)
            ticket.update(update_data)
            return ticket

    return None

# Delete ticket function
def delete_ticket(ticket_id: int):
    for index, ticket in enumerate(tickets):
        if ticket["id"] == ticket_id:
            return tickets.pop(index)

    return None
