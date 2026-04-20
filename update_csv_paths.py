import os
import pandas as pd

# Load CSV
csv_path = r"C:\Users\HP\Documents\recipe_search_project_small\recipe_data_with_images.csv"
df = pd.read_csv(csv_path)

# Update Image_Path safely
def update_path(x):
    if pd.isna(x):
        return ""  # or keep as None
    else:
        return 'static/images/' + os.path.basename(x)

df['Image_Path'] = df['Image_Path'].apply(update_path)

# Save updated CSV
df.to_csv(csv_path, index=False)
print("CSV image paths updated to static/images/ (NaN handled)")
