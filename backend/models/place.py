from sqlalchemy import Column, Integer, String, Text, Float, ForeignKey
from backend.database.base import Base

class Place(Base):
    __tablename__ = "places"

    place_id = Column(Integer, primary_key=True, autoincrement=True)
    place_name = Column(String(150), nullable=False)
    description = Column(Text, nullable=True)
    address = Column(String(255), nullable=True)
    latitude = Column(Float, nullable=True)
    longtitude = Column(Float, nullable=True)
    category_id = Column(Integer, ForeignKey("categories.category_id"), nullable=False)


