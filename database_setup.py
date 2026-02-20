import sqlite3

#1 connect to database
conn = sqlite3.connect("fitness_tracker.db")
cursor = conn.cursor()

# create the ingredients table 
cursor.execute('''
CREATE TABLE IF NOT EXISTS Ingredients (
    ingredient_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL,
    calories_per_100g REAL NOT NULL,
    protein_per_100g REAL NOT NULL,
    carbs_per_100g REAL NOT NULL,
    fats_per_100g REAL NOT NULL
)
''')

# create workout log 
cursor.execute('''
CREATE TABLE IF NOT EXISTS Workout_Log (
    log_id INTEGER PRIMARY KEY AUTOINCREMENT,
    workout_date DATE DEFAULT CURRENT_DATE,
    exercise_name TEXT NOT NULL,
    weight_lbs REAL NOT NULL,
    sets INTEGER NOT NULL,
    reps INTEGER NOT NULL
)
''')

# save the changes and close connection 
conn.commit()
conn.close()

print("Database and tables created successfully!")