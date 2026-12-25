from datetime import datetime

from models import Ticket

my_ticket = Ticket(1, "Network driver failed", "High", "Closed",
                   datetime(2026, 12, 24))

print(my_ticket.summary())