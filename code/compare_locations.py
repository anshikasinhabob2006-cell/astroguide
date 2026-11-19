


import h5py
import numpy as np

file_path = "data/VNP46A4.A2023001.h25v07.002.2025162080718.h5"

with h5py.File(file_path, "r") as f:
    data = f[
        "HDFEOS/GRIDS/VIIRS_Grid_DNB_2d/Data Fields/OffNadir_Composite_Snow_Free"
    ][:]

    lat = f["HDFEOS/GRIDS/VIIRS_Grid_DNB_2d/Data Fields/lat"][:]
    lon = f["HDFEOS/GRIDS/VIIRS_Grid_DNB_2d/Data Fields/lon"][:]


def compare_location(name, latitude, longitude):
    row = np.abs(lat - latitude).argmin()
    col = np.abs(lon - longitude).argmin()

    # Select a small area around the location
    area = data[
        max(0, row - 5):min(data.shape[0], row + 6),
        max(0, col - 5):min(data.shape[1], col + 6)
    ]

    # Ignore missing measurements
    valid_values = area[area >= 0]

    if valid_values.size == 0:
        print(f"{name}: No valid measurements.")
        return

    average = np.mean(valid_values)

    if average < 1:
        category = "Lower Light"
    elif average < 5:
        category = "Moderate Light"
    else:
        category = "Higher Light"

    print(f"{name}: Average radiance = {average:.3f} nW/cm²/sr")
    print(f"Category: {category}")
    print()


compare_location("Location 1", 15.0, 75.0)
compare_location("Location 2", 12.0, 77.0)


