# SmartCity Django Project

SmartCity is a modular Django web application for managing urban mobility resources: routes, intersections, vehicles, traffic lights, incidents, rerouting, parking and EV charging.

## Main modules
- **traffic**: routes, intersections, lanes
- **vehicles**: standard and priority vehicles, mission tracking
- **signals**: traffic lights and state history
- **incidents**: incidents, affected routes, impacted vehicles, rerouting
- **parking**: parking lots, EV stations, parking records
- **dashboard**: global statistics
- **accounts**: login, registration and role-based access

## Minimum requirements covered
- Django authentication
- More than 6 linked models
- CRUD pages outside Django admin
- Search and filtering
- Form validation
- Global dashboard
- Role-based access (admin vs read-only users)

## Run
```bash
python -m venv env
source env/bin/activate   # Linux/macOS
# or env\Scripts\activate on Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Notes
- `db.sqlite3` is included for demo purposes.
- Admin users can create/update/delete records.
- Regular users can consult data in read-only mode.
