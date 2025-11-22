import tkinter as tk
from tkinter import messagebox
import pickle
import pandas as pd

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

def predict_score():
    try:
        # Get inputs
        hours = float(entry_hours.get().strip())
        attendance = float(entry_attendance.get().strip())
        past_score = float(entry_pastscore.get().strip())

        # IMPORTANT: Order must match training
        input_df = pd.DataFrame([[
            hours,
            attendance,
            past_score
        ]], columns=["Hours_Studied", "Attendance", "Past_Score"])

        prediction = model.predict(input_df)[0]
        result_label.config(text=f"Predicted Final Score: {prediction:.2f}")

    except Exception as e:
        messagebox.showerror("Error", f"Input error: {e}")
        print("ACTUAL ERROR:", e)


# GUI window
root = tk.Tk()
root.title("Student Final Score Predictor")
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
entry_pastscore = tk.Entry(root)
entry_pastscore.pack()

# Predict button
predict_btn = tk.Button(root, text="Predict Score", command=predict_score)
predict_btn.pack(pady=15)

# Result label
result_label = tk.Label(root, text="Predicted Final Score:")
result_label.pack()

root.mainloop()

