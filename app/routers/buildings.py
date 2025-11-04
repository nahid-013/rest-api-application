from __future__ import annotations

from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..auth import api_key_auth
from ..db import get_db
from .. import schemas
from .. import crud


router = APIRouter(prefix="/buildings", tags=["buildings"], dependencies=[Depends(api_key_auth)])


@router.get("", response_model=List[schemas.Building])
def list_buildings(db: Session = Depends(get_db)):
    return crud.list_buildings(db)


