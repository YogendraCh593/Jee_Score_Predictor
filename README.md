# 🎯 JEE Score Predictor

## 📌 Overview

JEE Score Predictor is a Machine Learning web application that predicts a student's expected JEE score based on their preparation details. The application uses a **Linear Regression** model trained on a dataset of student preparation records and provides instant predictions through an interactive **Streamlit** interface.

---

## 🚀 Features

* Predicts JEE score instantly
* Interactive and user-friendly Streamlit interface
* Handles missing mock test data
* Real-time prediction based on user inputs
* Displays predicted score with performance feedback

---

## 📊 Input Parameters

The prediction is based on the following factors:

* 📚 Study Hours
* 💻 Practice Hours
* 📝 Number of PYQs Solved
* 🏫 Attendance Percentage
* 📖 Study Materials Used
* 🎯 Mock Test Average (Optional)

---

## 🤖 Machine Learning Algorithm

**Linear Regression**

The model learns the relationship between the preparation parameters and the final JEE score, enabling it to predict scores for new inputs.

---

## 🛠️ Technologies Used

* Python
* Pandas
* Scikit-learn
* Streamlit
* OpenPyXL
* Pickle

---

## 📂 Project Structure

```text
JEE_Score_Predictor/
│
├── jee.py
├── train_model.py
├── jee_model.pkl
├── JEE_Score_Dataset_400.xlsx
├── requirements.txt
└── README.md
```

---

## 🔄 Project Workflow

1. Created a dataset containing 400 student records.
2. Performed data preprocessing.
3. Handled missing values.
4. Encoded categorical features.
5. Split the dataset into training and testing sets.
6. Trained the model using the **Linear Regression** algorithm.
7. Evaluated the model's performance.
8. Saved the trained model as `jee_model.pkl`.
9. Developed an interactive Streamlit application for real-time score prediction.

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/jee-score-predictor.git
```

Move into the project directory:

```bash
cd jee-score-predictor
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run jee.py
```

---

## 📈 Future Improvements

* Support additional Machine Learning algorithms such as Random Forest and XGBoost.
* Improve prediction accuracy with a larger and more diverse dataset.
* Add performance visualizations and analytics.
* Estimate percentile and rank alongside the predicted score.

---

## 👨‍💻 Author

Developed by **Yogendra**

If you found this project helpful, feel free to ⭐ the repository and share your feedback!
