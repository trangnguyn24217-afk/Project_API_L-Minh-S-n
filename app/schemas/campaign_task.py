from pydantic import BaseModel, ConfigDict, Field


class CampaignTaskBase(BaseModel):
    campaign_id: str
    title: str = Field(
        min_length=1,
        max_length=200
    )
    description: str | None = Field(
        default=None,
        max_length=1000
    )


class CampaignTaskCreate(CampaignTaskBase):
    pass


class CampaignTaskUpdate(BaseModel):
    title: str | None = Field(
        default=None,
        min_length=1,
        max_length=200
    )
    description: str | None = Field(
        default=None,
        max_length=1000
    )


class CampaignTaskResponse(CampaignTaskBase):
    id: str

    model_config = ConfigDict(from_attributes=True)
    