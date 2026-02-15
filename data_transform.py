import pandas as pd

def create_cropwise(input_path, output_path):
    df = pd.read_csv(input_path)

    crop_map = {
        "RICE": ["RICE_AREA_(1000_HA)", "RICE_PRODUCTION_(1000_TONS)", "RICE_YIELD_(KG_PER_HA)"],
        "WHEAT": ["WHEAT_AREA_(1000_HA)", "WHEAT_PRODUCTION_(1000_TONS)", "WHEAT_YIELD_(KG_PER_HA)"],
        "MAIZE": ["MAIZE_AREA_(1000_HA)", "MAIZE_PRODUCTION_(1000_TONS)", "MAIZE_YIELD_(KG_PER_HA)"],
        "SORGHUM": ["SORGHUM_AREA_(1000_HA)", "SORGHUM_PRODUCTION_(1000_TONS)", "SORGHUM_YIELD_(KG_PER_HA)"],
        "SUGARCANE": ["SUGARCANE_AREA_(1000_HA)", "SUGARCANE_PRODUCTION_(1000_TONS)", "SUGARCANE_YIELD_(KG_PER_HA)"],
        "GROUNDNUT": ["GROUNDNUT_AREA_(1000_HA)", "GROUNDNUT_PRODUCTION_(1000_TONS)", "GROUNDNUT_YIELD_(KG_PER_HA)"],
        "SOYABEAN": ["SOYABEAN_AREA_(1000_HA)", "SOYABEAN_PRODUCTION_(1000_TONS)", "SOYABEAN_YIELD_(KG_PER_HA)"]
    }

    cropwise = []

    for crop, cols in crop_map.items():
        temp = df[['YEAR', 'STATE_NAME', 'DIST_NAME'] + cols].copy()
        temp.columns = ['YEAR', 'STATE', 'DISTRICT', 'AREA', 'PRODUCTION', 'YIELD']
        temp['CROP'] = crop
        cropwise.append(temp)

    result = pd.concat(cropwise)
    result = result[result['PRODUCTION'] > 0]
    result.to_csv(output_path, index=False)

    print("Crop-wise data created")

if __name__ == "__main__":
    create_cropwise(
        "data/cleaned/clean_agriculture_data.csv",
        "data/cleaned/cropwise_agriculture_data.csv"
    )
