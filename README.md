# 💼 Employee Salary Analysis System

A menu-driven Python application built using **Pandas and NumPy** to clean, analyze, and generate insights from employee salary data.

This project demonstrates practical data cleaning, aggregation, and statistical analysis techniques used in real-world business environments.

---

## 🚀 Project Overview

The Employee Salary Analysis System processes employee datasets that may contain:

- Duplicate records
- Missing salary or bonus values
- Inconsistent data entries

The system cleans the data and provides analytical insights such as department-wise salary analysis and highest paid employee detection.

---

## 📌 Features

### 📁 File Handling
- Load employee dataset (CSV file)
- Dynamic file reading using Pandas

---

### 🧹 Data Cleaning
- Remove duplicate employee records
- Convert salary and bonus columns to numeric
- Handle missing salary values (fill with mean)
- Handle missing bonus values (fill with 0)
- Create new column: `total_compensation`

---

### 📊 Data Analysis
- View cleaned dataset
- Show dataset information
- Calculate department-wise average compensation
- Identify highest paid employee
- Generate summary statistics

---

## 🏗 Project Structure
employee_salary_analysis/
│
├── main.py
└── README.md

I had also provided a small sample data to check the code


---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy

---

## 🧠 Concepts Implemented

- Data Cleaning (drop_duplicates, fillna)
- Data Type Conversion (pd.to_numeric)
- Feature Engineering (Total Compensation column)
- Aggregation (groupby + mean)
- Statistical Summary (describe)
- Maximum Value Detection (idxmax)
- Menu-Driven Program Structure
- Modular Function Design

---

## 📂 Dataset Structure

Example CSV structure:
emp_id,name,department,experience,salary,bonus
101,Aman,IT,3,50000,5000
102,Riya,HR,5,60000,
103,Raj,IT,4,70000,6000


---

##  Install required libraries:

```bash
pip install pandas numpy

```


