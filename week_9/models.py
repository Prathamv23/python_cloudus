from datetime import datetime


class Ticket:
    def __init__(self, ticket_id: int, subject: str, priority: str,
                 status: str, created_at: datetime) -> None:
        self.ticket_id = ticket_id
        self.subject = subject
        self.priority = priority
        self.status = status
        self.created_at = created_at
        self.assigned_agent: Agent | None = None

    def summary(self) -> str:
        return (f"{self.ticket_id} | {self.subject} | {self.priority} | "
                f"{self.status} | {self.created_at:%Y-%m-%d}")

class Agent:

    def __init__(self, name: str, agent_id: int) -> None:
        self.name = name
        self.agent_id = agent_id
        self.assigned_tickets: list[Ticket] = []

    def assign_ticket(self, ticket: Ticket) -> None:
        if ticket.assigned_agent is not None:
            ticket.assigned_agent.assigned_tickets.remove(ticket)

        self.assigned_tickets.append(ticket)
        ticket.assigned_agent = self

