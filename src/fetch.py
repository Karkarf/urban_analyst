import osmnx as ox

def get_city_data(lat, lon, dist=1000):
    print(f"جاري البحث عن بيانات حول الإحداثيات: {lat}, {lon}...")
    tags = {'building': True, 'highway': True}
    # نستخدم features_from_point لجلب البيانات حول النقطة
    gdf = ox.features_from_point((lat, lon), tags=tags, dist=dist)
    return gdf