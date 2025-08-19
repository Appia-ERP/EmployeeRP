from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from app.models.reward import Reward, EmployeeReward
from app.schemas.reward import RewardCreate, RewardUpdate, EmployeeRewardCreate

class RewardService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_rewards(
        self, 
        skip: int = 0, 
        limit: int = 100, 
        status: Optional[str] = None
    ) -> List[Reward]:
        """Get rewards with optional filtering"""
        query = self.db.query(Reward)
        
        if status:
            query = query.filter(Reward.status == status)
        
        return query.offset(skip).limit(limit).all()
    
    def get_reward(self, reward_id: int) -> Optional[Reward]:
        """Get a specific reward by ID"""
        return self.db.query(Reward).filter(Reward.id == reward_id).first()
    
    def create_reward(self, reward: RewardCreate) -> Reward:
        """Create a new reward"""
        db_reward = Reward(**reward.dict())
        
        self.db.add(db_reward)
        self.db.commit()
        self.db.refresh(db_reward)
        return db_reward
    
    def update_reward(self, reward_id: int, reward_update: RewardUpdate) -> Optional[Reward]:
        """Update an existing reward"""
        db_reward = self.get_reward(reward_id)
        if not db_reward:
            return None
        
        update_data = reward_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_reward, field, value)
        
        # Update status based on availability
        if db_reward.quantity_available <= db_reward.quantity_claimed:
            db_reward.status = "Low Stock"
        
        self.db.commit()
        self.db.refresh(db_reward)
        return db_reward
    
    def delete_reward(self, reward_id: int) -> bool:
        """Delete a reward"""
        db_reward = self.get_reward(reward_id)
        if not db_reward:
            return False
        
        self.db.delete(db_reward)
        self.db.commit()
        return True
    
    def get_employee_rewards(
        self, 
        skip: int = 0, 
        limit: int = 100, 
        employee_id: Optional[int] = None,
        reward_type: Optional[str] = None
    ) -> List[EmployeeReward]:
        """Get employee rewards with optional filtering"""
        query = self.db.query(EmployeeReward)
        
        if employee_id:
            query = query.filter(EmployeeReward.employee_id == employee_id)
        
        if reward_type:
            query = query.filter(EmployeeReward.reward_type == reward_type)
        
        return query.order_by(EmployeeReward.awarded_at.desc()).offset(skip).limit(limit).all()
    
    def award_employee_reward(self, reward_data: EmployeeRewardCreate) -> EmployeeReward:
        """Award a reward to an employee"""
        # Check if reward is available
        reward = self.get_reward(reward_data.reward_id)
        if not reward or not reward.is_available:
            raise ValueError("Reward is not available")
        
        # Create employee reward record
        db_employee_reward = EmployeeReward(**reward_data.dict())
        
        # Update reward claimed count
        reward.quantity_claimed += 1
        
        # Update reward status if needed
        if reward.quantity_available <= reward.quantity_claimed:
            reward.status = "Low Stock"
        
        self.db.add(db_employee_reward)
        self.db.commit()
        self.db.refresh(db_employee_reward)
        return db_employee_reward
    
    def get_employee_reward_history(self, employee_id: int):
        """Get reward history for a specific employee"""
        return self.db.query(EmployeeReward)\
            .filter(EmployeeReward.employee_id == employee_id)\
            .order_by(EmployeeReward.awarded_at.desc())\
            .all()
    
    def get_reward_statistics(self):
        """Get overall reward statistics"""
        total_rewards = self.db.query(Reward).count()
        active_rewards = self.db.query(Reward).filter(Reward.status == "Active").count()
        total_awards = self.db.query(EmployeeReward).count()
        
        return {
            "total_rewards": total_rewards,
            "active_rewards": active_rewards,
            "total_awards": total_awards
        }
