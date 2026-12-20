from fastapi import APIRouter, HTTPException, Request

from app import services
from app.schemas import TicketCreate, TicketResponse, UserResponse

router = APIRouter()


@router.get("/users", response_model=list[UserResponse])
def list_users(request: Request):
    return services.list_users(request.app.state.db_path)


@router.post("/tickets", response_model=TicketResponse, status_code=201)
def create_ticket(payload: TicketCreate, request: Request):
    try:
        return services.create_ticket(
            request.app.state.db_path,
            payload,
        )
    except services.InvalidUserError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error),
        ) from error


@router.get("/tickets", response_model=list[TicketResponse])
def list_tickets(request: Request):
    return services.list_tickets(request.app.state.db_path)


@router.get(
    "/tickets/{ticket_id}",
    response_model=TicketResponse,
    responses={404: {"description": "Ticket not found"}},
)
def get_ticket(ticket_id: int, request: Request):
    try:
        return services.get_ticket(
            request.app.state.db_path,
            ticket_id,
        )
    except services.TicketNotFoundError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        ) from error
