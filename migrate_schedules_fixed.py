from app import app, db, Schedule
with app.app_context():
    mapping = {
        1: 'Monday',
        2: 'Tuesday',
        3: 'Wednesday',
        4: 'Thursday',
        5: 'Friday',
        6: 'Saturday',
        7: 'Sunday'
    }
    schedules = Schedule.query.all()
    updated = 0
    for s in schedules:
        # Check if it's an integer or the string representation of one
        val = s.day_of_week
        try:
            val_int = int(val)
            if val_int in mapping:
                s.day_of_week = mapping[val_int]
                updated += 1
        except (ValueError, TypeError):
            continue
            
    db.session.commit()
    print(f"Updated {updated} schedule records.")
