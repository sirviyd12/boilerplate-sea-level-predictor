import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Data read karo
    df = pd.read_csv('epa-sea-level.csv')

    # Scatter plot
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Pehli best fit line (1880 se 2050 tak)
    res = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_all = pd.Series(range(1880, 2051))
    ax.plot(years_all, res.intercept + res.slope * years_all, 'r')

    # Doosri best fit line (2000 ke baad ka data, 2050 tak)
    df_recent = df[df['Year'] >= 2000]
    res_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    years_recent = pd.Series(range(2000, 2051))
    ax.plot(years_recent, res_recent.intercept + res_recent.slope * years_recent, 'green')

    # Labels aur title (exact rakhna)
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')

    # Save aur return
    fig.savefig('sea_level_plot.png')
    return ax
