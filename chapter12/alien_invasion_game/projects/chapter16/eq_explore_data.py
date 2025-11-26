import json
import plotly.express as px
import pandas as pd

# Load data
filename = 'data/eq_data_30_day_m1.json'
with open(filename) as f:
    all_eq_data = json.load(f)

# Extract earthquake data
all_eq_dicts = all_eq_data['features']

mags, lons, lats, eq_titles = [], [], [], []
for eq_dict in all_eq_dicts:
    mag = eq_dict['properties']['mag']
    lon = eq_dict['geometry']['coordinates'][0]
    lat = eq_dict['geometry']['coordinates'][1]
    eq_title = eq_dict['properties']['title']
    mags.append(mag)
    lons.append(lon)
    lats.append(lat)
    eq_titles.append(eq_title)

# Print some statistics
print(f"Total earthquakes: {len(mags)}")
print(f"Highest magnitude: {max(mags)}")
print(f"Lowest magnitude: {min(mags)}")

# Create a DataFrame
data = pd.DataFrame({
    'longitude': lons,
    'latitude': lats,
    'magnitude': mags,
    'title': eq_titles
})

# Create an interactive map
fig = px.scatter_geo(data,
                     lon='longitude',
                     lat='latitude', 
                     size='magnitude',
                     title='Global Earthquakes (Last 30 Days)',
                     color='magnitude',
                     color_continuous_scale='Hot',
                     hover_name='title',
                     projection='natural earth',
                     size_max=20)
fig.show()