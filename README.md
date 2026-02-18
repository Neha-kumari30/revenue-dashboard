# 📊 Revenue Monitoring & Mutation Analytics Dashboard

A Streamlit-based Revenue Administration Dashboard for tracking mutation applications, monitoring officer performance, and generating automated pending alerts.

---

## 🚀 Project Overview

This dashboard is designed to provide transparency and monitoring capabilities for revenue administration systems. It allows administrators to:

- Track application status (Approved, Pending, Rejected)
- Filter records by District, Block, Halka, and Mauja
- Search applications by person name
- Analyze officer-wise pending performance
- Detect long-pending applications automatically

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Pandas
- Matplotlib

---

## 🔍 Key Features

### ✅ Advanced Filtering
- District-wise filtering
- Block-wise filtering
- Halka and Mauja selection
- Status-based filtering from sidebar
- Optional "All" filter for full dataset view

### 📊 Status Visualization
- Professional centered bar chart
- Color-coded status:
  - 🟠 Approved
  - 🟢 Pending
  - 🔴 Rejected
- Integer-based count display

### 👨‍💼 Officer Performance Analysis
- Average pending days calculation
- Officer-wise pending visualization

### 🚨 Auto Alert System
- Automatically detects applications pending more than 15 days
- Displays alert summary with detailed table

### 🔐 Secure Login
- Basic authentication system using Streamlit session state

---

## 📂 Project Structure

├── app.py
├── mutation_data.csv
├── requirements.txt
└── README.md


---

## ▶️ How to Run Locally

1. Clone the repository:

git clone https://github.com/yourusername/revenue-dashboard.git
cd revenue-dashboard


2. Install dependencies:

pip install -r requirements.txt


3. Run the application:

streamlit run app.py


---

## 🌐 Deployment

This project can be deployed easily using:

- Streamlit Community Cloud
- Render
- Railway
- Any Python hosting platform

---

## 📌 Future Enhancements

- Role-based login (Admin / Officer)
- Export filtered reports to PDF
- Real-time database integration
- Interactive Plotly visualizations
- KPI summary cards

---



This project is for educational and demonstration purposes.
