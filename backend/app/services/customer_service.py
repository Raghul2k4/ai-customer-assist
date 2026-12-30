from app.database import get_collection
from app.models import Customer, PaginatedCustomers
from typing import Optional


def _normalize_doc(doc: dict) -> dict:
    doc = dict(doc)
    if "_id" in doc:
        doc["_id"] = str(doc["_id"])
    if "last_contact" in doc and hasattr(doc["last_contact"], "strftime"):
        doc["last_contact"] = doc["last_contact"].strftime("%Y-%m-%d %H:%M:%S")
    return doc


def get_customers(page: int = 1, limit: int = 20, status: Optional[str] = None, industry: Optional[str] = None, search: Optional[str] = None):
    coll = get_collection()
    query = {}

    if status:
        query["status"] = status
    if industry:
        query["industry"] = industry
    if search:
        query["$or"] = [
            {"name": {"$regex": search, "$options": "i"}},
            {"company": {"$regex": search, "$options": "i"}},
            {"email": {"$regex": search, "$options": "i"}},
        ]

    total = coll.count_documents(query)
    skip = (page - 1) * limit
    cursor = coll.find(query).skip(skip).limit(limit).sort("_id")
    data = [Customer(**_normalize_doc(doc)) for doc in cursor]

    return PaginatedCustomers(total=total, page=page, limit=limit, data=data)


def get_customer_by_id(customer_id: str):
    coll = get_collection()
    from bson import ObjectId
    from bson.errors import InvalidId

    try:
        doc = coll.find_one({"_id": ObjectId(customer_id)})
        if doc:
            return Customer(**_normalize_doc(doc))
    except InvalidId:
        pass
    return None
