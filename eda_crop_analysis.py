# src/eda_crop_analysis.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# -------------------------
# Paths
# -------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "cleaned", "cropwise_agriculture_data.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "eda_plots")

# Create folder if not exists
os.makedirs(OUTPUT_DIR, exist_ok=True)

# -------------------------
# Load Dataset
# -------------------------
df = pd.read_csv(DATA_PATH)
df.columns = [col.strip().lower() for col in df.columns]

# Map essential columns
col_map = {
    'year': [col for col in df.columns if 'year' in col][0],
    'state': [col for col in df.columns if 'state' in col][0],
    'district': [col for col in df.columns if 'dist' in col or 'district' in col][0],
    'crop': [col for col in df.columns if 'crop' in col][0],
    'area': [col for col in df.columns if 'area' in col][0],
    'production': [col for col in df.columns if 'production' in col][0],
    'yield': [col for col in df.columns if 'yield' in col][0]
}

# -------------------------
# Helper Functions
# -------------------------
def save_plot(fig, name):
    path = os.path.join(OUTPUT_DIR, name)
    fig.savefig(path, bbox_inches='tight')
    plt.close(fig)

# -------------------------
# 1️ Top 7 Rice Production States (Bar Plot)
# -------------------------
rice_df = df[df[col_map['crop']].str.lower() == 'rice']
top7_rice_states = rice_df.groupby(col_map['state'])[col_map['production']].sum().sort_values(ascending=False).head(7)

fig, ax = plt.subplots(figsize=(10,6))
sns.barplot(x=top7_rice_states.values, y=top7_rice_states.index, palette='Greens_r', ax=ax)
ax.set_title("Top 7 Rice Producing States")
ax.set_xlabel("Production (Tonnes)")
ax.set_ylabel("State")
save_plot(fig, "top7_rice_states.png")

# -------------------------
# 2 Top 5 Wheat Producing States (Bar + Pie)
# -------------------------
wheat_df = df[df[col_map['crop']].str.lower() == 'wheat']
top5_wheat_states = wheat_df.groupby(col_map['state'])[col_map['production']].sum().sort_values(ascending=False).head(5)

# Bar plot
fig, ax = plt.subplots(figsize=(8,5))
sns.barplot(x=top5_wheat_states.index, y=top5_wheat_states.values, palette='Oranges', ax=ax)
ax.set_title("Top 5 Wheat Producing States")
ax.set_ylabel("Production (Tonnes)")
ax.set_xlabel("State")
save_plot(fig, "top5_wheat_states_bar.png")

# Pie chart (percentage)
fig, ax = plt.subplots(figsize=(7,7))
ax.pie(top5_wheat_states.values, labels=top5_wheat_states.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette('pastel'))
ax.set_title("Top 5 Wheat Producing States (Percentage)")
save_plot(fig, "top5_wheat_states_pie.png")

# -------------------------
# 3️ Oilseed Production by Top 5 States
# -------------------------
oilseed_df = df[df[col_map['crop']].str.lower().str.contains('oilseed')]
top5_oilseed_states = oilseed_df.groupby(col_map['state'])[col_map['production']].sum().sort_values(ascending=False).head(5)

fig, ax = plt.subplots(figsize=(8,5))
sns.barplot(x=top5_oilseed_states.index, y=top5_oilseed_states.values, palette='YlOrBr', ax=ax)
ax.set_title("Top 5 Oilseed Producing States")
ax.set_ylabel("Production (Tonnes)")
ax.set_xlabel("State")
save_plot(fig, "top5_oilseed_states.png")

# -------------------------
# 4️ Top 7 Sunflower Production States
# -------------------------
sunflower_df = df[df[col_map['crop']].str.lower() == 'sunflower']
top7_sunflower = sunflower_df.groupby(col_map['state'])[col_map['production']].sum().sort_values(ascending=False).head(7)

fig, ax = plt.subplots(figsize=(10,6))
sns.barplot(x=top7_sunflower.values, y=top7_sunflower.index, palette='YlOrRd', ax=ax)
ax.set_title("Top 7 Sunflower Producing States")
ax.set_xlabel("Production (Tonnes)")
ax.set_ylabel("State")
save_plot(fig, "top7_sunflower_states.png")

# -------------------------
# 5️ India's Sugarcane Production Last 50 Years (Line Plot)
# -------------------------
sugar_df = df[df[col_map['crop']].str.lower() == 'sugarcane']
sugar_last50 = sugar_df[sugar_df[col_map['year']] >= sugar_df[col_map['year']].max() - 50]
sugar_yearly = sugar_last50.groupby(col_map['year'])[col_map['production']].sum()

fig, ax = plt.subplots(figsize=(12,6))
sns.lineplot(x=sugar_yearly.index, y=sugar_yearly.values, marker='o', ax=ax)
ax.set_title("India's Sugarcane Production (Last 50 Years)")
ax.set_xlabel("Year")
ax.set_ylabel("Production (Tonnes)")
save_plot(fig, "sugarcane_last50y.png")

# -------------------------
# 6️ Rice vs Wheat Production (Last 50 Years)
# -------------------------
rice_last50 = rice_df[rice_df[col_map['year']] >= rice_df[col_map['year']].max() - 50]
wheat_last50 = wheat_df[wheat_df[col_map['year']] >= wheat_df[col_map['year']].max() - 50]

rice_yearly = rice_last50.groupby(col_map['year'])[col_map['production']].sum()
wheat_yearly = wheat_last50.groupby(col_map['year'])[col_map['production']].sum()

fig, ax = plt.subplots(figsize=(12,6))
sns.lineplot(x=rice_yearly.index, y=rice_yearly.values, marker='o', label='Rice')
sns.lineplot(x=wheat_yearly.index, y=wheat_yearly.values, marker='o', label='Wheat')
ax.set_title("Rice vs Wheat Production (Last 50 Years)")
ax.set_xlabel("Year")
ax.set_ylabel("Production (Tonnes)")
ax.legend()
save_plot(fig, "rice_vs_wheat_last50y.png")

# -------------------------
# 7️ Rice Production by West Bengal Districts
# -------------------------
wb_rice = rice_df[rice_df[col_map['state']].str.lower() == 'west bengal']
wb_rice_dist = wb_rice.groupby(col_map['district'])[col_map['production']].sum().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(10,6))
sns.barplot(x=wb_rice_dist.values, y=wb_rice_dist.index, palette='BuGn', ax=ax)
ax.set_title("Rice Production by West Bengal Districts")
ax.set_xlabel("Production (Tonnes)")
ax.set_ylabel("District")
save_plot(fig, "rice_wb_districts.png")

# -------------------------
# 8️ Top 10 Wheat Production Years from UP
# -------------------------
up_wheat = wheat_df[wheat_df[col_map['state']].str.lower() == 'uttar pradesh']
up_wheat_year = up_wheat.groupby(col_map['year'])[col_map['production']].sum().sort_values(ascending=False).head(10)

fig, ax = plt.subplots(figsize=(10,6))
sns.barplot(x=up_wheat_year.index.astype(str), y=up_wheat_year.values, palette='Oranges', ax=ax)
ax.set_title("Top 10 Wheat Production Years from UP")
ax.set_xlabel("Year")
ax.set_ylabel("Production (Tonnes)")
save_plot(fig, "top10_wheat_up_years.png")

# -------------------------
# 9️ Millet Production (Last 50 Years)
# -------------------------
millet_df = df[df[col_map['crop']].str.lower().str.contains('millet')]
millet_last50 = millet_df[millet_df[col_map['year']] >= millet_df[col_map['year']].max() - 50]
millet_yearly = millet_last50.groupby(col_map['year'])[col_map['production']].sum()

fig, ax = plt.subplots(figsize=(12,6))
sns.lineplot(x=millet_yearly.index, y=millet_yearly.values, marker='o', ax=ax)
ax.set_title("Millet Production (Last 50 Years)")
ax.set_xlabel("Year")
ax.set_ylabel("Production (Tonnes)")
save_plot(fig, "millet_last50y.png")

# -------------------------
# 10️ Sorghum Production (Kharif & Rabi) by Region
# -------------------------
sorghum_df = df[df[col_map['crop']].str.lower() == 'sorghum']
sorghum_region = sorghum_df.groupby([col_map['state'], col_map['year']])[col_map['production']].sum().reset_index()

fig, ax = plt.subplots(figsize=(12,6))
sns.barplot(x='state', y=col_map['production'], hue=col_map['year'], data=sorghum_region, palette='coolwarm', ax=ax)
ax.set_title("Sorghum Production by Region (State-Year)")
ax.set_xlabel("State")
ax.set_ylabel("Production (Tonnes)")
plt.xticks(rotation=45)
save_plot(fig, "sorghum_by_region.png")

# -------------------------
# 11️ Top 7 States for Groundnut Production
# -------------------------
groundnut_df = df[df[col_map['crop']].str.lower() == 'groundnut']
top7_groundnut = groundnut_df.groupby(col_map['state'])[col_map['production']].sum().sort_values(ascending=False).head(7)

fig, ax = plt.subplots(figsize=(10,6))
sns.barplot(x=top7_groundnut.values, y=top7_groundnut.index, palette='YlGn', ax=ax)
ax.set_title("Top 7 Groundnut Producing States")
ax.set_xlabel("Production (Tonnes)")
ax.set_ylabel("State")
save_plot(fig, "top7_groundnut_states.png")

# -------------------------
# 12️ Soybean Production by Top 5 States and Yield Efficiency
# -------------------------
soy_df = df[df[col_map['crop']].str.lower() == 'soybean']
top5_soy = soy_df.groupby(col_map['state']).agg({col_map['production']: 'sum', col_map['yield']: 'mean'}).sort_values(by=col_map['production'], ascending=False).head(5)

fig, ax = plt.subplots(figsize=(10,6))
sns.barplot(x=top5_soy.index, y=top5_soy[col_map['production']], palette='Oranges', ax=ax)
ax.set_title("Top 5 Soybean Producing States")
ax.set_xlabel("State")
ax.set_ylabel("Production (Tonnes)")
save_plot(fig, "top5_soybean_prod.png")

# Yield efficiency (secondary plot)
fig, ax = plt.subplots(figsize=(10,6))
sns.barplot(x=top5_soy.index, y=top5_soy[col_map['yield']], palette='Blues', ax=ax)
ax.set_title("Soybean Yield Efficiency (Top 5 States)")
ax.set_xlabel("State")
ax.set_ylabel("Yield (kg/ha)")
save_plot(fig, "top5_soybean_yield.png")

# -------------------------
# 13️ Oilseed Production in Major States
# -------------------------
oilseed_states = oilseed_df.groupby(col_map['state'])[col_map['production']].sum().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(12,6))
sns.barplot(x=oilseed_states.values, y=oilseed_states.index, palette='YlOrBr', ax=ax)
ax.set_title("Oilseed Production in Major States")
ax.set_xlabel("Production (Tonnes)")
ax.set_ylabel("State")
save_plot(fig, "oilseed_major_states.png")

# -------------------------
# 14️ Impact of Area Cultivated on Production (Rice, Wheat, Maize)
# -------------------------
selected_crops = ['rice', 'wheat', 'maize']
for crop in selected_crops:
    crop_df = df[df[col_map['crop']].str.lower() == crop]
    fig, ax = plt.subplots(figsize=(8,5))
    sns.scatterplot(x=col_map['area'], y=col_map['production'], data=crop_df, alpha=0.5)
    ax.set_title(f"{crop.capitalize()} - Area vs Production")
    ax.set_xlabel("Area (Ha)")
    ax.set_ylabel("Production (Tonnes)")
    save_plot(fig, f"{crop}_area_vs_prod.png")

# -------------------------
# 15️ Rice vs Wheat Yield Across States
# -------------------------
yield_df = df[df[col_map['crop']].str.lower().isin(['rice','wheat'])]
yield_state = yield_df.groupby([col_map['state'], col_map['crop']])[col_map['yield']].mean().unstack()

fig, ax = plt.subplots(figsize=(12,6))
yield_state.plot(kind='bar', ax=ax)
ax.set_title("Rice vs Wheat Yield Across States")
ax.set_ylabel("Average Yield (kg/ha)")
ax.set_xlabel("State")
plt.xticks(rotation=45)
save_plot(fig, "rice_vs_wheat_yield_states.png")

print(" All EDA plots generated and saved in:", OUTPUT_DIR)
