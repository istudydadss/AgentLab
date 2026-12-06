from fastapi import APIRouter, Depends, HTTPException
from app.schemas.auth import LoginRequest
from app.database import get_db
from sqlalchemy.orm import Session
from app.models.User import User
from app.schemas.user import UserResponse
from app.utils.password import verify_password
from app.utils.jwt import create_access_token


router = APIRouter(prefix="/auth", tags=["权限验证"])

@router.post("/login")
def login(data: LoginRequest, db: Session = Depends(get_db)):
    # 根据用户账号查询数据库
    user = db.query(User).filter(User.username == data.username).first()

    # 判断账号密码是否正确
    if not user or not verify_password(data.password, user.password):
        return {"code": 400, "message": "账号或密码错误" }
    # 判断账号是否被禁用
    if user.status != 1:
        return {"code": 403, "message": "账号已被禁用"}
    # 创建 token
    token = create_access_token(user.id)

    # 返回信息
    return {
        "code": 200,
        "message": "登录成功",
        "data": {
            "token": token,
            "user": UserResponse.model_validate(user)
        }
    }


