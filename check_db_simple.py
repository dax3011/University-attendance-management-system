from app import app, db, User, StudentClass, Schedule
with app.app_context():
    print("--- Students and their Classes ---")
    students = User.query.filter_by(role='student').all()
    for s in students:
        sc = StudentClass.query.filter_by(student_id=s.id).first()
        if sc:
            print(f"Student: {s.username} (ID: {s.id}) -> Class ID: {sc.class_id}")
            schedules = Schedule.query.filter_by(class_id=sc.class_id).all()
            print(f"  Schedules found: {len(schedules)}")
            for sch in schedules:
                print(f"    Day: {sch.day_of_week}, Subject: {sch.subject_id}")
        else:
            print(f"Student: {s.username} (ID: {s.id}) -> No Class Assigned")
