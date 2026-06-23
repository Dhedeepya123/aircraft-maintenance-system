from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

# User table
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    role = Column(String, default="user")  # "user" or "admin"

    tickets = relationship("Ticket", back_populates="owner")


# Ticket table
class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    description = Column(String, nullable=False)

    # Link to user who created the ticket
    owner_id = Column(Integer, ForeignKey("users.id"))
    owner = relationship("User", back_populates="tickets")

    # ✅ New fields for lifecycle management
    status = Column(String, default="open")        # "open", "in-progress", "closed"
    assigned_to = Column(Integer, nullable=True)   # engineer's user ID
