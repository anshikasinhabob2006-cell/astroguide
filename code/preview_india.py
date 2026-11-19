
import rasterio
import matplotlib.pyplot as plt
from rasterio.windows import from_bounds

file_path = "data/BlackMarble_2016_01deg_geo.tif"

with rasterio.open(file_path) as src:
    # Approximate geographical bounds of India
    window = from_bounds(
        left=68,
        bottom=6,
        right=98,
        top=38,
        transform=src.transform
    )

    image = src.read(window=window)

    image = image.transpose(1, 2, 0)

plt.figure(figsize=(9, 7))
plt.imshow(
    image,
    extent=[68, 98, 6, 38],
    origin="upper"
)
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.title("AstroGuide: India Nighttime Lights Preview")
plt.tight_layout()

plt.savefig("outputs/india_night_lights_preview.png", dpi=150)
plt.show()

print("India preview saved in the outputs folder!")
