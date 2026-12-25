from fastapi import APIRouter, HTTPException, Request

from app import services
from app.schemas import (
    CommentCreate,
    CommentResponse,
    Priority,
    Status,
    TicketCreate,
    TicketResponse,
    TicketStatusUpdate,
    TicketUpdate,
    UserResponse,
)
from app.triage_service import TriageResult

router = APIRouter()


@router.get(
    "/users",
    response_model=list[UserResponse],
)
def list_users(request: Request):
    return services.list_users(
        request.app.state.db_path
    )


@router.post(
    "/tickets",
    response_model=TicketResponse,
    status_code=201,
)
def create_ticket(
    payload: TicketCreate,
    request: Request,
):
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


@router.get(
    "/tickets",
    response_model=list[TicketResponse],
)
def list_tickets(
    request: Request,
    status: Status | None = None,
    priority: Priority | None = None,
):
    return services.list_tickets(
        request.app.state.db_path,
        status=status,
        priority=priority,
    )


@router.get(
    "/tickets/{ticket_id}",
    response_model=TicketResponse,
    responses={
        404: {"description": "Ticket not found"},
    },
)
def get_ticket(
    ticket_id: int,
    request: Request,
):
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


@router.patch(
    "/tickets/{ticket_id}",
    response_model=TicketResponse,
    responses={
        404: {"description": "Ticket not found"},
    },
)
def update_ticket(
    ticket_id: int,
    payload: TicketUpdate,
    request: Request,
):
    try:
        return services.update_ticket(
            request.app.state.db_path,
            ticket_id,
            payload,
        )
    except services.TicketNotFoundError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        ) from error
    except services.InvalidUserError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error),
        ) from error


@router.patch(
    "/tickets/{ticket_id}/status",
    response_model=TicketResponse,
    responses={
        404: {"description": "Ticket not found"},
        409: {"description": "Forbidden status transition"},
    },
)
def update_ticket_status(
    ticket_id: int,
    payload: TicketStatusUpdate,
    request: Request,
):
    try:
        return services.update_ticket_status(
            request.app.state.db_path,
            ticket_id,
            payload,
        )
    except services.TicketNotFoundError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        ) from error
    except services.InvalidTransitionError as error:
        raise HTTPException(
            status_code=409,
            detail=str(error),
        ) from error


@router.post(
    "/tickets/{ticket_id}/comments",
    response_model=CommentResponse,
    status_code=201,
    responses={
        404: {"description": "Ticket not found"},
    },
)
def create_comment(
    ticket_id: int,
    payload: CommentCreate,
    request: Request,
):
    try:
        return services.create_comment(
            request.app.state.db_path,
            ticket_id,
            payload,
        )
    except services.TicketNotFoundError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        ) from error
    except services.InvalidUserError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error),
        ) from error


@router.get(
    "/tickets/{ticket_id}/comments",
    response_model=list[CommentResponse],
    responses={
        404: {"description": "Ticket not found"},
    },
)
def list_comments(
    ticket_id: int,
    request: Request,
):
    try:
        return services.list_comments(
            request.app.state.db_path,
            ticket_id,
        )
    except services.TicketNotFoundError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        ) from error


@router.post(
    "/tickets/{ticket_id}/triage",
    response_model=TriageResult,
    responses={
        404: {"description": "Ticket not found"},
    },
)
def triage_ticket(
    ticket_id: int,
    request: Request,
):
    try:
        ticket = services.get_ticket(
            request.app.state.db_path,
            ticket_id,
        )
    except services.TicketNotFoundError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        ) from error

    service = request.app.state.triage_service

    return service.triage(
        ticket_id=ticket_id,
        title=ticket["title"],
        description=ticket["description"],
    )
