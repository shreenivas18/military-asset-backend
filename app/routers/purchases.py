from fastapi import APIRouter, Depends, HTTPException
from app.database import supabase
from app.schemas import PurchaseCreate
from app.deps import require_role
from app.utils import serialize_payload

router = APIRouter(prefix="/purchases", tags=["Purchases"])


@router.post("/")
def create_purchase(
    payload: PurchaseCreate,
    role: str = Depends(require_role(["ADMIN", "OFFICER"]))
):
    try:
        data = serialize_payload(payload.dict())
        response = supabase.table("purchases").insert(data).execute()

        return {
            "message": "Purchase recorded",
            "data": response.data
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/")
def list_purchases():
    response = supabase.table("purchases_view").select("*").execute()
    return response.data





