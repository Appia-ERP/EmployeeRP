from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_async_db
from app.schemas.reward import Reward, RewardCreate, RewardUpdate, EmployeeReward, EmployeeRewardCreate
from app.services.reward_service import RewardService

router = APIRouter()

@router.get("/", response_model=List[Reward])
async def get_rewards(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    status: Optional[str] = None,
    db: Session = Depends(get_async_db)
):
    """Get all rewards with optional filtering"""
    service = RewardService(db)
    return service.get_rewards(skip=skip, limit=limit, status=status)

@router.get("/{reward_id}", response_model=Reward)
async def get_reward(reward_id: int, db: Session = Depends(get_async_db)):
    """Get a specific reward by ID"""
    service = RewardService(db)
    reward = service.get_reward(reward_id)
    if not reward:
        raise HTTPException(status_code=404, detail="Reward not found")
    return reward

@router.post("/", response_model=Reward, status_code=status.HTTP_201_CREATED)
async def create_reward(reward: RewardCreate, db: Session = Depends(get_async_db)):
    """Create a new reward"""
    service = RewardService(db)
    return service.create_reward(reward)

@router.put("/{reward_id}", response_model=Reward)
async def update_reward(
    reward_id: int, 
    reward_update: RewardUpdate, 
    db: Session = Depends(get_async_db)
):
    """Update an existing reward"""
    service = RewardService(db)
    updated_reward = service.update_reward(reward_id, reward_update)
    if not updated_reward:
        raise HTTPException(status_code=404, detail="Reward not found")
    return updated_reward

@router.delete("/{reward_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_reward(reward_id: int, db: Session = Depends(get_async_db)):
    """Delete a reward"""
    service = RewardService(db)
    success = service.delete_reward(reward_id)
    if not success:
        raise HTTPException(status_code=404, detail="Reward not found")

# Employee Rewards
@router.get("/employee-rewards", response_model=List[EmployeeReward])
async def get_employee_rewards(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    employee_id: Optional[int] = None,
    reward_type: Optional[str] = None,
    db: Session = Depends(get_async_db)
):
    """Get employee rewards with optional filtering"""
    service = RewardService(db)
    return service.get_employee_rewards(skip=skip, limit=limit, employee_id=employee_id, reward_type=reward_type)

@router.post("/award", response_model=EmployeeReward, status_code=status.HTTP_201_CREATED)
async def award_employee_reward(reward: EmployeeRewardCreate, db: Session = Depends(get_async_db)):
    """Award a reward to an employee"""
    service = RewardService(db)
    return service.award_employee_reward(reward)

@router.get("/employee/{employee_id}/rewards")
async def get_employee_reward_history(employee_id: int, db: Session = Depends(get_async_db)):
    """Get reward history for a specific employee"""
    service = RewardService(db)
    return service.get_employee_reward_history(employee_id)
