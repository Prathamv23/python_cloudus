from fastapi import APIRouter, status as http_status, HTTPException, Response
from app.schemas.tickets import TicketOut, TicketCreate, TicketUpdate, Priority, Status
from app.crud.tickets import create_ticket,show_ticket,show_tickets,update_ticket,delete_ticket

router = APIRouter(prefix="/api/tickets", tags=["tickets"])

# Post route for ticket creation
@router.post("",response_model = TicketOut, status_code=http_status.HTTP_201_CREATED)
def post_ticket(ticket: TicketCreate) -> TicketOut:
    return TicketOut(**create_ticket(ticket))

# Get route for get all tickets
@router.get("",response_model=list[TicketOut])
def get_tickets(
    priority: Priority | None = None,
    status: Status | None = None,
) -> list[TicketOut]:
    return [TicketOut(**ticket) for ticket in show_tickets(priority, status)]

# Get route to get one ticket by id
@router.get("/{ticket_id}",response_model=TicketOut)
def get_ticket(ticket_id:int) -> TicketOut:
    ticket = show_ticket(ticket_id)
    if ticket is not None:
        return TicketOut(**ticket)
    raise HTTPException(status_code=http_status.HTTP_404_NOT_FOUND, detail="Ticket not found")

# Patch route for update the ticket
@router.patch("/{ticket_id}",response_model=TicketOut)
def patch_ticket(ticket:TicketUpdate,ticket_id:int) -> TicketOut :
    if not ticket.model_fields_set:
        raise HTTPException(
            status_code=http_status.HTTP_400_BAD_REQUEST,
            detail="At least one field must be provided"
        )
    tick = update_ticket(ticket_id,ticket)
    if tick is not None:
        return TicketOut(**tick)
    raise HTTPException(
            status_code=http_status.HTTP_404_NOT_FOUND,
            detail="Ticket not found"
        )

# Delete route for deleting ticket
@router.delete("/{ticket_id}", status_code=http_status.HTTP_204_NO_CONTENT)
def remove_ticket(ticket_id: int) -> Response:
    deleted_ticket = delete_ticket(ticket_id)

    if deleted_ticket is None:
        raise HTTPException(
            status_code=http_status.HTTP_404_NOT_FOUND,
            detail="Ticket not found"
        )

    return Response(status_code=http_status.HTTP_204_NO_CONTENT)