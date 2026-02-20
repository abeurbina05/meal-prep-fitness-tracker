import sqlite3
from datetime import date

def log_workout(exercise, weight, sets, reps):
    conn = sqlite3.connect('fitness_tracker.db')
    cursor = conn.cursor()
    
    # Grab today's date in YYYY-MM-DD format
    today = date.today().strftime("%Y-%m-%d")
    
    # Insert the workout parameters into the database
    cursor.execute('''
        INSERT INTO Workout_Log (workout_date, exercise_name, weight_lbs, sets, reps)
        VALUES (?, ?, ?, ?, ?)
    ''', (today, exercise, weight, sets, reps))
    
    # Save the changes and close the connection
    conn.commit()
    conn.close()
    
    print(f"✅ Logged successfully: {today} | {exercise} | {sets} sets of {reps} reps @ {weight}lbs")

# --- TEST THE LOGGER ---
# Let's log a couple of exercises to make sure it works
log_workout('Heavy Bag Rounds', 0, 5, 3) # 5 sets of 3-minute rounds
log_workout('Bench Press', 185, 3, 8)
log_workout('Squat', 225, 4, 6)