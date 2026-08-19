from pydantic import BaseModel, ConfigDict


class CampaignMemberBase(BaseModel):
    campaign_id: str
    user_id: str


class CampaignMemberCreate(CampaignMemberBase):
    pass


class CampaignMemberUpdate(BaseModel):
    campaign_id: str | None = None
    user_id: str | None = None


class CampaignMemberResponse(CampaignMemberBase):
    id: str

    model_config = ConfigDict(from_attributes=True)