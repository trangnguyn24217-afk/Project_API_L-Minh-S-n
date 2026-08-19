from datetime import datetime

from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Enum as SAEnum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.db import Base
from .common import gen_uuid
from .enums import TaskStatus, TaskPriority


class CampaignTask(Base):
    __tablename__ = "campaign_tasks"

    id = Column(UUID(as_uuid=False), primary_key=True, default=gen_uuid)  # Mã đầu việc chiến dịch
    campaign_id = Column(UUID(as_uuid=False), ForeignKey("campaigns.id"), nullable=False)  # Đầu việc thuộc chiến dịch
    title = Column(String(255), nullable=False)  # Tiêu đề
    description = Column(Text, nullable=True)  # Mô tả
    assignee_id = Column(UUID(as_uuid=False), ForeignKey("users.id"), nullable=True)  # Người được giao
    status = Column(SAEnum(TaskStatus), nullable=False, default=TaskStatus.TODO)  # TODO/IN_PROGRESS/DONE
    priority = Column(SAEnum(TaskPriority), nullable=False, default=TaskPriority.MEDIUM)  # LOW/MEDIUM/HIGH
    due_date = Column(DateTime, nullable=True)  # Hạn xử lý
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)  # Ngày tạo

    campaign = relationship("Campaign", back_populates="tasks")
    assignee = relationship("User", back_populates="assigned_tasks")