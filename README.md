
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload


- GET `/organizations?building_id=...`
- GET `/organizations?activity_id=...`
- GET `/organizations?activity_name=...`
- GET `/organizations?min_lat=..&max_lat=..&min_lng=..&max_lng=..`
- GET `/organizations?lat=..&lng=..&radius_km=..`
- GET `/organizations/{id}`
- GET `/buildings`
- GET `/activities`
- GET `/activities/{id}`
- GET `/activities/{id}/descendants`

# rest-api-application
