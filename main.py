from src.fetch import get_city_data
from src.crs import project_data
from src.analysis import calculate_building_density, calculate_green_space_coverage
from src.export import save_to_geojson, save_summary_stats
from src.maps import plot_density_map, plot_slope_map

def run_analysis(lat, lon):
    print(f"--- جاري بدء التحليل للموقع: {lat}, {lon} ---")
    data = get_city_data(lat, lon, dist=1000)
    data_metric = project_data(data)
    buildings = data_metric[data_metric['building'].notnull()]
    green_spaces = data_metric[data_metric['leisure'] == 'park']
    total_area = 1000 * 1000 
    density = calculate_building_density(buildings, total_area)
    green_ratio = calculate_green_space_coverage(green_spaces, total_area)
    save_to_geojson(buildings, "buildings")
    save_summary_stats({
        "building_density_per_hectare": round(density, 2),
        "green_space_percentage": round(green_ratio, 2)
    })
    plot_density_map(buildings)
    plot_slope_map(data_metric)
    print("--- تم التحليل بنجاح! راجع مجلد output ---")

if __name__ == "__main__":
    run_analysis(30.0600, 31.2200)