from datetime import datetime, timezone

from app.database import get_connection


class TicketNotFoundError(Exception):
    pass


class InvalidUserError(Exception):
    pass


class InvalidTransitionError(Exception):
    pass


ALLOWED_TRANSITIONS = {
    "OPEN": {"OPEN", "IN_PROGRESS"},
    "IN_PROGRESS": {"IN_PROGRESS", "CLOSED"},
    "CLOSED": {"CLOSED"},
}


def utc_now():
    return datetime.now(timezone.utc).isoformat().replace(
        "+00:00", "Z"
    )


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


def list_tickets(db_path, status=None, priority=None):
    with get_connection(db_path) as connection:
        rows = connection.execute(
            "SELECT * FROM tickets ORDER BY id"
        ).fetchall()

        return [
            dict(row)
            for row in rows
            if matches_status(row, status)
            and matches_priority(row, priority)
        ]


def get_ticket(db_path, ticket_id):
    with get_connection(db_path) as connection:
        row = connection.execute(
            "SELECT * FROM tickets WHERE id = ?",
            (ticket_id,),
        ).fetchone()

        if row is None:
            raise TicketNotFoundError("Ticket not found")

        return dict(row)


def update_ticket(db_path, ticket_id, payload):
    with get_connection(db_path) as connection:
        row = connection.execute(
            "SELECT * FROM tickets WHERE id = ?",
            (ticket_id,),
        ).fetchone()

        if row is None:
            raise TicketNotFoundError("Ticket not found")

        updates = payload.model_dump(exclude_unset=True)

        if "assignee_id" in updates:
            assignee_id = updates["assignee_id"]

            if assignee_id is not None:
                specialist = connection.execute(
                    """
                    SELECT id FROM users
                    WHERE id = ? AND role = ?
                    """,
                    (assignee_id, "specialist"),
                ).fetchone()

                if specialist is None:
                    raise InvalidUserError(
                        "Specialist not found"
                    )

        ticket = dict(row)
        ticket.update(updates)
        ticket["updated_at"] = utc_now()

        connection.execute(
            """
            UPDATE tickets
            SET title = ?,
                description = ?,
                category = ?,
                priority = ?,
                assignee_id = ?,
                updated_at = ?
            WHERE id = ?
            """,
            (
                ticket["title"],
                ticket["description"],
                ticket["category"],
                ticket["priority"],
                ticket["assignee_id"],
                ticket["updated_at"],
                ticket_id,
            ),
        )

        return ticket


def update_ticket_status(db_path, ticket_id, payload):
    with get_connection(db_path) as connection:
        row = connection.execute(
            "SELECT * FROM tickets WHERE id = ?",
            (ticket_id,),
        ).fetchone()

        if row is None:
            raise TicketNotFoundError("Ticket not found")

        ticket = dict(row)
        current_status = ticket["status"]
        new_status = payload.status

        if new_status not in ALLOWED_TRANSITIONS[current_status]:
            raise InvalidTransitionError(
                "Status transition is not allowed"
            )

        if current_status == new_status:
            return ticket

        ticket["status"] = new_status
        ticket["updated_at"] = utc_now()

        connection.execute(
            """
            UPDATE tickets
            SET status = ?, updated_at = ?
            WHERE id = ?
            """,
            (
                new_status,
                ticket["updated_at"],
                ticket_id,
            ),
        )

        return ticket


def create_comment(db_path, ticket_id, payload):
    with get_connection(db_path) as connection:
        ticket = connection.execute(
            "SELECT id FROM tickets WHERE id = ?",
            (ticket_id,),
        ).fetchone()

        if ticket is None:
            raise TicketNotFoundError("Ticket not found")

        author = connection.execute(
            "SELECT id FROM users WHERE id = ?",
            (payload.author_id,),
        ).fetchone()

        if author is None:
            raise InvalidUserError("Author not found")

        cursor = connection.execute(
            """
            INSERT INTO comments (
                ticket_id,
                author_id,
                text,
                created_at
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                ticket_id,
                payload.author_id,
                payload.text,
                utc_now(),
            ),
        )

        row = connection.execute(
            "SELECT * FROM comments WHERE id = ?",
            (cursor.lastrowid,),
        ).fetchone()

        return dict(row)


def list_comments(db_path, ticket_id):
    with get_connection(db_path) as connection:
        ticket = connection.execute(
            "SELECT id FROM tickets WHERE id = ?",
            (ticket_id,),
        ).fetchone()

        if ticket is None:
            raise TicketNotFoundError("Ticket not found")

        rows = connection.execute(
            """
            SELECT * FROM comments
            WHERE ticket_id = ?
            ORDER BY id
            """,
            (ticket_id,),
        ).fetchall()

        return [dict(row) for row in rows]


def matches_status(ticket, value):
    if value is None:
        return True

    return ticket["status"] == value


def matches_priority(ticket, value):
    return value is None or ticket["priority"] == value
