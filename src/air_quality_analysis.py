import pandas as pd
import numpy as np


def load_data(path):
    """Load dataset"""
    df = pd.read_excel(path)
    return df


def clean_data(df):
    """Perform data cleaning"""

    # remove duplicates
    df = df.drop_duplicates()

    # fill missing values
    df = df.fillna(df.mean(numeric_only=True))

    return df


def convert_date(df):
    """Convert date column to datetime and extract month"""

    df['date'] = pd.to_datetime(df['date'])
    df['month'] = df['date'].dt.month

    return df


def statistical_analysis(df):
    """NumPy statistical analysis"""

    mean_aqi = np.mean(df['AQI'])
    std_aqi = np.std(df['AQI'])
    max_aqi = np.max(df['AQI'])
    min_aqi = np.min(df['AQI'])

    print("\nAQI Statistics")
    print("-------------------")
    print("Mean AQI:", mean_aqi)
    print("Standard Deviation:", std_aqi)
    print("Maximum AQI:", max_aqi)
    print("Minimum AQI:", min_aqi)


def most_polluted_days(df):
    """Top 10 polluted days"""

    worst_days = df.sort_values(by="AQI", ascending=False).head(10)

    print("\nTop 10 Most Polluted Days")
    print(worst_days[['date','AQI']])


def monthly_trend(df):
    """Monthly AQI trend"""

    monthly_aqi = df.groupby("month")["AQI"].mean()

    print("\nMonthly Average AQI")
    print(monthly_aqi)


def pollutant_analysis(df):
    """Mean pollutant levels"""

    pollutants = ['PM2.5','PM10','NO2','SO2','CO']

    pollutant_mean = df[pollutants].mean()

    print("\nAverage Pollutant Levels")
    print(pollutant_mean)


def pollution_variation(df):
    """Pollutant standard deviation"""

    pollutants = ['PM2.5','PM10','NO2','SO2','CO']

    variation = df[pollutants].std()

    print("\nPollution Variation (Std Dev)")
    print(variation)


def moving_average(df):
    """Calculate moving average"""

    df['PM2.5_MA7'] = df['PM2.5'].rolling(window=7).mean()

    print("\nPM2.5 Moving Average (first 10 rows)")
    print(df[['date','PM2.5','PM2.5_MA7']].head(10))


def correlation_analysis(df):
    """Correlation between pollutants"""

    corr = df[['PM2.5','PM10','NO2','SO2','CO','AQI']].corr()

    print("\nCorrelation Matrix")
    print(corr)


def categorize_aqi(aqi):
    """Categorize AQI levels"""

    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Moderate"
    elif aqi <= 200:
        return "Poor"
    else:
        return "Very Poor"


def add_aqi_category(df):
    """Add AQI category column"""

    df['AQI_Category'] = df['AQI'].apply(categorize_aqi)

    print("\nAQI Category Counts")
    print(df['AQI_Category'].value_counts())

    return df


def main():

    path = "../data/air_quality.xlsx"

    df = load_data(path)

    df = clean_data(df)

    df = convert_date(df)

    statistical_analysis(df)

    most_polluted_days(df)

    monthly_trend(df)

    pollutant_analysis(df)

    pollution_variation(df)

    moving_average(df)

    correlation_analysis(df)

    df = add_aqi_category(df)


if __name__ == "__main__":
    main()