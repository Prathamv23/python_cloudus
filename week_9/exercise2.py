from datetime import datetime

from models import Agent, Ticket

agent1 = Agent("Pratham", 101)
agent2 = Agent("Riya", 102)

ticket = Ticket(1, "Login issue", "High", "Open", datetime(2026, 12, 24))

agent1.assign_ticket(ticket)

if ticket.assigned_agent is not None:
    print(f"{ticket.subject} is assigned to {ticket.assigned_agent.name}")
  