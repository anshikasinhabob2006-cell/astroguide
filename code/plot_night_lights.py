
import h5py
import numpy as np
import matplotlib.pyplot as plt

file_path = "data/VNP46A4.A2023001.h25v07.002.2025162080718.h5"

with h5py.File(file_path, "r") as f:
    data = f[
        "HDFEOS/GRIDS/VIIRS_Grid_DNB_2d/Data Fields/OffNadir_Composite_Snow_Free"
    ][:]

    lat = f["HDFEOS/GRIDS/VIIRS_Grid_DNB_2d/Data Fields/lat"][:]
    lon = f["HDFEOS/GRIDS/VIIRS_Grid_DNB_2d/Data Fields/lon"][:]

# Ignore missing measurements
data = np.where(data < 0, np.nan, data)

plt.figure(figsize=(9, 6))
plt.imshow(
    data,
    extent=[lon.min(), lon.max(), lat.min(), lat.max()],
    origin="upper",
    cmap="inferno",
    aspect="auto"
)

plt.colorbar(label="Nighttime radiance (nW/cm²/sr)")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.title("AstroGuide: Nighttime Lights")
plt.tight_layout()

plt.savefig("outputs/night_lights_map.png", dpi=150)
plt.show()

print("Map saved in outputs/night_lights_map.png")
