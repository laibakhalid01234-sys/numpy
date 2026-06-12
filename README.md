# 📊 NumPy Mini-Projects Suite

This project is a simple collection of mini-systems built using **NumPy** to solve real-world problems without using heavy Python loops. It is designed to practice array manipulation, data cleaning, and data visualization using **Matplotlib**.

---

##  Concepts Used Across the Project

* **Grid Generation & Scaling:** Creating multi-dimensional matrices (like 2D patient records or 3D hostel/satellite cubes) using random distributions (`np.random.randint`, `np.random.normal`).
* **Smart 2D Index Mapping:** Instead of using slow loops, we use division and modulo (`//` and `%`) to convert a flat sequence of numbers directly into row and column positions. This helps us insert missing values (`NaN`) instantly.
* **Vectorized Data Masking:** Filtering rows based on multi-variable criteria (like `Age > 50 & BP > 140`) dynamically using boolean conditions.
* **Fast Array Transformations:** Calculating complex calculations (like the NDVI formula for crop health) instantly using `np.where` to safely handle zero-division mistakes, and using `np.select` and `np.argwhere` to extract target indexes.

---

## 📂 Project Structure

* **`src/`**: Contains the pure logic files (`patient_analytics.py`, `hostel_tracker.py`, `plant_monitoring.py`) where all the NumPy matrix math happens.
* **`visualization/`**: Contains the plotting files (`plot_patient_stats.py`, `plot_plant_health.py`) which hold the Matplotlib code to generate heatmaps.
* **`data/`**: Stores data states and backups like `.npz` files.

---

## 🚀 How to Run the Graph Error-Free

Because the graph code sits in the `visualization` folder and the calculation code sits in the `src` folder, you must tell your terminal to look at the main project root folder first.

Whenever you open a new terminal in the root directory (`numpy-mini-projects`), run these two commands sequentially to view the graphs:

```bash
# 1. Point Python to the root directory
$env:PYTHONPATH="."

# 2. Run the code directly
python src/plant_monitoring.py