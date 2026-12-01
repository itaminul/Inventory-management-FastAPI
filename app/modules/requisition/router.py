from app.modules.requisition.schemas import RequisitionResponse, CreateRequisition, UpdateRequisition
from app.modules.requisition.service import RequisitionService
from app.database.dependencies import get_db
from sqlalchemy.orm import Session

from fastapi import (
    APIRouter,
    Depends,
    status,
    Form
)
router = APIRouter()

@router.get("/", response_model=list[RequisitionResponse])
def get_all_requisition(db: Session = Depends(get_db)):
    service = RequisitionService(db)
    requisition = service.get_all_requisitions()
    return requisition

@router.post("/", response_model=RequisitionResponse, status_code=status.HTTP_201_CREATED)
async def create_requisiton(
    requisition: CreateRequisition,
    db: Session = Depends(get_db),
):
    service= RequisitionService(db)
    return await service.create_requisition(requisition)

@router.patch("/{requisition_id}", response_model=RequisitionResponse, status_code=status.HTTP_201_CREATED)
def update_requisition(
    requisition_id: int,
    requisition_data: UpdateRequisition,
    db: Session = Depends(get_db),
):
    service = RequisitionService(db)
    return service.update_requisition(requisition_id, requisition_data)
