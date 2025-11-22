🎓 Student Performance Prediction System

This project predicts a student\'s Final Exam Score based on three input
factors:

📘 Hours Studied

🏫 Attendance Percentage

📄 Previous Academic Score

The system uses a Machine Learning model (Linear Regression) trained on
a dataset and provides predictions through a Tkinter-based GUI
application.

📁 Project Structure File Name Description student_scores.csv Dataset
used for training the machine learning model train_model.py Script to
train the model and generate model.pkl model.pkl Saved trained machine
learning model student_gui.py Graphical interface that allows users to
enter values and get predictions 🚀 Features

✔️ User-friendly GUI built using Tkinter ✔️ Machine Learning model
trained using Scikit-Learn ✔️ Real-time prediction based on user input
✔️ Modular and clean implementation

🧠 How the Model Works

The machine learning model uses Linear Regression to analyze how each
input variable affects the final score. The following columns are used
as features:

Hours_Studied

Attendance

Past_Score

The target column for prediction is:

Final_Score

🛠️ Installation & Setup 1️⃣ Install Required Libraries

Make sure Python 3 is installed, then run:

pip install pandas scikit-learn tkinter

Note: tkinter is built-in for most Python installs. If missing, install
via system package manager.

2️⃣ Train the Model (Optional)

If you want to retrain the model, run:

python train_model.py

This will generate an updated model.pkl.

3️⃣ Run the GUI Application

To launch the prediction app, run:

python student_gui.py

🖼️ Preview (GUI)

Enter the required values:

Hours studied

Attendance percentage

Previous score

Click Predict Score

The system displays an estimated final score.

📊 Example Prediction Input Value Hours Studied 5 Attendance 92% Past
Score 78

➡️ Output Example:

Predicted Final Score: 83.45

📌 Future Improvements

🔹 Add more features like assignments, sleep hours, study pattern 🔹
Improve prediction accuracy using advanced ML models 🔹 Convert GUI into
a Web Application

👩‍💻 Author

Project by: SHREYA SINGH Registration NO.- 25BCY10083
