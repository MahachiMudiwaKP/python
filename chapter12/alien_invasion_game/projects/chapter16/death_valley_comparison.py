import csv
import matplotlib.pyplot as plt
from datetime import datetime

def get_weather_data(filename, dates, highs, lows, location):
    """Get weather data from a CSV file."""
    with open(filename) as f:
        reader = csv.reader(f)
        header_row = next(reader)
        
        for row in reader:
            current_date = datetime.strptime(row[2], '%Y-%m-%d')
            try:
                high = int(row[4])
                low = int(row[5])
            except ValueError:
                print(f"Missing data for {current_date} in {location}")
            else:
                dates.append(current_date)
                highs.append(high)
                lows.append(low)

# Sitka data
sitka_dates, sitka_highs, sitka_lows = [], [], []
get_weather_data('data/sitka_weather_2021_simple.csv', 
                 sitka_dates, sitka_highs, sitka_lows, "Sitka")

# Death Valley data
dv_dates, dv_highs, dv_lows = [], [], []
get_weather_data('data/death_valley_2021_simple.csv', 
                 dv_dates, dv_highs, dv_lows, "Death Valley")

# Plot both locations
plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots(figsize=(12, 6))

# Sitka data
ax.plot(sitka_dates, sitka_highs, c='red', alpha=0.5, label='Sitka Highs')
ax.plot(sitka_dates, sitka_lows, c='blue', alpha=0.5, label='Sitka Lows')
ax.fill_between(sitka_dates, sitka_highs, sitka_lows, facecolor='blue', alpha=0.1)

# Death Valley data
ax.plot(dv_dates, dv_highs, c='orange', alpha=0.5, label='Death Valley Highs')
ax.plot(dv_dates, dv_lows, c='purple', alpha=0.5, label='Death Valley Lows')
ax.fill_between(dv_dates, dv_highs, dv_lows, facecolor='red', alpha=0.1)

# Format plot
ax.set_title("Daily High and Low Temperatures - 2021\nSitka, AK vs Death Valley, CA", 
             fontsize=20)
ax.set_xlabel('', fontsize=16)
fig.autofmt_xdate()
ax.set_ylabel("Temperature (F)", fontsize=16)
ax.tick_params(axis='both', which='major', labelsize=16)
ax.legend()

plt.show()