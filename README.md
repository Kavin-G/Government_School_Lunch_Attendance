# 🍛 Government School Lunch Attendance System

A Streamlit-based application for managing the Government School Lunch Attendance Register.

---

## Features

- 🏫 School Name
- 📅 Academic Year Selection
- 📆 Month Selection
- 🎓 June School Reopening Day
- 🚫 Automatically removes Sundays
- 🎉 Automatically removes Tamil Nadu Government Holidays
- ☑️ Working Saturday Selection
- 📊 Daily Attendance Entry
- 📈 Automatic Total Calculation
- 📅 Total Working Days
- 📥 Export Attendance to Excel
- 💾 Save Attendance
- 📂 Open Attendance

---

## Project Structure

```
Government_School_Lunch_V2/
│
├── app.py
├── tn_holidays.py
├── excel_export.py
├── requirements.txt
└── README.md
```

---

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
streamlit run app.py
```

or

```bash
python -m streamlit run app.py
```

---

## Excel Export

The application exports attendance to Microsoft Excel (.xlsx) using **OpenPyXL**.

---

## Developed By

**Kavin G**

Version **2.0**

Government School Lunch Attendance System