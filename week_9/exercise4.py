from datetime import datetime, timedelta

class Ticket:
    def __init__(self, ticket_id, subject, priority, status, created_date):
        self.ticket_id = ticket_id
        self.subject = subject
        self.priority = priority
        self.status = status
        self.created_date = created_date

    def display(self):
        print(f"{self.ticket_id} | {self.subject} | {self.priority} | {self.status} | {self.created_date}")

today = datetime.now()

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
    Ticket(120, "Dashboard issue", "Low", "Open", today - timedelta(days=20))
]

def get_open_tickets(tickets: list[Ticket]) -> list[Ticket]:
    open_tickets = []
    for ticket in tickets:
        if ticket.status == 'Open':
            open_tickets.append(ticket)

    return open_tickets

def count_open_tickets() -> int:
    return len(open_ticket)

def group_by_priority(tickets: list[Ticket]) -> dict[str, list[Ticket]]:
    grouped_tickets: dict[str, list[Ticket]] = {}

    for ticket in tickets:
        if ticket.priority not in grouped_tickets:
            grouped_tickets[ticket.priority] = []
        grouped_tickets[ticket.priority].append(ticket)

    return grouped_tickets

def sort_by_created_date(tickets: list[Ticket]) -> list[Ticket]:
    return sorted(tickets, key=lambda ticket: ticket.created_date)

#function calling started

open_ticket = get_open_tickets(tickets)

for ticket in open_ticket:
    ticket.display()

print(f"Total open ticket = {count_open_tickets()}")


print("Grouped by priority")
grouped_tickets = group_by_priority(tickets)

for priority, priority_tickets in grouped_tickets.items():
    print(f"\n{priority}:")
    for ticket in priority_tickets:
        ticket.display()

print("sort by date")

sort_date = sort_by_created_date(tickets)

for ticket in sort_date:
    ticket.display()