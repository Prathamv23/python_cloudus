from schemas.tickets import TicketCreate,TicketOut,TicketUpdate
from datetime import datetime

tickets = []

def create_ticket(ticket:TicketCreate):
    ticket_data = ticket.model_dump()

    ticket_data["id"] = len(tickets) + 1
    ticket_data["status"] = "open"
    ticket_data["created_at"] = datetime.now()

    tickets.append(ticket_data)

    return ticket_data

def show_tickets():
    if tickets:
        return tickets
    return []

def show_ticket(ticket_id:int):
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            return ticket
    return None

def update_ticket(ticket_id: int, ticket_u: TicketUpdate):
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            update_data = ticket_u.model_dump(exclude_unset=True)
            ticket.update(update_data)
            return ticket
    return None

def delete_ticket(ticket_id: int):
    for index,ticket in enumerate(tickets):
        if ticket["id"] == ticket_id:
            tickets.pop(index)
            return ticket
    return None
            