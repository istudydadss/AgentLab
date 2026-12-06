import jwt
from datetime import datetime, timedelta
from app.config import settings
def create_access_token(user_id: int) -> str:
    """  创建 JWT token """
    expire = datetime.now() + timedelta(hours=settings.JWT_EXPIRE_HOURS)

    payload = {
        "user_id": user_id,
        "exp": expire,
    }  # exp   是固定的 key  表示过期时间  不能写成别的 必须写成

    return jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM
    )


def decode_access_token(token: str) -> dict:
    """  解析 JWT token """
    return jwt.decode(
        token,
        settings.JWT_SECRET_KEY,
        algorithms=settings.JWT_ALGORITHM
    )
