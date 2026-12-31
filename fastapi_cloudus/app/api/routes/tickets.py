from fastapi import APIRouter,status,HTTPException,Response
from app.schemas.tickets import TicketOut,TicketCreate,TicketUpdate
from typing import Literal
from app.crud.tickets import create_ticket,show_ticket,show_tickets,update_ticket,delete_ticket

router = APIRouter()

# Post route for ticket creation
@router.post("/",response_model = TicketOut, status_code=status.HTTP_201_CREATED)
def post_ticket(ticket:TicketCreate):
    return create_ticket(ticket)

# Get route for get all tickets
@router.get("/",response_model=list[TicketOut])
def get_tickets(
    priority: Literal["low", "medium", "high"] | None = None,
    status: Literal["open", "in_progress", "closed"] | None = None,
):
    return show_tickets(priority,status)

# Get route to get one ticket by id
@router.get("/{ticket_id}",response_model=TicketOut)
def get_ticket(ticket_id:int):
    ticket = show_ticket(ticket_id)
    if ticket is not None:
        return ticket
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ticket not exist")

# Patch route for update the ticket
@router.patch("/{ticket_id}",response_model=TicketOut)
def patch_ticket(ticket:TicketUpdate,ticket_id:int):
    if not ticket.model_fields_set:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="At least one field must be provided"
        )
    tick = update_ticket(ticket_id,ticket)
    if tick is not None:
        return tick
    raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found"
        )

# Delete route for deleting ticket
@router.delete("/{ticket_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_ticket(ticket_id: int):
    deleted_ticket = delete_ticket(ticket_id)

    if deleted_ticket is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found"
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)