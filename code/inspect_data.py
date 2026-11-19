
import rasterio
import numpy as np

file_path = "data/BlackMarble_2016_01deg_geo.tif"

with rasterio.open(file_path) as src:
    print("Number of bands:", src.count)
    print("Image width:", src.width)
    print("Image height:", src.height)
    print("Coordinate system:", src.crs)
    print("Geographic bounds:", src.bounds)
    print("Data types:", src.dtypes)
    print("No-data value:", src.nodata)
    print("File tags:", src.tags())

    for band_number in range(1, src.count + 1):
        band = src.read(band_number, masked=True)
        valid = band.compressed()

        print(f"\nBand {band_number}")
        print("Valid pixel count:", valid.size)

        if valid.size > 0:
            print("Minimum:", np.min(valid))
            print("Maximum:", np.max(valid))
            print("Mean:", np.mean(valid))
