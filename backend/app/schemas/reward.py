from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class RewardBase(BaseModel):
    name: str
    description: Optional[str] = None
    points_required: int = 0
    quantity_available: int = 0
    status: str = "Active"

class RewardCreate(RewardBase):
    company_id: int

class RewardUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    points_required: Optional[int] = None
    quantity_available: Optional[int] = None
    status: Optional[str] = None

class RewardInDB(RewardBase):
    id: int
    company_id: int
    quantity_claimed: int = 0
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class Reward(RewardInDB):
    is_available: bool

class EmployeeRewardBase(BaseModel):
    user_id: int
    reward_id: int
    reward_type: str
    details: Optional[str] = None
    points_awarded: int = 0

class EmployeeRewardCreate(EmployeeRewardBase):
    company_id: int

class EmployeeRewardInDB(EmployeeRewardBase):
    id: int
    company_id: int
    awarded_at: datetime

    class Config:
        from_attributes = True

class EmployeeReward(EmployeeRewardInDB):
    pass
