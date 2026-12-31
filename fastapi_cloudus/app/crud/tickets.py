# from app.schemas.tickets import TicketCreate,TicketUpdate
# from datetime import datetime

# tickets = []

# def create_ticket(ticket:TicketCreate):
#     ticket_data = ticket.model_dump()

#     ticket_data["id"] = len(tickets) + 1
#     ticket_data["status"] = "open"
#     ticket_data["created_at"] = datetime.now()

#     tickets.append(ticket_data)

#     return ticket_data

# def show_tickets(priority:str | None = None, status : str | None = None):
#     filtered_tickets = tickets

#     if priority is not None:
#         filtered_tickets = [ticket for ticket in filtered_tickets if ticket["priority"] == priority]

#     if status is not None:
#         filtered_tickets = [ticket for ticket in filtered_tickets if ticket["status"] == status]

#     return filtered_tickets
#     # if tickets:
#     #     return tickets
#     # return []

# def show_ticket(ticket_id:int):
#     for ticket in tickets:
#         if ticket["id"] == ticket_id:
#             return ticket
#     return None

# def update_ticket(ticket_id: int, ticket_u: TicketUpdate):
#     for ticket in tickets:
#         if ticket["id"] == ticket_id:
#             update_data = ticket_u.model_dump(exclude_unset=True)
#             ticket.update(update_data)
#             return ticket
#     return None

# def delete_ticket(ticket_id: int):
#     for index,ticket in enumerate(tickets):
#         if ticket["id"] == ticket_id:
#             tickets.pop(index)
#             return ticket
#     return None
            

from app.schemas.tickets import TicketCreate, TicketUpdate
from datetime import datetime

tickets = []
next_ticket_id = 1


def create_ticket(ticket: TicketCreate):
    global next_ticket_id

    ticket_data = ticket.model_dump()

    ticket_data["id"] = next_ticket_id
    next_ticket_id += 1

    ticket_data["status"] = "open"
    ticket_data["created_at"] = datetime.now()

    tickets.append(ticket_data)

    return ticket_data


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


def show_ticket(ticket_id: int):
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
    for index, ticket in enumerate(tickets):
        if ticket["id"] == ticket_id:
            return tickets.pop(index)

    return None
