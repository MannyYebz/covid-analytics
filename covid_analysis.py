#Import In-built python libraries
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

os.makedirs('charts', exist_ok=True)


def load_data():
    df = pd.read_csv('ca-covid.csv')
    df['date'] = pd.to_datetime(df['date'], format='%d.%m.%y')
    df = df.sort_values('date')
    df = df.set_index('date')
    return df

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
    
          
    

def plot_charts(df, monthly, death_rate):
    # all the charts in one place
    #A graph of the daily cases together with the average daily cases
    df[['cases', '7_day_average']].plot(label='Daily Cases vs 7_Day_Average')
    plt.title('Daily Vs 7 Day Average COVID Cases in California 2020')
    plt.xlabel('Date')
    plt.ylabel('Cases')
    plt.xticks(rotation=37)
    plt.savefig('charts/daily_vs_avg_daily.png')
    plt.show()

    #A graph of the cases and deaths
    plt.close()
    df[['cases','deaths']].plot()
    plt.title('Daily COVID cases in CA 2020')
    plt.xlabel('Date')
    plt.ylabel('Cases and Deaths')
    plt.xticks(rotation=37)
    plt.savefig('charts/cases_n_deaths.png')
    plt.show()
    
    #Plotting the month end cases for each month
    plt.figure()
    monthly.plot(kind = 'bar')
    plt.title('Monthly COVID Cases in California 2020')
    plt.xlabel('Monthly')
    plt.ylabel('total Cases')
    plt.xticks(ticks=range(len(monthly)), labels=monthly.index, rotation=37)
    plt.savefig('charts/monthly_cases.png')
    plt.show()

    #plotting the death rates against the months
    plt.figure()
    death_rate.plot(kind = 'bar')
    plt.title("Monthly COVID death rates in CA 2020")
    plt.xlabel("Monthly")
    plt.ylabel("Death Percentages")
    plt.xticks(rotation=37)
    plt.tight_layout()
    plt.savefig('charts/death_rates.png')
    plt.show()


if __name__ == "__main__":
    df = load_data()
    monthly, monthly_deaths, death_rate = calculate_metrics(df)
    get_insights(df, monthly, monthly_deaths, death_rate)
    plot_charts(df, monthly, death_rate)