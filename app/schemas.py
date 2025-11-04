from __future__ import annotations

from pydantic import BaseModel, Field
from typing import List, Optional


class ActivityBase(BaseModel):
    name: str
    description: Optional[str] = None
    parent_id: Optional[int] = Field(default=None)


class Activity(ActivityBase):
    id: int

    class Config:
        from_attributes = True


class BuildingBase(BaseModel):
    address: str
    latitude: float
    longitude: float


class Building(BuildingBase):
    id: int

    class Config:
        from_attributes = True


class OrganizationPhone(BaseModel):
    id: int
    phone_number: str

    class Config:
        from_attributes = True


class OrganizationBase(BaseModel):
    name: str
    building_id: int


class Organization(OrganizationBase):
    id: int
    phones: List[OrganizationPhone] = []
    activities: List[Activity] = []
    building: Optional[Building] = None

    class Config:
        from_attributes = True


