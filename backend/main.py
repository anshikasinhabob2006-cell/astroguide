
from pathlib import Path

import h5py
import numpy as np
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI(
    title="AstroGuide API",
    description="Analyze satellite-observed nighttime light levels.",
    version="1.0.0",
)

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
FRONTEND_DIR = BASE_DIR / "frontend"

DATA_FILE = DATA_DIR / "VNP46A4.A2023001.h25v07.002.2025162080718.h5"

# Dataset coverage: this satellite tile covers only part of India
MIN_LAT, MAX_LAT = 10.0042, 20.0
MIN_LON, MAX_LON = 70.0, 79.9958

DATA_PATH = (
    "HDFEOS/GRIDS/VIIRS_Grid_DNB_2d/Data Fields/"
    "OffNadir_Composite_Snow_Free"
)
LAT_PATH = "HDFEOS/GRIDS/VIIRS_Grid_DNB_2d/Data Fields/lat"
LON_PATH = "HDFEOS/GRIDS/VIIRS_Grid_DNB_2d/Data Fields/lon"


def load_dataset():
    """Load the satellite data and coordinate arrays."""
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Satellite dataset not found: {DATA_FILE}"
        )

    with h5py.File(DATA_FILE, "r") as file:
        radiance = file[DATA_PATH][:]
        latitudes = file[LAT_PATH][:]
        longitudes = file[LON_PATH][:]

    return radiance, latitudes, longitudes


@app.get("/api/health")
def health_check():
    return {"status": "ok", "message": "AstroGuide backend is running!"}


@app.get("/api/analyze")
def analyze_location(
    latitude: float = Query(...),
    longitude: float = Query(...),
):
    # Check whether the coordinates are inside this dataset's coverage
    if not (MIN_LAT <= latitude <= MAX_LAT):
        raise HTTPException(
            status_code=400,
            detail="Latitude is outside this dataset's coverage.",
        )

    if not (MIN_LON <= longitude <= MAX_LON):
        raise HTTPException(
            status_code=400,
            detail="Longitude is outside this dataset's coverage.",
        )

    try:
        radiance, latitudes, longitudes = load_dataset()
    except FileNotFoundError as error:
        raise HTTPException(status_code=500, detail=str(error))

    # Find the nearest satellite pixel
    row = int(np.abs(latitudes - latitude).argmin())
    col = int(np.abs(longitudes - longitude).argmin())

    # Select an 11 x 11 neighborhood around that pixel
    row_start = max(0, row - 5)
    row_end = min(radiance.shape[0], row + 6)
    col_start = max(0, col - 5)
    col_end = min(radiance.shape[1], col + 6)

    area = radiance[row_start:row_end, col_start:col_end]

    # Ignore missing satellite measurements
    valid = area[np.isfinite(area) & (area >= 0)]

    if valid.size == 0:
        raise HTTPException(
            status_code=404,
            detail="No valid satellite measurements found here.",
        )

    average = float(np.mean(valid))

    if average < 1:
        category = "Lower Light"
    elif average < 5:
        category = "Moderate Light"
    else:
        category = "Higher Light"

    
    # Convert invalid/missing measurements to JSON null.
    # Keep real zero-valued measurements as zero.
    radiance_grid = [
        [
            float(value) if np.isfinite(value) and value >= 0 else None
            for value in grid_row
        ]
        for grid_row in area
    ]

    return {
        "latitude": latitude,
        "longitude": longitude,
        "average_radiance": round(average, 3),
        "unit": "nW/cm^2/sr",
        "category": category,
        "valid_pixels": int(valid.size),
        "coverage": "Part of India only",
        "note": (
            "This is a satellite-light estimate, not a direct "
            "measurement of sky darkness or observing conditions."
        ),
        "radiance_grid": radiance_grid,
        "grid_center": {
            "row": row - row_start,
            "col": col - col_start,
        },
        "grid_description": (
            "Local satellite radiance values. Missing measurements "
            "are null. The selected location is marked at grid_center."
        ),
    }



@app.get("/")
def home():
    index_file = FRONTEND_DIR / "index.html"
    if not index_file.exists():
        return {
            "message": "AstroGuide backend is running!",
            "next_step": "Create the frontend files.",
            "api_docs": "/docs",
        }
    return FileResponse(index_file)


# Serve CSS, JavaScript and other frontend assets
app.mount(
    "/static",
    StaticFiles(directory=str(FRONTEND_DIR), check_dir=True),
    name="static",
)
