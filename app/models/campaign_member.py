from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Enum as SAEnum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.db import Base
from .enums import CampaignMemberRole


class CampaignMember(Base):
    __tablename__ = "campaign_members"

    # PK/UNIQUE pair -> composite primary key
    campaign_id = Column(UUID(as_uuid=False), ForeignKey("campaigns.id"), primary_key=True)  # Chiến dịch
    user_id = Column(UUID(as_uuid=False), ForeignKey("users.id"), primary_key=True)  # Thành viên
    role = Column(SAEnum(CampaignMemberRole), nullable=False)  # OWNER / MEMBER
    joined_at = Column(DateTime, default=datetime.utcnow, nullable=False)  # Ngày tham gia

    campaign = relationship("Campaign", back_populates="members")
    user = relationship("User", back_populates="campaign_memberships")