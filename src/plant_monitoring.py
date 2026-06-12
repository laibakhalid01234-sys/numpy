import numpy as np
from visualization.plot_plant_health import show_ndvi

# Height aur Width ko 100x100 kar dete hain jaisa rules mein tha
height = 100
width = 100

# Red absorption grid 100x100 (e.g., 0.15)
red_absorption = np.random.normal(loc=0.15, scale=0.03, size=(width, height))

# Near-Infrared reflection  (e.g., 0.6)mean 
nir_reflection = np.random.normal(loc=0.60, scale=0.08, size=(width, height))

# Thermal radiation Celsius mein 
thermal_radiation = np.random.normal(loc=30.0, scale=5.0, size=(width, height))

# 3D Grid stacking (Aapka original stack logic)
satellite_grid = np.stack([red_absorption, nir_reflection, thermal_radiation], axis=2)


# Finding NDVI grid by using formula whoese values lies in between -1 and +1 
denom = nir_reflection + red_absorption
# Zero division check jo aapne lagaya tha
ndvi = np.where(denom == 0, 0, (nir_reflection - red_absorption) / denom)

# Classification grid having values 0,1,2 based on boolean conditions 
classified = np.select(
    [
        ndvi < 0.2,
        (ndvi >= 0.2) & (ndvi <= 0.5),
        ndvi > 0.5
    ],
    [0, 1, 2]
)

# Extracting thermal channel
thermal = satellite_grid[:, :, 2]

# Stress areas threshold when ndvi < 0.5 and thermal > 35.0 
stress_areas = (ndvi < 0.5) & (thermal > 35.0)
# getting coordinates 
coords = np.argwhere(stress_areas)

# Print results
print(f"Total water-stressed areas found: {len(coords)}")
print("--- Top 10 Locations Needing Water ---")
for x, y in coords[:10]:
    print(f"Location [Row: {x+1}, Col: {y+1}] needs urgent water supply.")

show_ndvi(ndvi)




