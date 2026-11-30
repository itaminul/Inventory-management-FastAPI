from fastapi import APIRouter

from app.modules.auth.router import router as auth_router
from app.modules.customer.router import router as customer_router
from app.modules.product.router import router as product_router
from app.modules.requisition.router import router as requistion_router

api_router = APIRouter()
api_router.include_router(auth_router, prefix="/auth", tags=["auth"])
api_router.include_router(customer_router, prefix="/customer", tags=["customer"])
api_router.include_router(product_router, prefix="/product", tags=["product"])
api_router.include_router(requistion_router, prefix="/requisition", tags=["requisition"])

