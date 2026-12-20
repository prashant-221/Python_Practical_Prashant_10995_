# Name: Prashant | Roll No: 10995 | Unit: 4 | Question: 4.3
# NumPy Numerical Sales Matrix Analyzer
import numpy as np

rng = np.random.default_rng(42)
flat = rng.integers(100, 1000, size=120).astype(float)     # 1D array of 120 values
flat[[5, 37, 64, 99]] = -1                                 # inject invalid values
data = flat.reshape(30, 4)                                 # 30 days x 4 stores
weekly = data[:30].reshape(3, 10, 4)                       # (3, 10, 4) view

print("Shape:", data.shape, "| Weekly view shape:", weekly.shape)

# Replace invalid values (-1) with the column median of valid values (masked)
masked = np.ma.masked_less(data, 0)
medians = np.ma.median(masked, axis=0).data
clean = np.where(data < 0, medians, data)
print("Invalid values replaced:", int((data < 0).sum()), "| Column medians:", medians)

print("\n--- Statistics ---")
print("Column-wise (per store) sum :", clean.sum(axis=0))
print("Column-wise mean            :", clean.mean(axis=0).round(2))
print("Column-wise std             :", clean.std(axis=0).round(2))
print("Best day per store (argmax) :", clean.argmax(axis=0))
print("Row-wise (per day) sum, first 5 days:", clean.sum(axis=1)[:5])
print("Row-wise mean, first 5 days :", clean.mean(axis=1)[:5].round(2))
print("Store with highest total    : Store", clean.sum(axis=0).argmax() + 1)

print("\n--- Slicing ---")
print("Week 2, Store 3 values:", weekly[1, :, 2])
print("First 7 days, stores 1-2:\n", clean[:7, :2])
print("Weekly totals per store:\n", weekly.sum(axis=1))

print("\n--- Outliers (> 90th percentile) ---")
p90 = np.percentile(clean, 90)
outliers = clean[clean > p90]
print(f"90th percentile = {p90:.2f}; outliers ({outliers.size}):", np.sort(outliers))

print("\n--- Broadcasting ---")
share = clean / clean.sum(axis=1, keepdims=True) * 100
print("Percentage share per store (first 3 days):\n", share[:3].round(2))
with_tax = clean * 1.18
print("Values with 18% tax (first 3 days):\n", with_tax[:3].round(2))
normalized = (clean - clean.mean(axis=0)) / clean.std(axis=0)
print("Z-score normalized (first 3 days):\n", normalized[:3].round(2))
