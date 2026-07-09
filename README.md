# 🚀 Startup Funding Analysis Dashboard

A data analysis dashboard built using **Python**, **Pandas**, **Matplotlib**, and **Streamlit** to explore startup funding data. The application allows users to analyze funding trends, startup details, and investor activities through an interactive web interface.

---

# 📌 Features

## 1. Overall Analysis

* Displays total funding raised by all startups.
* Shows the highest funding received by a startup.
* Calculates the average funding per startup.
* Displays the total number of funded startups.
* Month-over-Month (MoM) funding trend.
* Month-wise funding count.

---

## 2. Startup Analysis

For any selected startup, the dashboard displays:

* Industry
* Sub Industry
* City
* Funding history
* Total funding raised
* Number of funding rounds
* Year-on-Year funding trend
* Top investors
* Similar startups from the same industry

---

## 3. Investor Analysis

For any selected investor, the dashboard displays:

* Most recent investments
* Biggest investments
* Sectors invested in
* Investment stages
* Cities invested in
* Year-on-Year investment trend
* Similar investors

---

# 🛠️ Technologies Used

* Python
* Streamlit
* Pandas
* Matplotlib

---

# 📂 Project Structure

```
Startup-Funding-Analysis/
│
├── app.py
├── startup cleaned.csv
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 📊 Dataset

The project uses a cleaned startup funding dataset (`startup cleaned.csv`) containing information such as:

* Startup Name
* Industry (Vertical)
* Sub Industry
* City
* Investors
* Funding Round
* Funding Amount
* Funding Date

---

# 🚀 Installation

Clone the repository

```bash
git clone <repository-url>
```

Move into the project directory

```bash
cd Startup-Funding-Analysis
```

Create a virtual environment (recommended)

```bash
python -m venv .venv
```

Activate the virtual environment

**Windows**

```bash
.venv\Scripts\activate
```

**macOS/Linux**

```bash
source .venv/bin/activate
```

Install the required packages

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Application

Start the Streamlit server using:

```bash
streamlit run app.py
```

The application will automatically open in your default web browser.

---

# 📈 Dashboard Sections

### Overall Analysis

* Funding statistics
* Monthly funding trends
* Investment count trends

### Startup Analysis

* Startup profile
* Funding history
* Funding rounds
* Top investors
* Similar startups

### Investor Analysis

* Recent investments
* Largest investments
* Sector-wise investments
* Stage-wise investments
* City-wise investments
* Year-on-Year investments
* Similar investors

---

# 📸 Screenshots

You can add screenshots of your dashboard here.

Example:

```
screenshots/
├── overall_analysis.png
├── startup_analysis.png
└── investor_analysis.png
```

---

# 📦 Requirements

```
streamlit
pandas
matplotlib
```

---

# 🎯 Future Improvements

* Add interactive charts using Plotly.
* Include funding filters by year.
* Add startup search functionality.
* Improve dashboard UI and styling.
* Add investor comparison feature.
* Deploy the application on Streamlit Community Cloud.

---

# 👨‍💻 Author

**Vallabhaneni Chenchaiah**

Aspiring AI Engineer | Machine Learning Enthusiast | Python Developer

---

# 📄 License

This project is intended for educational and learning purposes.
