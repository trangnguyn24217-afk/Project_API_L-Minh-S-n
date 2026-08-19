from datetime import datetime

from sqlalchemy import Column, String, Boolean, DateTime, Enum as SAEnum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.db import Base
from .common import gen_uuid
from .enums import UserRole


class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=False), primary_key=True, default=gen_uuid)  # Mã người dùng
    email = Column(String(255), unique=True, nullable=False)  # Email đăng nhập
    password_hash = Column(String(255), nullable=False)  # Mật khẩu đã hash
    full_name = Column(String(255), nullable=False)  # Họ tên
    role = Column(SAEnum(UserRole), default=UserRole.USER, nullable=False)  # USER / ADMIN
    is_active = Column(Boolean, default=True, nullable=False)  # Trạng thái tài khoản
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)  # Ngày tạo

    # Quan hệ
    owned_campaigns = relationship("Campaign", back_populates="owner")
    campaign_memberships = relationship("CampaignMember", back_populates="user")
    assigned_tasks = relationship("CampaignTask", back_populates="assignee")