from sqlalchemy import String,func
from sqlalchemy.orm import Mapped,mapped_column
from db import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True,autoincrement=True)
    username:Mapped[str] = mapped_column(String(20),unique=True,nullable=False)
    email:Mapped[str] = mapped_column(String(255),unique=True,index=True,nullable=False)
    created_at:Mapped[datetime] = mapped_column(
        server_default=func.now() #DB側でUTC時刻を付与
    )