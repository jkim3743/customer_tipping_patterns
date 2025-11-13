import kagglehub
import shutil, os

# 1) Download to KaggleHub cache
path = kagglehub.dataset_download("varishabatool/tip-prediction-dataset")

# 2) Copy to your workspace
dst = r"C:\Users\jkimd\gt\Workspace\Customer_Tipping_Patterns\data"
os.makedirs(dst, exist_ok=True)
shutil.copytree(path, dst, dirs_exist_ok=True)
print("Copied to:", dst)


import pandas as pd
import os

base = r"C:\Users\jkimd\gt\Workspace\Customer_Tipping_Patterns\data"
for file in os.listdir(base):
    if file.endswith(".csv"):
        df = pd.read_csv(os.path.join(base, file), nrows=1000)
        print(f"{file}: {df.shape}  |  columns: {list(df.columns)[:8]}")
