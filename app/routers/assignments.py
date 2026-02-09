from fastapi import APIRouter, Depends, HTTPException
from app.database import supabase
from app.schemas import AssignmentCreate
from app.deps import require_role
from app.utils import serialize_payload

router = APIRouter(prefix="/assignments", tags=["Assignments"])


@router.post("/")
def create_assignment(
    payload: AssignmentCreate,
    role: str = Depends(require_role(["ADMIN", "COMMANDER"]))
):
    try:
        data = serialize_payload(payload.dict())
        response = supabase.table("assignments").insert(data).execute()

        return {
            "message": "Assignment recorded",
            "data": response.data
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/")
def list_assignments():
    response = supabase.table("assignments_view").select("*").execute()
    return response.data


