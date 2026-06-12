import matplotlib.pyplot as plt
import numpy as np

# assuming patient_database already exists

# take only columns 1 to 3 (normalized features)
def show_heatmap(patient_database):
    heatmap_data = patient_database[:, 1:4]

    plt.figure(figsize=(10, 6))

    plt.imshow(heatmap_data, aspect='auto', cmap='viridis')

    plt.colorbar(label='Scaled Values (0 to 1)')

    plt.title("Patient Records Heatmap (Normalized Features)")
    plt.xlabel("Features (Age, BP, Cholesterol)")
    plt.ylabel("Patients")

    plt.xticks([0, 1, 2], ["Age", "BP", "Cholesterol"])

    plt.show()