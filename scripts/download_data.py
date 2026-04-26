import kagglehub

# Download latest version of the Wafer Defect dataset
print("--- Downloading Wafer Defect Dataset from Kaggle ---")
path = kagglehub.dataset_download("ellimaaac/wafer-defects-images-annotations-model")

print("\nSuccess! Path to dataset files:", path)

# Store the path in a local file for future reference
with open('Analytics_Portfolio/Manufacturing_Quality_Analytics/data/dataset_path.txt', 'w') as f:
    f.write(path)
