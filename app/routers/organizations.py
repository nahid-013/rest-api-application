from __future__ import annotations

from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from ..auth import api_key_auth
from ..db import get_db
from .. import schemas
from .. import crud


router = APIRouter(prefix="/organizations", tags=["organizations"], dependencies=[Depends(api_key_auth)])


@router.get("/{organization_id}", response_model=schemas.Organization)
def get_organization(organization_id: int, db: Session = Depends(get_db)):
    org = crud.get_organization(db, organization_id)
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    return org


@router.get("", response_model=List[schemas.Organization])
def list_organizations(
    building_id: Optional[int] = Query(default=None),
    activity_id: Optional[int] = Query(default=None),
    activity_name: Optional[str] = Query(default=None),
    min_lat: Optional[float] = Query(default=None),
    max_lat: Optional[float] = Query(default=None),
    min_lng: Optional[float] = Query(default=None),
    max_lng: Optional[float] = Query(default=None),
    lat: Optional[float] = Query(default=None),
    lng: Optional[float] = Query(default=None),
    radius_km: Optional[float] = Query(default=None),
    db: Session = Depends(get_db),
):
    if building_id is not None:
        return crud.organizations_by_building(db, building_id)
    if activity_id is not None:
        return crud.organizations_by_activity(db, activity_id)
    if activity_name is not None:
        return crud.organizations_by_activity_name(db, activity_name)

    if (
        min_lat is not None
        and max_lat is not None
        and min_lng is not None
        and max_lng is not None
    ):
        return crud.organizations_in_rectangle(db, min_lat, max_lat, min_lng, max_lng)

    if lat is not None and lng is not None and radius_km is not None:
        return crud.organizations_within_radius(db, lat, lng, radius_km)

    return []


