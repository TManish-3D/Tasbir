
from fastapi import APIRouter,Depends,status
from ..services.users import register_user,login_user,get_user,logout_user,refresh_access_token
from ..schemas.users import UserOut,UserCreate,TokenSchema,LoginSchema,LogoutRequest,RefreshRequest
from ..database import get_db
from sqlalchemy.orm import Session

router=APIRouter(prefix="/api/v1/auth",tags=['Auth'])

@router.get('/',response_model=list[UserOut])
async def get_users(db:Session=Depends(get_db)):
    return get_user(db)
    

@router.post('/register',status_code=status.HTTP_201_CREATED,response_model=UserOut)
async def register_new_user(user:UserCreate,db:Session=Depends(get_db)):
    return register_user(db,user.username,user.email,user.password)

"""Session based login
@router.post('/login',response_model=UserOut)
def register_new_user(request:Request,email: str = Form(...),
    password: str = Form(...),
    db:Session=Depends(get_db)):
    user=login_user(db,email,password)
    request.session["user_id"] = user.id
    request.session["user_email"] = user.email
    return RedirectResponse(url=f"/auth/profile/{user.id}",status_code=status.HTTP_303_SEE_OTHER)
"""
#Jwt login
@router.post("/login", response_model=TokenSchema)
def login(request: LoginSchema, db: Session = Depends(get_db)):
    return login_user(db, request.email, request.password)
#logout

@router.post("/logout")
def logout(payload: LogoutRequest, db: Session = Depends(get_db)):
    return logout_user(db, payload.refresh_token)

@router.post("/refresh", response_model=TokenSchema)
def refresh(payload: RefreshRequest, db: Session = Depends(get_db)):
    new_token = refresh_access_token(db, payload.refresh_token)
    return {"access_token": new_token["access_token"], "refresh_token": payload.refresh_token}

