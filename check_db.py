from app import app, db, User, StudentClass, Class, Schedule, Subject
with app.app_context():
    print("--- Users ---")
    users = User.query.all()
    for u in users:
        print(f"ID: {u.id}, Username: {u.username}, Role: {u.role}")
    
    print("\n--- Student Classes ---")
    scs = StudentClass.query.all()
    for sc in scs:
        print(f"Student ID: {sc.student_id}, Class ID: {sc.class_id}")
        
    print("\n--- Classes ---")
    cls = Class.query.all()
    for c in cls:
        print(f"ID: {c.id}, Name: {c.class_name}")

    print("\n--- Schedules ---")
    schedules = Schedule.query.all()
    for s in schedules:
        print(f"ID: {s.id}, Class ID: {s.class_id}, Day: '{s.day_of_week}', Subject: {s.subject_id}")
