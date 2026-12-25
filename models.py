
from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from app.database import Base


class MachinePrediction(Base):

    __tablename__ = "machine_predictions"

    id = Column(Integer, primary_key=True, index=True)

    machine_type = Column(String, nullable=False)

    air_temperature = Column(Float, nullable=False)

    process_temperature = Column(Float, nullable=False)

    rotational_speed = Column(Integer, nullable=False)

    torque = Column(Float, nullable=False)

    tool_wear = Column(Integer, nullable=False)

    prediction = Column(Integer, nullable=False)

    status = Column(String, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
