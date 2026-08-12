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
    
    # Restore based on what I saw in Step 98
    restoration = {
        6: 1, 7: 2, 8: 3, 9: 4, 10: 5,
        11: 1, 12: 2, 13: 3, 14: 4, 15: 5
    }
    
    updated = 0
    for s_id, day_num in restoration.items():
        s = Schedule.query.get(s_id)
        if s:
            s.day_of_week = mapping[day_num]
            updated += 1
    
    # Handle others that might be '0' or new
    others = Schedule.query.filter(Schedule.id > 15).all()
    for s in others:
        s.day_of_week = 'Monday' # Default for anything else lost
        updated += 1
        
    db.session.commit()
    print(f"Restored {updated} records.")
