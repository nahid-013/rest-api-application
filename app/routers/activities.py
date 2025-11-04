from __future__ import annotations

from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..auth import api_key_auth
from ..db import get_db
from .. import schemas
from ..models import Activity
from .. import crud


router = APIRouter(prefix="/activities", tags=["activities"], dependencies=[Depends(api_key_auth)])


@router.get("", response_model=List[schemas.Activity])
def list_activities(db: Session = Depends(get_db)):
    return list(db.scalars(select(Activity).order_by(Activity.id)))


@router.get("/{activity_id}", response_model=schemas.Activity)
def get_activity(activity_id: int, db: Session = Depends(get_db)):
    act = db.get(Activity, activity_id)
    if not act:
        raise HTTPException(status_code=404, detail="Activity not found")
    return act


@router.get("/{activity_id}/descendants", response_model=List[int])
def get_activity_descendants(activity_id: int, db: Session = Depends(get_db)):
    return crud.descendant_activity_ids(db, activity_id)


