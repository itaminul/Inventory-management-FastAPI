from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload
from app.modules.requisition.models import Requisition, RequisitionItem
from app.modules.requisition.schemas import UpdateRequisition, CreateRequisition

class RequisitionRepository():
    
    def __init__(self, db: AsyncSession):
        self.db = db
        
    def get_by_id(self, requisition_id: int) -> Requisition | None:
        stmt = (
            select(Requisition)
            .where(Requisition.id == requisition_id)  
        )
        return self.db.execute(stmt).unique().scalar_one_or_none()

    
    def get_all_requisitions(self) -> list[Requisition]:
        return (
            self.db.query(Requisition)
            .options(joinedload(Requisition.items))
            .order_by(Requisition.id.desc())
            .all()
        )
    async def create(self, requisition_data: CreateRequisition) -> Requisition:
        parent_data = requisition_data.model_dump(exclude={"items"})
        
        new_requisition = Requisition(
        **parent_data,
        items=[RequisitionItem(**item.model_dump()) for item in requisition_data.items],
        )
        self.db.add(new_requisition)
        self.db.commit()
        self.db.refresh(new_requisition)
        return new_requisition
    
    def update(self, requisition: Requisition, requisition_data: UpdateRequisition) -> Requisition:
        update_fields = requisition_data.model_dump(exclude_unset=True, exclude={"items"})
        for key, value in update_fields.items():
            setattr(requisition, key, value)     
        if requisition_data.items is not None:
           requisition.items = [
                RequisitionItem(**item.model_dump()) for item in requisition_data.items
            ] 
                  
        self.db.commit()
        self.db.refresh(requisition)
        return requisition
    
    def delete(self, requisition: Requisition) -> None:
        self.db.delete(requisition)
        self.db.commit();    