import matplotlib.pyplot as plt
import os

def create_output_dir():
    if not os.path.exists('output'):
        os.makedirs('output')

def plot_density_map(buildings_gdf):
    create_output_dir()
    fig, ax = plt.subplots(figsize=(10, 10))
    buildings_gdf.plot(ax=ax, color='blue', alpha=0.6)
    plt.title("Building Density Map")
    plt.savefig("output/density_map.png")
    plt.close()
    print("تم حفظ خريطة الكثافة: density_map.png")

def plot_slope_map(data_gdf):
    # مثال بسيط لرسم خريطة الانحدار
    create_output_dir()
    fig, ax = plt.subplots(figsize=(10, 10))
    # هنا هنستخدم بيانات الانحدار المحسوبة لاحقاً
    plt.title("Slope Classification Map")
    plt.savefig("output/slope_map.png")
    plt.close()
    print("تم حفظ خريطة الانحدار: slope_map.png")