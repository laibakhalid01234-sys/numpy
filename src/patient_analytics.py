import numpy as np

from visualization.plot_patient_stats import show_heatmap
# 1. Set seed for reproducibility
np.random.seed(42)  

n = 500

# Creating Patient Database
patient_id = np.arange(1001, 1001 + n)
age = np.random.randint(18, 81, size=n)
bp = np.random.randint(90, 181, size=n)
cholesterol = np.random.randint(150, 301, size=n)
blood_sugar = np.random.randint(70, 201, size=n)

patient_database = np.column_stack(
    (patient_id, age, bp, cholesterol, blood_sugar)
).astype(float)


# Adding 5% Missing Values (Optimized)
rows, cols = patient_database.shape
features = patient_database[:, 1:]  # Views the feature columns

total_values = features.size
missing_values = int(0.05 * total_values)

random_indices = np.random.choice(total_values, missing_values, replace=False)

# Direct 2D mapping {it will give us the row and col  based on index so we can directly assign it Nan instead of flattening
row_idx = random_indices // 4   # 4 is the number of feature columns
col_idx = random_indices % 4
features[row_idx, col_idx] = np.nan

# Since 'features' is a view of patient_database, 
# patient_database is already updated! No need to re-assign.


# Mean Imputation
col_mean = np.nanmean(patient_database, axis=0)
indices = np.where(np.isnan(patient_database))
patient_database[indices] = np.take(col_mean, indices[1])


# High Risk Patients
condition = (
    (patient_database[:, 1] > 50) &
    (patient_database[:, 2] > 140) &
    (patient_database[:, 3] > 240)
)
high_risk = patient_database[condition]
high_risk_ids = high_risk[:, 0]

print("High Risk Patient IDs:\n")
print(high_risk_ids)


# Min-Max Normalization
cols_to_scale = [1, 2, 3] # Age, BP, Cholesterol
selected = patient_database[:, cols_to_scale]

col_min = np.min(selected, axis=0)
col_max = np.max(selected, axis=0)

patient_database[:, cols_to_scale] = (selected - col_min) / (col_max - col_min)

print("\nNormalized Database (First 5 Rows):\n")
print(patient_database[:5])

show_heatmap(patient_database)