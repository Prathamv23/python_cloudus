from datetime import datetime, timedelta

from models import Ticket

today = datetime(2026, 12, 24)

tickets: list[Ticket] = [
    Ticket(101, "Login issue", "High", "Open", today - timedelta(days=1)),
    Ticket(102, "Payment failure", "High", "Open", today - timedelta(days=2)),
    Ticket(103, "UI problem", "Low", "Closed", today - timedelta(days=3)),
    Ticket(104, "Server error", "High", "Open", today - timedelta(days=4)),
    Ticket(105, "Database issue", "Medium", "Closed", today - timedelta(days=5)),
    Ticket(106, "Password reset", "Low", "Open", today - timedelta(days=6)),
    Ticket(107, "Email issue", "Medium", "Open", today - timedelta(days=7)),
    Ticket(108, "Profile update", "Low", "Closed", today - timedelta(days=8)),
    Ticket(109, "API timeout", "High", "Open", today - timedelta(days=9)),
    Ticket(110, "Account locked", "Medium", "Open", today - timedelta(days=10)),
    Ticket(111, "Report download", "Low", "Closed", today - timedelta(days=11)),
    Ticket(112, "Slow application", "Medium", "Open", today - timedelta(days=12)),
    Ticket(113, "Registration issue", "High", "Closed", today - timedelta(days=13)),
    Ticket(114, "Notification issue", "Low", "Open", today - timedelta(days=14)),
    Ticket(115, "Data not loading", "Medium", "Open", today - timedelta(days=15)),
    Ticket(116, "File upload", "High", "Closed", today - timedelta(days=16)),
    Ticket(117, "Search issue", "Low", "Open", today - timedelta(days=17)),
    Ticket(118, "Session expired", "Medium", "Closed", today - timedelta(days=18)),
    Ticket(119, "App crash", "High", "Open", today - timedelta(days=19)),
    Ticket(120, "Dashboard issue", "Low", "Open", today - timedelta(days=20)),
]


def get_open_tickets(tickets: list[Ticket]) -> list[Ticket]:
    return [ticket for ticket in tickets if ticket.status == "Open"]


def count_open_tickets(open_tickets: list[Ticket]) -> int:
    return len(open_tickets)


def group_by_priority(tickets: list[Ticket]) -> dict[str, list[Ticket]]:
    grouped_tickets: dict[str, list[Ticket]] = {}

    for ticket in tickets:
        if ticket.priority not in grouped_tickets:
            grouped_tickets[ticket.priority] = []
        grouped_tickets[ticket.priority].append(ticket)

    return grouped_tickets


def sort_by_created_date(tickets: list[Ticket]) -> list[Ticket]:
    return sorted(tickets, key=lambda ticket: ticket.created_at)


# Function calls
open_tickets = get_open_tickets(tickets)

for ticket in open_tickets:
    print(ticket.summary())

print(f"\nTotal open tickets = {count_open_tickets(open_tickets)}")

print("\nGrouped by priority")
for priority, priority_tickets in group_by_priority(tickets).items():
    print(f"\n{priority}:")
    for ticket in priority_tickets:
        print(ticket.summary())

print("\nSorted by date")
for ticket in sort_by_created_date(tickets):
    print(ticket.summary())