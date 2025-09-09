import matplotlib
matplotlib.use('Agg')  

import pandas as pd
import matplotlib.pyplot as plt
import os

# Data
export_data = [
    [2022,"Fruits","Mangoes",131475000000.0],
    [2023,"Fruits","Mangoes",157770000000.0],
    [2024,"Fruits","Mangoes",192830000000.0],
    [2022,"Fruits","Grapes",105180000000.0],
    [2023,"Fruits","Grapes",122710000000.0],
    [2024,"Fruits","Grapes",140240000000.0],
    [2022,"Fruits","Pomegranates",70120000000.0],
    [2023,"Fruits","Pomegranates",87650000000.0],
    [2024,"Fruits","Pomegranates",105180000000.0],
    [2022,"Vegetables","Onions",61355000000.0],
    [2023,"Vegetables","Onions",78885000000.0],
    [2024,"Vegetables","Onions",96415000000.0],
    [2022,"Vegetables","Okra",43825000000.0],
    [2023,"Vegetables","Okra",52590000000.0],
    [2024,"Vegetables","Okra",70120000000.0],
    [2022,"Vegetables","Chillies",35060000000.0],
    [2023,"Vegetables","Chillies",43825000000.0],
    [2024,"Vegetables","Chillies",61355000000.0],
    [2022,"Dairy","Ghee",13147500000.0],
    [2023,"Dairy","Ghee",15777000000.0],
    [2024,"Dairy","Ghee",19283000000.0],
    [2022,"Dairy","Paneer/Cottage Cheese",10518000000.0],
    [2023,"Dairy","Paneer/Cottage Cheese",12271000000.0],
    [2024,"Dairy","Paneer/Cottage Cheese",14024000000.0],
    [2022,"Dairy","Milk Powder",7012000000.0],
    [2023,"Dairy","Milk Powder",7888500000.0],
    [2024,"Dairy","Milk Powder",9641500000.0],
]

import_data = [
    [2022,"Fruits","Apples",701200000000.0],
    [2023,"Fruits","Apples",745025000000.0],
    [2024,"Fruits","Apples",788850000000.0],
    [2022,"Fruits","Almonds",6573750000000.0],
    [2023,"Fruits","Almonds",6836700000000.0],
    [2024,"Fruits","Almonds",7187300000000.0],
    [2022,"Fruits","Pears",157770000000.0],
    [2023,"Fruits","Pears",175300000000.0],
    [2024,"Fruits","Pears",219125000000.0],
    [2022,"Vegetables","Potatoes (Frozen & Processed)",87650000000.0],
    [2023,"Vegetables","Potatoes (Frozen & Processed)",96415000000.0],
    [2024,"Vegetables","Potatoes (Frozen & Processed)",113945000000.0],
    [2022,"Vegetables","Legumes (Dried)",70120000000.0],
    [2023,"Vegetables","Legumes (Dried)",78885000000.0],
    [2024,"Vegetables","Legumes (Dried)",87650000000.0],
    [2022,"Vegetables","Mixed Vegetables (Frozen)",52590000000.0],
    [2023,"Vegetables","Mixed Vegetables (Frozen)",61355000000.0],
    [2024,"Vegetables","Mixed Vegetables (Frozen)",70120000000.0],
    [2022,"Dairy","Whey Products",43825000000.0],
    [2023,"Dairy","Whey Products",52590000000.0],
    [2024,"Dairy","Whey Products",61355000000.0],
    [2022,"Dairy","Casein and Caseinates",26295000000.0],
    [2023,"Dairy","Casein and Caseinates",30677500000.0],
    [2024,"Dairy","Casein and Caseinates",35060000000.0],
    [2022,"Dairy","Infant Formula",17530000000.0],
    [2023,"Dairy","Infant Formula",21912500000.0],
    [2024,"Dairy","Infant Formula",26295000000.0],
]

df_exports = pd.DataFrame(export_data, columns=["Year","Category","Product","Value_Paisa"])
df_imports = pd.DataFrame(import_data, columns=["Year","Category","Product","Value_Paisa"])

def plot_pie(df, category, title, filename):
    latest_year = df["Year"].max()
    subset = df[(df["Category"] == category) & (df["Year"] == latest_year)]
    
    plt.figure(figsize=(6,6))
    plt.pie(subset["Value_Paisa"], labels=subset["Product"], autopct='%1.1f%%', startangle=140)
    plt.title(f"{title} ({latest_year})")
    
    filepath = os.path.join("static", "plots", filename)
    plt.savefig(filepath)
    plt.close()
    return filepath
