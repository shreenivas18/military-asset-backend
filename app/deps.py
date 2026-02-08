from fastapi import Header, HTTPException

def require_role(allowed_roles: list[str]):
    def checker(role: str = Header(...)):
        if role not in allowed_roles:
            raise HTTPException(status_code=403, detail="Access denied")
        return role
    return checker
