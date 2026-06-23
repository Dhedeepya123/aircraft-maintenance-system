from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
import models, database
from jose import jwt, JWTError
from fastapi.security import OAuth2PasswordBearer
import os

router = APIRouter(tags=["tickets"])   # ✅ no prefix here
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

SECRET_KEY = os.getenv("SECRET_KEY")

# ✅ Request models
class TicketCreate(BaseModel):
    title: str
    description: str
    status: str | None = "open"

class TicketAssign(BaseModel):
    assigned_to: int

# ✅ Get current user from JWT
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(database.get_db)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        user = db.query(models.User).filter(models.User.username == username).first()
        if user is None:
            raise HTTPException(status_code=401, detail="User not found")
        return user
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

# ✅ View all tickets
@router.get("/")
def get_tickets(db: Session = Depends(database.get_db), user=Depends(get_current_user)):
    return db.query(models.Ticket).all()

# ✅ Create ticket
@router.post("/")
def create_ticket(ticket: TicketCreate, db: Session = Depends(database.get_db), user=Depends(get_current_user)):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admins can create tickets")
    new_ticket = models.Ticket(
        title=ticket.title,
        description=ticket.description,
        owner_id=user.id,
        status=ticket.status
    )
    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)
    return new_ticket

# ✅ Update ticket (title, description, status)
@router.put("/{ticket_id}")
def update_ticket(ticket_id: int, ticket: TicketCreate, db: Session = Depends(database.get_db), user=Depends(get_current_user)):
    db_ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()
    if not db_ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    db_ticket.title = ticket.title
    db_ticket.description = ticket.description
    db_ticket.status = ticket.status
    db.commit()
    db.refresh(db_ticket)
    return db_ticket

# ✅ Assign ticket to engineer
@router.put("/{ticket_id}/assign")
def assign_ticket(ticket_id: int, assignment: TicketAssign, db: Session = Depends(database.get_db), user=Depends(get_current_user)):
    db_ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()
    if not db_ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    db_ticket.assigned_to = assignment.assigned_to
    db.commit()
    db.refresh(db_ticket)
    return db_ticket
