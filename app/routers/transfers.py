from fastapi import APIRouter, Depends, HTTPException
from app.database import supabase
from app.schemas import TransferCreate
from app.deps import require_role
from app.utils import serialize_payload

router = APIRouter(prefix="/transfers", tags=["Transfers"])


@router.post("/")
def create_transfer(
    payload: TransferCreate,
    role: str = Depends(require_role(["ADMIN", "OFFICER"]))
):
    try:
        data = serialize_payload(payload.dict())
        response = supabase.table("transfers").insert(data).execute()

        return {
            "message": "Transfer recorded",
            "data": response.data
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/")
def list_transfers():
    response = supabase.table("transfers_view").select("*").execute()
    return response.data


