def project_data(gdf):
    # تحويل البيانات إلى نظام UTM (نظام متري - كود 32636 لمصر)
    # ده خطوة ضرورية عشان نقدر نحسب المساحات والأطوال بالمتر
    gdf_projected = gdf.to_crs(epsg=32636)
    return gdf_projected