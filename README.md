# 🌌 AstroGuide
### Satellite-Based Light Pollution Analysis for Astronomical Observation

AstroGuide is a web-based prototype that uses satellite-derived nighttime light data from the **VIIRS (Visible Infrared Imaging Radiometer Suite)** to analyze nighttime radiance around a user-provided geographic location.

The project aims to help users explore light-pollution conditions and assess the potential suitability of locations for astronomical observation.

## ✨ Features

- **Location-based analysis:** Enter latitude and longitude to analyze a geographical location.
- **Satellite data processing:** Uses VIIRS nighttime radiance data stored in HDF5 format.
- **Neighbourhood analysis:** Examines an 11 × 11 pixel neighbourhood around the selected location.
- **Radiance calculation:** Filters invalid values and calculates mean radiance.
- **Light-pollution classification:** Categorizes the result using predefined radiance thresholds.
- **Heatmap visualization:** Displays the spatial distribution of radiance around the selected location.

## ⚙️ How It Works

1. The user enters geographic coordinates.
2. AstroGuide identifies the nearest corresponding satellite pixel.
3. An 11 × 11 pixel neighbourhood is extracted.
4. Invalid or fill values are excluded.
5. Mean nighttime radiance is calculated.
6. The result is classified into a light-pollution category.
7. Numerical insights and a heatmap are displayed.

## 📊 Classification Method

| Mean radiance | Category |
|---|---|
| Below 1 | Lower |
| 1–5 | Moderate |
| Above 5 | Higher |

*These are predefined experimental thresholds used by the prototype, not universally accepted astronomical sky-quality standards.*

## 🛠️ Technology Stack

- **Programming:** Python
- **Backend:** FastAPI
- **Frontend:** HTML, CSS, JavaScript
- **Data processing:** NumPy, h5py
- **Data format:** HDF5
- **Satellite data:** VIIRS nighttime radiance

## 🛰️ Dataset

The VIIRS dataset is hosted separately on Hugging Face because of its large file size.

**Dataset:** https://huggingface.co/datasets/astroguide-lab/astroguide-data

## 📁 Repository Structure

- `backend/` – Backend application components
- `frontend/` – Web interface
- `code/` – Project code and supporting scripts
- `outputs/` – Generated outputs and visualizations
- `requirements.txt` – Python dependencies

## 🚀 Running the Project

1. Clone this repository:

   ```bash
   git clone https://github.com/anshikasinhabob2006-cell/astroguide.git
   cd astroguide
   ```

2. Create and activate a Python virtual environment.

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Download or configure access to the dataset using the Hugging Face dataset link above.

5. Start the FastAPI backend and open the frontend using the project-specific commands.

*Exact dataset placement and startup commands depend on the backend configuration.*

## ⚠️ Limitations

- The current dataset covers a limited geographical region.
- Satellite radiance is an indicator of nighttime artificial lighting; it is not a direct measurement of astronomical sky brightness.
- Results may be affected by invalid or missing satellite pixels.
- The classification uses predefined thresholds rather than a trained machine-learning model.

## 🔭 Future Scope

- Expand geographical coverage.
- Integrate historical satellite observations.
- Incorporate additional environmental factors.
- Validate results against ground-based sky-quality measurements.
- Explore AI-assisted analysis and more advanced geospatial visualization.

## 👩‍💻 Project Information

**Project:** AstroGuide  
**Type:** Individual Academic Project  
**Focus Areas:** Astronomy, Satellite Data Processing, Geospatial Analysis and Web Development

**Developed using:** Python, FastAPI and JavaScript.
