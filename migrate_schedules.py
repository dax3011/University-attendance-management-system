from app import app, db, Schedule
with app.app_context():
    mapping = {
        '1': 'Monday',
        '2': 'Tuesday',
        '3': 'Wednesday',
        '4': 'Thursday',
        '5': 'Friday',
        '6': 'Saturday',
        '7': 'Sunday'
    }
    schedules = Schedule.query.all()
    updated = 0
    for s in schedules:
        if s.day_of_week in mapping:
            s.day_of_week = mapping[s.day_of_week]
            updated += 1
    db.session.commit()
    print(f"Updated {updated} schedule records.")
