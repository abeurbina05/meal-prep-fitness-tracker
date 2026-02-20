import sqlite3

# connect 
conn = sqlite3.connect("fitness_tracker.db")
cursor = conn.cursor()

#List ingredients 
#Format name, calories, protein, carbs, fats
staple_foods = [
    ('Chicken Breast (Raw)', 120, 22.5, 0, 2.6), 
    ('White rice (Uncooked)', 365, 7.1, 80, 0.7),
    ('Brocoli (Raw)', 34, 2.8, 6.6, 0.4), 
    ('Olive oil', 884, 0, 0, 100), 
    ('Ground beef 93/7 (Raw)', 150, 21, 0, 7)

]

# Insert the data into the Ingredients table
# We use INSERT OR IGNORE so if you run this twice, it won't crash or create duplicates
cursor.executemany('''
    INSERT OR IGNORE INTO Ingredients (name, calories_per_100g, protein_per_100g, carbs_per_100g, fats_per_100g)
    VALUES (?, ?, ?, ?, ?)
''', staple_foods)

# Save and close
conn.commit()
conn.close()

print("Staple ingredients successfully added to the database!")