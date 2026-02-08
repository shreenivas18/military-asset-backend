from pydantic import BaseModel
from datetime import date
from uuid import UUID

class PurchaseCreate(BaseModel):
    base_id: UUID
    asset_id: UUID
    quantity: int
    date: date


class TransferCreate(BaseModel):
    from_base_id: UUID
    to_base_id: UUID
    asset_id: UUID
    quantity: int
    date: date


class AssignmentCreate(BaseModel):
    user_id: UUID
    asset_id: UUID
    base_id: UUID
    quantity: int
    status: str
    date: date
