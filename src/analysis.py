import geopandas as gpd

def calculate_building_density(buildings_gdf, total_area_sqm):
    """
    حساب كثافة المباني (مباني لكل هكتار)
    """
    # 1 هكتار = 10,000 متر مربع
    if total_area_sqm > 0:
        density = (len(buildings_gdf) / total_area_sqm) * 10000
        return density
    return 0

def calculate_green_space_coverage(green_gdf, total_area_sqm):
    """
    حساب نسبة المساحات الخضراء من إجمالي المساحة
    """
    if total_area_sqm > 0:
        green_area = green_gdf.geometry.area.sum()
        return (green_area / total_area_sqm) * 100
    return 0