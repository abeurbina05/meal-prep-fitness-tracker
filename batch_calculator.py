import sqlite3

def calculate_batch_macros(recipe, servings):
    #connect to database
    conn = sqlite3.connect('fitness_tracker.db')
    cursor = conn.cursor()

    #variables 
    total_cals = 0
    total_protein = 0
    total_carbs = 0
    total_fats = 0

    print(f"\n--- Batch Calculator ({servings}) Servings) ---")

    # loop through each ingredient 
    for item, weight_in_grams in recipe.items():
        # bring up the ingredient in recipe
        cursor.execute("SELECT calories_per_100g, protein_per_100g, carbs_per_100g, fats_per_100g FROM Ingredients WHERE name = ?", (item,))
        result = cursor.fetchone()

        if result:
            cals_100, prot_100, carbs_100, fats_100 = result

            # Math (total weight. / 100 ) * marco per 100g 
            multiplier = weight_in_grams / 100
            
            total_cals += cals_100 * multiplier
            total_protein += prot_100 * multiplier
            total_carbs += carbs_100 * multiplier
            total_fats += fats_100 * multiplier
            
            print(f"Added {weight_in_grams}g of {item}")
        else:
            print(f"⚠️ Warning: '{item}' not found in database.")

    conn.close()

    # Calculate per serving
    print("\n--- MACROS PER SERVING ---")
    print(f"Calories: {total_cals / servings:.0f} kcal")
    print(f"Protein:  {total_protein / servings:.1f} g")
    print(f"Carbs:    {total_carbs / servings:.1f} g")
    print(f"Fats:     {total_fats / servings:.1f} g")
    print("--------------------------\n")

# --- TEST THE ENGINE ---
# Here is an example of a bulk batch: 800g of raw chicken and 300g of uncooked rice
my_meal_prep = {
    'Chicken Breast (Raw)': 800,
    'White rice (Uncooked)': 300,
    'Brocoli (Raw)': 250
}

# Let's say we divide this big batch into 4 containers
calculate_batch_macros(my_meal_prep, servings=4)