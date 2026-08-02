# 🎓 Student Performance Analytics Dashboard

A modern interactive dashboard for analyzing student performance using **Python**, **Pandas**, **Seaborn**, **Matplotlib**, **Plotly**, and **Streamlit**.

This project allows users to upload student datasets, analyze academic performance, visualize data through interactive charts, and export reports.

---

## 📸 Dashboard Preview

> Add screenshots inside the **assets/** folder.
![Dashboard Preview](assets/dashboard.png)

Example:

- assets/dashboard.png
- assets/charts.png
- assets/report.png

---

# ✨ Features

- 📂 Upload your own CSV dataset
- 📊 Interactive dashboard
- 📈 Student performance analysis
- 📉 Statistical summary
- 🎯 Dynamic filters
- 🔍 Student search
- 📊 KPI Cards
- 📈 Interactive charts
- 📄 Automatic insights
- 📥 Export CSV
- 📥 Export Excel
- 📄 Export PDF Report

---

# 📊 Dashboard Modules

## 🏠 Dashboard

- General statistics
- KPI cards
- Student table
- Quick insights

## 📊 Analytics

- Descriptive statistics
- Average grade by city
- Average grade by class
- Success rate

## 📈 Charts

- Histogram
- Scatter Plot
- Bar Plot
- Count Plot
- Pie Chart
- Box Plot
- Heatmap

## 📄 Reports

- Export CSV
- Export Excel
- Export PDF

---

# 🛠 Technologies

- Python
- Streamlit
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- ReportLab
- OpenPyXL

---

# 📂 Project Structure

```text
student-performance-dashboard/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── assets/
│   └── logo.png
│
├── data/
│   └── students.csv
│
├── exports/
│
├── reports/
│
├── styles/
│   └── style.css
│
├── utils/
│   ├── loader.py
│   ├── cleaner.py
│   ├── statistics.py
│   ├── recommendation.py
│   ├── plots.py
│   └── exporter.py
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/DohaElamime/student-performance-dashboard.git
```

Go to the project folder

```bash
cd student-performance-dashboard
```

Create a virtual environment (optional)

```bash
conda create -n student-dashboard python=3.12 -y

conda activate student-dashboard
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the application

```bash
streamlit run app.py
```

The application will be available at:

```
http://localhost:8501
```

---

# 📊 Dataset

The application works with CSV files.

Example columns:

| Column |
|---------|
| ID |
| Nom |
| Age |
| Sexe |
| Ville |
| Classe |
| Math |
| Physique |
| Francais |
| Anglais |
| Absences |

The application automatically calculates:

- Average Grade
- Mention
- Result

---

# 📈 Charts Included

- Histogram
- Scatter Plot
- Count Plot
- Pie Chart
- Bar Chart
- Box Plot
- Heatmap

---

# 📄 Export Options

- CSV
- Excel
- PDF

---

# 🎯 Future Improvements

- Authentication system
- Database integration
- AI-powered insights
- Machine Learning predictions
- Student ranking system
- Responsive UI improvements
- Dark mode
- Dashboard deployment

---

# 👨‍💻 Author

**Doha Elamime**

Engineering Student

Specialization: Computer Engineering

GitHub:
https://github.com/DohaElamime

---

# ⭐ Support

If you like this project, don't forget to ⭐ the repository.

---

# 📜 License

This project is released under the MIT License.