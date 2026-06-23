from fastapi import FastAPI
from routers import tickets, auth
import models, database

app = FastAPI()

# Create tables
models.Base.metadata.create_all(bind=database.engine)

# Register routers with proper prefixes
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(tickets.router, prefix="/tickets", tags=["tickets"])
