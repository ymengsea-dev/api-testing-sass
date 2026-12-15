from pydantic import BaseModel, ConfigDict
from uuid import UUID
from app.models.enum_type import TestStatus
from datetime import datetime

class TestEndpointCreate(BaseModel):
    name: str # this will be endpoint name
    endpoint_id: UUID
    cases: list[TestCaseItem] # list of what case to test can be more than 1

    class config:
        from_attributes = True

class TestCaseItem(BaseModel):
    test_case_id: UUID
    field_name: str

class TestEndpointOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str # this will be endpoint name
    endpoint_id: UUID
    cases: list[TestEndpointCaseOut]
    

class TestEndpointCaseOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    test_endpoint_id: UUID
    test_case_id: UUID
    field_name: str
    status: TestStatus
    status_code: str | None
    start_at: datetime | None
    finished_at: datetime | None