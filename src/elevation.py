import rasterio

def sample_elevation(dem_path, gdf):
    # دالة لأخذ عينات من ملف الارتفاعات (DEM)
    with rasterio.open(dem_path) as src:
        coords = [(x, y) for x, y in zip(gdf.geometry.x, gdf.geometry.y)]
        gdf['elevation'] = [val[0] for val in src.sample(coords)]
    return gdf