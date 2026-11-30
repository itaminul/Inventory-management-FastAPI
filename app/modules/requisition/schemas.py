from datetime import datetime
from typing import List
from pydantic import BaseModel, ConfigDict, Field
from app.modules.product.schemas import ProductResponse

class RequisitionItemCreate(BaseModel):
    item_ids: int
    quantity: int
    request_by: int
    unit: int
    unit_price: int

class RequisitionItemRead(BaseModel):
    id: int
    item_ids: int
    quantity: int
    product: ProductResponse | None = None 
    model_config = ConfigDict(from_attributes=True)

class CreateRequisition(BaseModel):
    req_number: str
    dept_id: int
    request_by: int
    requisition_date: datetime
    items: List[RequisitionItemCreate] = Field(..., min_length=1)
    
class UpdateRequisition(BaseModel):
    req_number: str
    dept_id: int
    request_by: int
    requisition_date: datetime
    items: List[RequisitionItemCreate] = Field(..., min_length=1)

class RequisitionResponse(BaseModel):
    id: int
    req_number: str
    request_by: int
    items: List[RequisitionItemRead]  | None = None 
    model_config = ConfigDict(from_attributes=True)
