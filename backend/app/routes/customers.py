from fastapi import APIRouter, Query, HTTPException
from app.services import customer_service
from app.models import Customer, PaginatedCustomers

router = APIRouter(prefix="/customers", tags=["customers"])


@router.get("", response_model=PaginatedCustomers)
def list_customers(
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    status: str | None = Query(None),
    industry: str | None = Query(None),
    search: str | None = Query(None),
):
    return customer_service.get_customers(page, limit, status, industry, search)


@router.get("/{customer_id}", response_model=Customer)
def get_customer(customer_id: str):
    customer = customer_service.get_customer_by_id(customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer
