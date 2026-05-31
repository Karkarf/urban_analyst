import osmnx as ox

def get_city_data(place_name):
    print(f"جاري البحث عن بيانات: {place_name}...")
    tags = {'building': True, 'highway': True}
    gdf = ox.features_from_place(place_name, tags=tags)
    return gdf