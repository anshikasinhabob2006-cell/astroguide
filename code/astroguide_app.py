
import h5py
import numpy as np

file_path = "data/VNP46A4.A2023001.h25v07.002.2025162080718.h5"

with h5py.File(file_path, "r") as f:
    data = f[
        "HDFEOS/GRIDS/VIIRS_Grid_DNB_2d/Data Fields/OffNadir_Composite_Snow_Free"
    ][:]

    lat = f["HDFEOS/GRIDS/VIIRS_Grid_DNB_2d/Data Fields/lat"][:]
    lon = f["HDFEOS/GRIDS/VIIRS_Grid_DNB_2d/Data Fields/lon"][:]


def analyze_location(latitude, longitude):
    row = np.abs(lat - latitude).argmin()
    col = np.abs(lon - longitude).argmin()

    area = data[
        max(0, row - 5):min(data.shape[0], row + 6),
        max(0, col - 5):min(data.shape[1], col + 6)
    ]

    valid_values = area[area >= 0]

    if valid_values.size == 0:
        print("No valid satellite measurements found.")
        return

    average = np.mean(valid_values)

    if average < 1:
        category = "Lower Light"
    elif average < 5:
        category = "Moderate Light"
    else:
        category = "Higher Light"

    print("\n--- AstroGuide Results ---")
    print(f"Requested latitude: {latitude}")
    print(f"Requested longitude: {longitude}")
    print(f"Average radiance: {average:.3f} nW/cm²/sr")
    print(f"Light category: {category}")
    print("\nNote: This is a prototype estimate,")
    print("not a guarantee of actual sky darkness.")


print("=== Welcome to AstroGuide ===")
print("Supported latitude: 10.0042 to 20.0")
print("Supported longitude: 70.0 to 79.9958")

try:
    latitude = float(input("\nEnter latitude: "))
    longitude = float(input("Enter longitude: "))

    if not (10.0042 <= latitude <= 20.0):
        print("Latitude is outside our dataset coverage.")
    elif not (70.0 <= longitude <= 79.9958):
        print("Longitude is outside our dataset coverage.")
    else:
        analyze_location(latitude, longitude)

except ValueError:
    print("Please enter valid numbers.")
