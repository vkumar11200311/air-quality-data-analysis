
# Air Quality Data Analysis

## Project Overview

This project analyzes air pollution data using **Python, NumPy, and Pandas**.
The goal is to understand pollution patterns, identify the most polluted days, and analyze pollutant trends over time.

The project demonstrates key **Data Analyst skills** such as data cleaning, statistical analysis, aggregation, and time-series handling.

---

## Dataset

The dataset contains air quality measurements with the following columns:

* Date
* PM2.5
* PM10
* NO2
* SO2
* CO
* AQI (Air Quality Index)

---

## Project Objectives

* Clean and preprocess air quality data
* Perform statistical analysis on pollutants
* Identify the most polluted days
* Analyze monthly pollution trends
* Calculate moving averages for pollution levels
* Classify air quality levels based on AQI

---

## Technologies Used

* Python
* Pandas
* NumPy
* Jupyter Notebook

---

## Project Structure

```
air-quality-analysis
│
├── data
│   └── air_quality.xlsx
│
├── notebooks
│   └── analysis.ipynb
│
├── src
│   └── air_quality_analysis.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Key Analysis Performed

### Data Cleaning

* Handling missing values
* Removing duplicate records

### Time-Series Analysis

* Converting date columns
* Monthly pollution trends

### Statistical Analysis

* Mean AQI
* Standard deviation
* Maximum and minimum AQI

### Pollution Insights

* Most polluted days
* Cleanest days
* Pollutant variation analysis
* Correlation between pollutants

### Moving Average Analysis

7-day moving average for PM2.5 to observe pollution trends.

### AQI Classification

Air quality categorized into:

* Good
* Moderate
* Poor
* Very Poor

---

## How to Run the Project

1. Clone the repository

```
git clone https://github.com/vkumar11200311/air-quality-analysis.git
```

2. Install dependencies

```
pip install -r requirements.txt
```

3. Run the analysis script

```
python src/air_quality_analysis.py
```

---

## Key Insights

* PM2.5 is the major contributor to pollution levels.
* AQI values show significant variation across days.
* Certain months experience higher pollution levels.
* Moving averages reveal pollution trends over time.

---

## Author

Vishal kumar


Data analysis project created for portfolio and learning purposes.
