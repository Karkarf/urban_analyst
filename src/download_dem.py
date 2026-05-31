import os

def download_instructions():
    print("لتحميل بيانات الارتفاع (DEM) للمسابقة:")
    print("1. اذهب لموقع: https://earthexplorer.usgs.gov/")
    print("2. ابحث عن منطقة الدراسة (الزمالك).")
    print("3. حمل ملف GeoTIFF للارتفاعات (SRTM).")
    print("4. ضعه في مجلد المشروع باسم 'elevation.tif'.")

if _name_ == "_main_":
       download_instructions()