# 🌌 AstroGuide
### Satellite-Based Light Pollution Analysis for Astronomical Observation

AstroGuide is a web-based project that uses satellite-derived nighttime radiance data from **VIIRS (Visible Infrared Imaging Radiometer Suite)** to analyze light pollution around a user-selected geographical location.

The project aims to help users explore nighttime artificial-light conditions and assess the potential suitability of locations for astronomical observation.

## ✨ Key Features

- **Coordinate-based analysis:** Enter latitude and longitude to analyze a selected location.
- **VIIRS satellite data integration:** Processes nighttime radiance data stored in HDF5 format.
- **Neighbourhood analysis:** Examines an 11 × 11 pixel area around the nearest satellite pixel.
- **Radiance calculation:** Filters invalid or fill values and calculates mean radiance.
- **Light-pollution classification:** Categorizes locations using predefined experimental thresholds.
- **Heatmap visualization:** Displays the spatial distribution of nighttime radiance.
- **Interactive web interface:** Presents analysis results in an accessible format.

## ⚙️ How AstroGuide Works

1. The user enters latitude and longitude.
2. The backend identifies the nearest corresponding satellite pixel.
3. An 11 × 11 pixel neighbourhood is selected.
4. Invalid or fill values are filtered out.
5. The mean nighttime radiance is calculated.
6. The result is classified using predefined thresholds.
7. The application displays the classification, numerical results and heatmap.

## 📊 Classification Method

AstroGuide currently uses the following experimental thresholds:

| Mean radiance | Classification |
|---|---|
| Below 1 | Lower |
| 1–5 | Moderate |
| Above 5 | Higher |

*Note: These thresholds are used for this prototype and are not universal astronomical sky-quality standards.*

## 🛠️ Technology Stack

| Component | Technologies |
|---|---|
| Programming Language | Python |
| Backend | FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Data Processing | NumPy, h5py |
| Data Storage Format | HDF5 |
| Satellite Data | VIIRS nighttime radiance |

## 🛰️ Dataset

AstroGuide uses VIIRS satellite nighttime radiance data.

Due to its large size, the dataset is hosted separately on Hugging Face.

**Hugging Face Dataset:**  
https://huggingface.co/datasets/astroguide-lab/astroguide-data

## 📁 Project Structure

```text
AstroGuide/
│
├── backend/
│   └── main.py
│
├── frontend/
│
├── code/
│
├── outputs/
│
├── requirements.txt
│
└── README.md
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/anshikasinhabob2006-cell/astroguide.git
cd astroguide
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the dataset

Download or obtain the VIIRS HDF5 dataset from the Hugging Face dataset repository.

Place the dataset at the location expected by the backend configuration.

### 4. Start the FastAPI backend

```bash
cd backend
uvicorn main:app --reload
```

*This command assumes the FastAPI application instance is named `app` in `main.py`.*

### 5. Access the application API

- Local API: http://127.0.0.1:8000
- Interactive API documentation: http://127.0.0.1:8000/docs

## ⚠️ Limitations

- Current satellite dataset coverage is geographically limited.
- Satellite radiance indicates nighttime artificial lighting; it does not directly measure actual astronomical sky brightness or star visibility.
- Invalid and missing satellite pixels can affect the analysis.
- Classification currently relies on predefined thresholds rather than a trained machine-learning model.

## 🔭 Future Scope

- Expand geographical coverage using additional satellite datasets.
- Integrate historical nighttime radiance observations.
- Incorporate additional environmental factors.
- Validate satellite-based results using ground-based sky-quality measurements.
- Explore AI-assisted analysis and advanced geospatial visualization.

## 👩‍💻 Project Details

**Project Name:** AstroGuide  
**Project Type:** Individual Academic Project  
**Domain:** Astronomy, Satellite Data Processing, Geospatial Analysis and Web Development

**GitHub Repository:**  
https://github.com/anshikasinhabob2006-cell/astroguide

**Dataset:**  
https://huggingface.co/datasets/astroguide-lab/astroguide-data

---

*Built with curiosity about astronomy and an interest in applying computer science to real-world space-related problems. 🌌*
