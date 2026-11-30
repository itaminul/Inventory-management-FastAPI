from fastapi import HTTPException
from starlette import status
from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession
from app.modules.requisition.repository import RequisitionRepository
from app.modules.requisition.schemas import CreateRequisition, UpdateRequisition

class RequisitionService:
    def __init__(self, db: Session):
        self.repositry = RequisitionRepository(db)
        
    def get_all_requisitions(self):
        return self.repositry.get_all_requisitions()    
    
    
    def create_requisition(self, new_requisition: CreateRequisition):
        if self.repositry.get_by_id(new_requisition.req_number):
            raise HTTPException(
                status_code= status.HTTP_400_BAD_REQUEST,
                detail="Requisiton number already exists"
            )
        return self.repositry.create(new_requisition)
    
    def update_requisition(self, requisition_id: int, update_requisition: UpdateRequisition):
        existing_requisition= self.repositry.get_by_id(requisition_id)
        if not existing_requisition:
            raise HTTPException(
                status_code = status.HTTP_404_NOT_FOUND,
                detail="Requisition not found"
            )
            
        return self.repositry.update(existing_requisition, update_requisition)
        
    def delete_requisition(self, requisition_id: int):
        existing_requisition = self.repositry.get_by_id(requisition_id)    
        if not existing_requisition:
            raise HTTPException(
                status_code= status.HTTP_404_NOT_FOUND,
                detail="Requisition not found"
            )
        return self.repositry.delete(existing_requisition)
        
        
    
        
        
        