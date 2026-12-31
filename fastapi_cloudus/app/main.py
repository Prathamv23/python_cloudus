from fastapi import FastAPI
from app.api.routes import auth,tasks,tickets

from app.db.session import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task API",
    description="Cloudus Infotech — FastAPI training template",
    version="1.0.0",
)

# All Routes 
app.include_router(auth.router)
app.include_router(tasks.router)
app.include_router(tickets.router, prefix="/tickets", tags=["Ticket"])

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "ok"}