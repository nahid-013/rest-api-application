from __future__ import annotations

from typing import Iterable, List, Optional, Tuple

from sqlalchemy import select, func, literal
from sqlalchemy.orm import Session
from sqlalchemy.sql import Select

from .models import Activity, Building, Organization, OrganizationPhone, organization_activity


def get_organization(db: Session, org_id: int) -> Optional[Organization]:
    return db.get(Organization, org_id)


def list_buildings(db: Session) -> List[Building]:
    return list(db.scalars(select(Building).order_by(Building.id)))


def organizations_by_building(db: Session, building_id: int) -> List[Organization]:
    stmt = (
        select(Organization)
        .where(Organization.building_id == building_id)
        .order_by(Organization.id)
    )
    return list(db.scalars(stmt))


def descendant_activity_ids(db: Session, root_activity_id: int) -> List[int]:
    # recursive CTE for descendants
    from sqlalchemy import union_all
    from sqlalchemy.orm import aliased

    a = aliased(Activity)
    cte = select(Activity.id).where(Activity.id == root_activity_id).cte(recursive=True)
    descendants = (
        select(a.id).where(a.parent_id == cte.c.id)
    )
    cte = cte.union_all(descendants)

    result = db.execute(select(cte.c.id))
    return [row[0] for row in result]


def activity_by_name(db: Session, name: str) -> Optional[Activity]:
    return db.scalar(select(Activity).where(func.lower(Activity.name) == func.lower(literal(name))).limit(1))


def organizations_by_activity(db: Session, activity_id: int) -> List[Organization]:
    ids = descendant_activity_ids(db, activity_id)
    if not ids:
        return []
    stmt = (
        select(Organization)
        .join(organization_activity, Organization.id == organization_activity.c.organization_id)
        .where(organization_activity.c.activity_id.in_(ids))
        .group_by(Organization.id)
        .order_by(Organization.id)
    )
    return list(db.scalars(stmt))


def organizations_by_activity_name(db: Session, name: str) -> List[Organization]:
    activity = activity_by_name(db, name)
    if not activity:
        return []
    return organizations_by_activity(db, activity.id)


def organizations_in_rectangle(
    db: Session,
    min_lat: float,
    max_lat: float,
    min_lng: float,
    max_lng: float,
) -> List[Organization]:
    stmt = (
        select(Organization)
        .join(Building, Organization.building_id == Building.id)
        .where(Building.latitude.between(min_lat, max_lat))
        .where(Building.longitude.between(min_lng, max_lng))
        .order_by(Organization.id)
    )
    return list(db.scalars(stmt))


def organizations_within_radius(
    db: Session,
    center_lat: float,
    center_lng: float,
    radius_km: float,
) -> List[Organization]:
    R = 6371.0

    lat1 = func.radians(center_lat)
    lng1 = func.radians(center_lng)
    lat2 = func.radians(Building.latitude)
    lng2 = func.radians(Building.longitude)

    dlat = lat2 - lat1
    dlng = lng2 - lng1

    a = func.pow(func.sin(dlat / 2.0), 2) + func.cos(lat1) * func.cos(lat2) * func.pow(
        func.sin(dlng / 2.0), 2
    )
    c = 2 * func.asin(func.sqrt(a))
    distance_km = R * c

    stmt = (
        select(Organization)
        .join(Building, Organization.building_id == Building.id)
        .where(distance_km <= radius_km)
        .order_by(Organization.id)
    )
    return list(db.scalars(stmt))


