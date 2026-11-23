from sqlalchemy import Column, Integer, String, Date, Text, ForeignKey
from backend.database.base import Base

class Visit(Base):
    __tablename__ = "visits"

    visit_id = Column(Integer, primary_key=True, autoincrement=True)
    place_id = Column(Integer, ForeignKey("places.place_id", ondelete="CASCADE"), nullable=False)
    planned_date = Column(Date, nullable=True)
    status = Column(String(20), nullable=False, default="planned")
    notes = Column(Text, nullable=True)



