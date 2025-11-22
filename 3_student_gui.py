import tkinter as tk
from tkinter import messagebox
import pickle
import pandas as pd

# Load your trained model
model = pickle.load(open("5_model.pkl", "rb"))

def predict_score():
    try:
        # Read inputs
        hours = float(entry_hours.get().strip())
        attendance = float(entry_attendance.get().strip())
        past = float(entry_past.get().strip())

        # IMPORTANT: Order MUST match training EXACTLY
        input_df = pd.DataFrame([[
            hours,
            attendance,
            past
        ]], columns=["Hours_Studied", "Attendance", "Past_Score"])

        # Predict
        prediction = model.predict(input_df)[0]

        result_label.config(text=f"Predicted Final Score: {prediction:.2f}")

    except Exception as e:
        messagebox.showerror("Error", f"Input error: {e}")
        print("ACTUAL ERROR:", e)


# ---------------- GUI LAYOUT ----------------

root = tk.Tk()
root.title("Student Score Predictor")
root.geometry("350x350")

# Hours Studied
tk.Label(root, text="Hours Studied").pack()
entry_hours = tk.Entry(root)
entry_hours.pack()

# Attendance
tk.Label(root, text="Attendance (%)").pack()
entry_attendance = tk.Entry(root)
entry_attendance.pack()

# Past Score
tk.Label(root, text="Past Score").pack()
entry_past = tk.Entry(root)
entry_past.pack()

# Button
tk.Button(root, text="Predict Score", command=predict_score).pack(pady=15)

# Result
result_label = tk.Label(root, text="Predicted Final Score:")
result_label.pack()

root.mainloop()




