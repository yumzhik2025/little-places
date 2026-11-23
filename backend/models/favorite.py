from sqlalchemy import Column, Integer, DateTime, ForeignKey, func
from backend.database.base import Base

class Favorite(Base):
    __tablename__ = "favorites"

    place_id = Column(Integer, ForeignKey("places.place_id", ondelete="CASCADE"), nullable=False, primary_key=True)
    added_at = Column(DateTime, server_default=func.now())



