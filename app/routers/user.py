from fastapi import APIRouter, Depends, HTTPException
from app.dependencies import get_db
from app.models.user import User
from app.schemas.user import UserSchema

router = APIRouter(
    prefix=("/user"),
    tags=["User"]
)

@router.get("")
def view_users(db = Depends(get_db)):
    users = db.query(User).all()
    return users

@router.post("")
def store_user(request:UserSchema, db = Depends(get_db)):

    user = User(
        name = request.name,
        email = request.email,
        gender = request.gender,
        age = request.age
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user

@router.get("/search/{user_name}")
def search_user(user_name : str = "",db = Depends(get_db)):
    users = db.query(User).filter(User.name.contains(user_name)).all()
    return users

@router.put("Update/{user_id}")
def update_user(user_id : int,data : UserSchema ,db = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()

    user.name = data.name
    user.email = data.email
    user.gender = data.gender
    user.age = data.age

    db.commit()
    db.refresh(user)

    return user


@router.delete("/search/{user_id}")
def remove_user(user_id : int,db = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User Not Found")
    
    db.delete(user)
    db.commit()
    return "User Deleted"