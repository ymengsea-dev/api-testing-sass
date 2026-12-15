#  this domain for create individule endpoint associate with one testcase
import uuid
from sqlalchemy import Column, String, Uuid, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.db.database import Base
from app.models.enum_type import TestStatus

# model for one endpoint under test
class TestEndpoint(Base):
    __tablename__ = "test_endpoint"

    id = Column(Uuid, primary_key=True, nullable=False, default=uuid.uuid4)
    name =  Column(String)
    endpoint_id = Column(Uuid, ForeignKey("endpoints.id"))
    cases = relationship("TestEndpointCase", back_populates="test_endpoint", cascade="all, delete-orphan")

# model for each test case of that endpoint
class TestEndpointCase(Base):
    __tablename__ = "test_endpoint_case"

    id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    test_endpoint_id = Column(Uuid, ForeignKey("test_endpoint.id"))
    test_case_id = Column(Uuid, ForeignKey("test_case.id"))
    field_name = Column(String)
    status = Column(String, default=TestStatus.PENDING.value)  # pending/passed/failed
    status_code = Column(String)
    start_at = Column(DateTime)
    finished_at = Column(DateTime)
    test_endpoint = relationship("TestEndpoint", back_populates="cases")