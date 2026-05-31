import geopandas as gpd
import json
import os

def save_to_geojson(gdf, filename):
    # إنشاء مجلد output إذا لم يكن موجوداً
    if not os.path.exists('output'):
        os.makedirs('output')
    gdf.to_file(f"output/{filename}.geojson", driver='GeoJSON')

def save_summary_stats(stats_dict):
    # حفظ النتائج الإحصائية في ملف JSON
    with open('output/summary_stats.json', 'w') as f:
        json.dump(stats_dict, f, indent=4)