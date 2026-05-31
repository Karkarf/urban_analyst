import argparse
from main import run_analysis

def main():
    parser = argparse.ArgumentParser(description="Urban Analyst Tool")
    parser.add_argument("--lat", type=float, default=30.0600, help="Latitude")
    parser.add_argument("--lon", type=float, default=31.2200, help="Longitude")
    args = parser.parse_args()
    
    print(f"--- جاري التحليل للموقع: {args.lat}, {args.lon} ---")
    run_analysis(args.lat, args.lon)

if _name_ == "_main_":
      main()