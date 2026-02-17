
from fastapi import APIRouter,Depends,status
from ..services.users import register_user,login_user,get_user
from ..schemas.users import UserOut,UserCreate,TokenSchema,LoginSchema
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

    

