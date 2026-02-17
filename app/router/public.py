from fastapi import APIRouter,status,Depends

from ..core.deps import get_current_user
router=APIRouter(prefix="/api/v1/public",tags=['Auth'])

@router.get("/profile")
def profile(current_user=Depends(get_current_user)):
    return { "id": str(current_user.id),
        "username": current_user.username,
        "email": current_user.email,
        "role": current_user.role}