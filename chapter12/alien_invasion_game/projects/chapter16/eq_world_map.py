import json
import plotly.express as px
import pandas as pd

# Explore the structure of the data
filename = 'data/eq_data_1_day_m1.json'
with open(filename) as f:
    all_eq_data = json.load(f)

# Create a more readable version of the data file
readable_file = 'data/readable_eq_data.json'
with open(readable_file, 'w') as f:
    json.dump(all_eq_data, f, indent=4)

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

# Create a DataFrame for Plotly
data = pd.DataFrame({
    'longitude': lons,
    'latitude': lats,
    'magnitude': mags,
    'title': eq_titles
})

# Create the map
fig = px.scatter_geo(data, 
                     lon='longitude', 
                     lat='latitude',
                     size='magnitude',
                     title='Global Earthquakes (Last 24 Hours)',
                     color='magnitude',
                     color_continuous_scale='Viridis',
                     hover_name='title',
                     projection='natural earth')
fig.show()