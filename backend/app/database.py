from sqlalchemy.orm import sessionmaker, DeclarativeBase,Mapped,mapped_column
from sqlalchemy import create_engine, DateTime
from app.config import settings
from datetime import datetime

engine = create_engine(settings.DATABASE_URL)

# 数据库session会话连接工厂
SessionLocal = sessionmaker(bind = engine, autoflush=False)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 数据库模型基类 ,主要是保留一些数据表的基本字段,如主键ID,创建时间,更新时间等
# 所有数据库模型都需要继承自这个类,这样创建的表结构会自动携带这几个字段
class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, comment="主键ID")
    create_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, comment="创建时间")
    update_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")
