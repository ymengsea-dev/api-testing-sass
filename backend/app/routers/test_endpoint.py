#  this domain for build testend point but combine each endpoint inject test case into field in request body
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.dependencies import get_db
from uuid import UUID

from app.schemas.test_endpoint_schema import TestEndpointCreate
from app.services.test_endpoint_service import create_new_test_endpoint_service, get_all_test_endpoint_service, get_test_endpoint_by_id_service, update_test_endpoint_service, delete_test_endpoint_service

router = APIRouter(prefix= '/test_endpoint', tags= ["build test endpoint"])

@router.post("/create-test")
def create_test_endpoint(payload: TestEndpointCreate, db: Session = Depends(get_db)):
    return create_new_test_endpoint_service(payload, db)


@router.get("/get-all-test-endpoint")
def get_all_test_endpoint(db: Session = Depends(get_db)):
    return get_all_test_endpoint_service(db)

@router.get("/get-test-endpoint-by-id/{test_endpoint_id}")
def get_test_endpoint_by_id(test_endpoint_id: UUID, db: Session = Depends(get_db)):
    return get_test_endpoint_by_id_service(test_endpoint_id, db)

@router.put("update-test-endpoint/{test_endpoint_id}")
def update_test_endpoint(test_endpoint_id: UUID, payload: TestEndpointCreate, db: Session = Depends(get_db)):
    return update_test_endpoint_service(test_endpoint_id,payload, db)

@router.delete("delete-test-endpoint/{test_endpoint_id}")
def delete_test_endpoint(test_endpoint_id: UUID, db: Session = Depends(get_db)):
    return delete_test_endpoint_service(test_endpoint_id, db)