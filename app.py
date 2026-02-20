import streamlit as st
import sqlite3
import pandas as pd

# Set up the page
st.set_page_config(page_title="My Health App", layout="centered")
st.title("Health & Prep Hub")

# Create two tabs for our two engines
tab1, tab2 = st.tabs(["Iron Log 🏋️", "Prep Lab 🍲"])

# --- TAB 1: IRON LOG ---
with tab1:
    st.header("Log a Workout")
    
    # Create input fields for the user
    exercise = st.text_input("Exercise Name", placeholder="e.g., Bench Press, Heavy Bag")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        weight = st.number_input("Weight (lbs)", min_value=0, step=5)
    with col2:
        sets = st.number_input("Sets", min_value=1, step=1)
    with col3:
        reps = st.number_input("Reps", min_value=1, step=1)
        
    # Create a submit button
    if st.button("Save Workout"):
        if exercise:
            # Connect and insert
            conn = sqlite3.connect('fitness_tracker.db')
            cursor = conn.cursor()
            cursor.execute("INSERT INTO Workout_Log (exercise_name, weight_lbs, sets, reps) VALUES (?, ?, ?, ?)", (exercise, weight, sets, reps))
            conn.commit()
            conn.close()
            st.success(f"✅ Logged: {sets} sets of {reps} {exercise} @ {weight}lbs")
        else:
            st.warning("Please enter an exercise name.")

    st.divider()
    
    # Display the recent workout history
    st.subheader("Recent Workouts")
    conn = sqlite3.connect('fitness_tracker.db')
    df = pd.read_sql_query("SELECT workout_date as Date, exercise_name as Exercise, weight_lbs as Weight, sets as Sets, reps as Reps FROM Workout_Log ORDER BY log_id DESC LIMIT 5", conn)
    
    # THIS LINE IS FIXED to handle the warning
    st.dataframe(df, width='stretch', hide_index=True)
    conn.close()

# --- TAB 2: PREP LAB ---
with tab2:
    st.header("Meal Prep Calculator")
    st.write("The visual interface for your batch calculator is under construction. Coming next!")