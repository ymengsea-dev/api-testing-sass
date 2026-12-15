from app.models.test_endpoint import TestEndpoint, TestEndpointCase
from app.services.endpoint_service import get_endpoint_by_id_service
from fastapi import status
from app.core.exceptions import AlreadyExists, NotFoundError
from app.schemas.test_endpoint_schema import TestEndpointCreate, TestEndpointOut
from app.schemas.api_response import ApiResponse
from sqlalchemy.orm import Session
from uuid import UUID

def create_new_test_endpoint_service(payload: TestEndpointCreate, db: Session):
    if db.query(TestEndpoint).filter(TestEndpoint.name == payload.name).first():
        raise AlreadyExists(f"test case with the name {payload.name} is already exist")

    endpoint = get_endpoint_by_id_service(payload.endpoint_id, db = db)

    # make sure each field exists on this endpoint
    valid_fields = {f.name for f in endpoint.data.field}

    for c in payload.cases:
        if c.field_name not in valid_fields:
            raise ValueError(f"endpoint has no field named {c.field_name}")

    new_test_endpoint = TestEndpoint(
        name = payload.name,
        endpoint_id = payload.endpoint_id,
        cases = [TestEndpointCase(test_case_id = c.test_case_id, field_name = c.field_name) for c in payload.cases]
    )

    db.add(new_test_endpoint)
    db.commit()
    db.refresh(new_test_endpoint)
        
    return ApiResponse (
            success = True,
            status =status.HTTP_201_CREATED,
            message = "success create new test endpoint",
            data = TestEndpointOut.model_validate(new_test_endpoint),
        )

def get_all_test_endpoint_service(db: Session):

    test_endpoints = db.query(TestEndpoint).all()

    return ApiResponse (
        success = True,
        status = status.HTTP_200_OK,
        message = "success get all test endpoint",
        data = [TestEndpointOut.model_validate(t) for t in test_endpoints],
    )

def get_test_endpoint_by_id_service(test_endpoint_id: UUID, db: Session):

    test_endpoint = db.query(TestEndpoint).filter(TestEndpoint.id == test_endpoint_id).first()

    if test_endpoint is None:
        raise NotFoundError(f"Test endpoint with id {test_endpoint_id} is not found.")

    return ApiResponse (
        success = True,
        status = status.HTTP_200_OK,
        message = "success get test endpoint",
        data = TestEndpointOut.model_validate(test_endpoint),
    )

def update_test_endpoint_service(test_endpoint_id: UUID, payload: TestEndpointCreate, db: Session):

    test_endpoint = db.query(TestEndpoint).filter(TestEndpoint.id == test_endpoint_id).first()

    if test_endpoint is None:
        raise NotFoundError(f"Test endpoint with id {test_endpoint_id} is not found.")

    if payload.name is not None:
        test_endpoint.name = payload.name 

    if payload.endpoint_id is not None:
        test_endpoint.endpoint_id = payload.endpoint_id

    existing = {c.id: c for c in test_endpoint.cases}

    for case in payload.cases:
        old = existing.get(case.test_endpoint_id)
        if old is None:
            raise NotFoundError("test endpoint case")
        if case.test_case_id is not None:
            old.test_case_id = case.test_case_id
        if case.test_endpoint_id is not None:
            old.test_endpoint_id = case.test_endpoint_id
        if case.field_name is not None:
            old.field_name = case.field_name

    db.commit()
    db.refresh(test_endpoint)

    return ApiResponse (
            success = True,
            status = status.HTTP_200_OK,
            message = "success updated test endpoint",
            data = TestEndpointOut.model_validate(test_endpoint),
    )

def delete_test_endpoint_service(test_endpoint_id: UUID, db: Session):
        
    test_endpoint = db.query(TestEndpoint).filter(TestEndpoint.id == test_endpoint_id).first()

    if test_endpoint is None:
        raise NotFoundError(f"Test endpoint with id {test_endpoint_id} is not found.")
    
    db.delete(test_endpoint)
    db.commit()

    return ApiResponse(
        success= True,
        status=status.HTTP_200_OK,
        message=f"test endpoint with id {test_endpoint_id} have been deleted",
        data=None,
    )