import arcpy
import requests
import pandas as pd

# Get authentication token from the current ArcGIS Pro session
token = arcpy.GetSigninToken()["token"]

# Feature layer URL (replace with your own service URL)
layer_url = "https://services2.arcgis.com/YOUR_ORG_ID/arcgis/rest/services/YOUR_LAYER_NAME/FeatureServer/0/query"

# Query parameters: fetch all features with geometry in the target coordinate system
params = {
    "where": "1=1",          # Select all features
    "outFields": "*",         # Return all attribute fields
    "returnGeometry": True,   # Include geometry (coordinates)
    "outSR": 3006,            # Output coordinate system: SWEREF99TM (adjust as needed)
    "f": "json",
    "token": token
}

# Send request to the Feature Service REST API
r = requests.get(layer_url, params=params)
data = r.json()

# Extract attributes and XY coordinates from each feature
rows = []
for feature in data["features"]:
    attrs = feature["attributes"]
    geom = feature["geometry"]
    attrs["X"] = geom["x"]   # Easting
    attrs["Y"] = geom["y"]   # Northing
    rows.append(attrs)

# Create a DataFrame and export to Excel
df = pd.DataFrame(rows)
df.to_excel(r"C:\Temp\output_points.xlsx", index=False)  # Update output path as needed

print(f"Done! {len(df)} features exported.")
