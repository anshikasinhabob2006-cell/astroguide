# 🌌 AstroGuide
### Satellite-Based Light Pollution Analysis for Astronomical Observation

AstroGuide is a web-based application that analyzes satellite-observed nighttime radiance using **VIIRS (Visible Infrared Imaging Radiometer Suite)** data.

By allowing users to enter geographical coordinates, AstroGuide estimates local nighttime artificial-light levels using satellite measurements and presents the results through numerical analysis and heatmap visualization.

The project explores how satellite data processing and web technologies can support astronomical location assessment.

## ✨ Features

- **Coordinate-based analysis:** Enter latitude and longitude to analyze a selected location.
- **VIIRS satellite integration:** Processes nighttime radiance data stored in HDF5 format.
- **11 × 11 neighbourhood analysis:** Examines up to 121 satellite pixels around the nearest corresponding pixel.
- **Invalid data filtering:** Excludes missing, non-finite and negative measurements.
- **Radiance calculation:** Computes mean radiance from valid neighbourhood measurements.
- **Light-level classification:** Categorizes results using predefined experimental thresholds.
- **Interactive heatmap:** Visualizes the spatial distribution of satellite radiance.
- **FastAPI backend:** Provides API endpoints for health checks and location analysis.

## ⚙️ How It Works

1. The user enters latitude and longitude.
2. AstroGuide checks whether the coordinates fall within the available dataset coverage.
3. The nearest satellite pixel is identified using the latitude and longitude coordinate arrays.
4. An 11 × 11 pixel neighbourhood is selected around that pixel, with smaller windows possible near dataset boundaries.
5. Invalid measurements are filtered out.
6. Mean nighttime radiance is calculated from valid pixels.
7. The result is classified using predefined thresholds.
8. The backend returns the analysis as JSON, including the radiance grid and selected grid-centre position.
9. The frontend presents the results and heatmap.

## 📊 Light-Level Classification

AstroGuide currently uses predefined experimental thresholds:

| Mean Radiance (nW/cm²/sr) | Category |
|---|---|
| Below 1 | Lower Light |
| 1 to below 5 | Moderate Light |
| 5 or above | Higher Light |

*These thresholds are prototype-specific and should not be interpreted as universal astronomical sky-quality standards.*

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Numerical Processing | NumPy |
| HDF5 Processing | h5py |
| Data Format | HDF5 |
| Satellite Dataset | VIIRS nighttime radiance |

## 🛰️ Dataset

AstroGuide uses VIIRS nighttime radiance data stored in HDF5 format.

Since the dataset is large, it is hosted separately on Hugging Face rather than being included in this GitHub repository.

**Download the dataset:**  
https://huggingface.co/datasets/astroguide-lab/astroguide-data

### Dataset Setup

1. Download the HDF5 dataset from the Hugging Face repository.
2. Create a folder named `data` in the root directory of the cloned AstroGuide repository.
3. Place the downloaded file inside the `data` folder.
4. Ensure the filename matches the expected filename:

`VNP46A4.A2023001.h25v07.002.2025162080718.h5`

The expected directory structure is:

```text
AstroGuide/
├── backend/
│   └── main.py
├── frontend/
├── data/
│   └── VNP46A4.A2023001.h25v07.002.2025162080718.h5
├── requirements.txt
└── README.md
```
### Geographic Coverage

The current satellite tile covers approximately:

- Latitude: 10.0042° N to 20.0° N
- Longitude: 70.0° E to 79.9958° E

The application currently supports analysis only within this geographical coverage.

## 📁 Project Structure

```text
AstroGuide/
│
├── backend/
│   └── main.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── data/
│   └── VNP46A4.A2023001.h25v07.002.2025162080718.h5
│
├── code/
├── outputs/
├── requirements.txt
└── README.md
```

*The frontend filenames and optional folders above illustrate the intended structure; adjust them to match the actual repository.*

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/anshikasinhabob2006-cell/astroguide.git

cd astroguide
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Download the satellite dataset

Download the HDF5 dataset from:

https://huggingface.co/datasets/astroguide-lab/astroguide-data

Place the downloaded file inside the root-level `data/` directory.

The expected filename is:

```text
VNP46A4.A2023001.h25v07.002.2025162080718.h5
```

### 4. Run the application

From the repository root:

```bash
uvicorn backend.main:app --reload
```

### 5. Open AstroGuide

- Web application: http://127.0.0.1:8000/
- API health check: http://127.0.0.1:8000/api/health
- Interactive API documentation: http://127.0.0.1:8000/docs

## 🔌 API Endpoints

| Endpoint | Method | Purpose |
|---|---|---|
| `/` | GET | Serves the AstroGuide frontend |
| `/api/health` | GET | Checks backend availability |
| `/api/analyze` | GET | Analyzes a geographical location |
| `/docs` | GET | Opens interactive Swagger documentation |

### Example API Request

```text
/api/analyze?latitude=15&longitude=75
```

The response includes:

- Input coordinates
- Average radiance
- Light-level category
- Number of valid pixels
- Radiance grid
- Grid-centre coordinates
- Data interpretation note

## ⚠️ Limitations

- The current dataset provides limited geographical coverage.
- Satellite radiance is an indicator of nighttime artificial lighting, not a direct measurement of actual sky brightness or star visibility.
- Missing or invalid satellite measurements can affect the analysis.
- The current classification uses predefined thresholds rather than a trained machine-learning model.
- The backend loads the satellite arrays into memory for analysis, which may affect performance with larger datasets or multiple concurrent requests.

## 🔭 Future Scope

- Expand geographical coverage using additional VIIRS datasets.
- Integrate historical satellite observations for temporal comparisons.
- Incorporate additional environmental factors affecting astronomical observations.
- Validate satellite-based estimates using ground-based sky-quality measurements.
- Explore AI-assisted analysis and advanced geospatial visualization.
- Improve data-loading efficiency and backend scalability.

## 👩‍💻 Project Information

**Project Name:** AstroGuide  
**Project Type:** Individual Academic Project  
**Domain:** Astronomy, Satellite Data Processing, Geospatial Analysis and Web Development

**GitHub Repository:**  
https://github.com/anshikasinhabob2006-cell/astroguide

**Dataset:**  
https://huggingface.co/datasets/astroguide-lab/astroguide-data

---

*Built with curiosity about astronomy and an interest in applying computer science to space-related problems. 🌌*
