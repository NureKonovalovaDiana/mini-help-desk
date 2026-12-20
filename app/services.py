from datetime import datetime, timezone

from app.database import get_connection


class TicketNotFoundError(Exception):
    pass


class InvalidUserError(Exception):
    pass


def utc_now():
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def list_users(db_path):
    with get_connection(db_path) as connection:
        rows = connection.execute(
            "SELECT id, name, role FROM users ORDER BY id"
        ).fetchall()

        return [dict(row) for row in rows]


def create_ticket(db_path, payload):
    with get_connection(db_path) as connection:
        requester = connection.execute(
            "SELECT id FROM users WHERE id = ?",
            (payload.requester_id,),
        ).fetchone()

        if requester is None:
            raise InvalidUserError("Requester not found")

        timestamp = utc_now()

        cursor = connection.execute(
            """
            INSERT INTO tickets (
                title,
                description,
                category,
                priority,
                status,
                requester_id,
                assignee_id,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                payload.title,
                payload.description,
                payload.category,
                payload.priority,
                "OPEN",
                payload.requester_id,
                None,
                timestamp,
                timestamp,
            ),
        )

        row = connection.execute(
            "SELECT * FROM tickets WHERE id = ?",
            (cursor.lastrowid,),
        ).fetchone()

        return dict(row)


def list_tickets(db_path):
    with get_connection(db_path) as connection:
        rows = connection.execute(
            "SELECT * FROM tickets ORDER BY id"
        ).fetchall()

        return [dict(row) for row in rows]


def get_ticket(db_path, ticket_id):
    with get_connection(db_path) as connection:
        row = connection.execute(
            "SELECT * FROM tickets WHERE id = ?",
            (ticket_id,),
        ).fetchone()

        if row is None:
            raise TicketNotFoundError("Ticket not found")

        return dict(row)
