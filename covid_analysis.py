#Import In-built python libraries
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os
import time

os.makedirs('charts', exist_ok=True)

def timer(func):
    def wrapper(*args,**kwargs):
        start = time.time()
        result = func(*args,**kwargs)
        end = time.time()
        print(f'{func.__name__} took {end - start:.2f} seconds')
        return result
    return wrapper

@timer
def load_data():
    df = pd.read_csv('ca-covid.csv')
    df['date'] = pd.to_datetime(df['date'], format='%d.%m.%y')
    df = df.sort_values('date')
    df = df.set_index('date')
    return df

@timer
def calculate_metrics(df):
    # calculates rolling average, monthly totals, death rate
    df['7_day_average'] = df['cases'].rolling(window=7).mean()
    monthly = df["cases"].resample("ME").sum()
    monthly_deaths = df['deaths'].resample('ME').sum()
    death_rate = (monthly_deaths/monthly) * 100
    death_rate.index = death_rate.index.strftime('%B')
    monthly.index = monthly.index.strftime('%B')
    monthly_deaths.index = monthly_deaths.index.strftime('%B')
    return monthly,monthly_deaths,death_rate

@timer
def get_insights(df, monthly, monthly_deaths, death_rate):
    # finds peak day, worst week, cumulative totals
    peak_day = df['cases'].idxmax()
    peak_cases = df['cases'].max()
    
    total_cases = df['cases'].sum()
    total_deaths = df['deaths'].sum()

    print("---- KEY INSIGHTS ----")
    print(f'Peak day: {peak_day.strftime("%B %d, %Y")} with {peak_cases:,} cases')
    print(f'Total COVID cases in CA in 2020: {total_cases:,}')
    print(f'Total COVID deaths in CA in 2020: {total_deaths:,}')
              
@timer
def plot_charts(df, monthly, death_rate):
    plt.style.use('seaborn-v0_8')

    # Chart 1
    df[['cases', '7_day_average']].plot()
    plt.title('Daily Vs 7 Day Average COVID Cases in California 2020')
    plt.xlabel('Date')
    plt.ylabel('Cases')
    plt.xticks(rotation=37)
    plt.savefig('charts/daily_vs_avg_daily.png')
    plt.show()

    # Chart 2
    df[['cases', 'deaths']].plot()
    plt.title('Daily COVID cases in CA 2020')
    plt.xlabel('Date')
    plt.ylabel('Cases and Deaths')
    plt.xticks(rotation=37)
    plt.savefig('charts/cases_n_deaths.png')
    plt.show()

    # Chart 3
    monthly.plot(kind='bar')
    plt.title('Monthly COVID Cases in California 2020')
    plt.xlabel('Month')
    plt.ylabel('Total Cases')
    plt.xticks(ticks=range(len(monthly)), labels=monthly.index, rotation=37)
    plt.savefig('charts/monthly_cases.png')
    plt.show()

    # Chart 4
    death_rate.plot(kind='bar')
    plt.title('Monthly COVID Death Rates in CA 2020')
    plt.xlabel('Month')
    plt.ylabel('Death Percentages')
    plt.xticks(rotation=37)
    plt.tight_layout()
    plt.savefig('charts/death_rates.png')
    plt.show()


if __name__ == "__main__":
    df = load_data()
    monthly, monthly_deaths, death_rate = calculate_metrics(df)
    get_insights(df, monthly, monthly_deaths, death_rate)
    plot_charts(df, monthly, death_rate)