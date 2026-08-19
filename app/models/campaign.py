from datetime import datetime

from sqlalchemy import Column, String, Text, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.db import Base
from .common import gen_uuid


class Campaign(Base):
    __tablename__ = "campaigns"

    id = Column(UUID(as_uuid=False), primary_key=True, default=gen_uuid)  # Mã chiến dịch
    name = Column(String(255), nullable=False)  # Tên chiến dịch
    description = Column(Text, nullable=True)  # Mô tả
    owner_id = Column(UUID(as_uuid=False), ForeignKey("users.id"), nullable=False)  # Người sở hữu
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)  # Ngày tạo

    owner = relationship("User", back_populates="owned_campaigns")
    members = relationship("CampaignMember", back_populates="campaign", cascade="all, delete-orphan")
    tasks = relationship("CampaignTask", back_populates="campaign", cascade="all, delete-orphan")