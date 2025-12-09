# Optimised Resource Intelligence Matrix

A comprehensive Flask web application for optimizing education resource allocation in Zimbabwe using machine learning and data analytics.

## Overview

The Optimised Resource Intelligence Matrix is a data-driven system designed to address resource allocation challenges in Zimbabwe's education sector. It uses machine learning algorithms to analyze resource distribution patterns, predict future needs, and provide optimization recommendations.

## Features

- **Resource Analysis**: Analyze resource allocation patterns and identify gaps between urban and rural schools
- **Predictive Modeling**: Forecast future resource needs based on population growth and performance trends
- **Spatial Analysis**: Map resource distribution at provincial level for informed decision-making
- **Optimization Engine**: Recommend optimal distribution strategies for equitable resource allocation
- **Performance Correlation**: Analyze correlations between resource allocation and academic performance
- **Smart Recommendations**: Get actionable insights and recommendations for policy makers

## Project Structure

```
MATRIX/
├── src/                          # Source code
│   └── flask_app.py             # Main Flask application
├── app/                         # Flask app structure
│   ├── templates/               # HTML templates
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── dashboard.html
│   │   ├── predictions.html
│   │   ├── optimization.html
│   │   └── analysis.html
│   └── static/                  # Static assets
│       ├── css/
│       │   └── style.css
│       ├── js/
│       │   └── main.js
│       └── images/
├── models/                      # Trained ML models
│   ├── resource_classifier.pkl
│   ├── performance_regressor.pkl
│   ├── enrollment_predictor.pkl
│   ├── cluster_model.pkl
│   ├── feature_scaler.pkl
│   ├── future_scaler.pkl
│   ├── cluster_scaler.pkl
│   ├── province_encoder.pkl
│   ├── location_encoder.pkl
│   ├── school_type_encoder.pkl
│   ├── infrastructure_encoder.pkl
│   ├── resources_encoder.pkl
│   ├── performance_encoder.pkl
│   ├── feature_columns.pkl
│   ├── future_features.pkl
│   └── cluster_features.pkl
├── data/                        # Data files
│   ├── processed_dataset.csv
│   └── zimbabwe_education_resource_dataset.csv
├── scripts/                     # Utility scripts
│   ├── generate_education_dataset.py
│   ├── save_models.py
│   └── run_app.py
├── notebooks/                   # Jupyter notebooks
│   └── Optimised_Resource_Intelligence_Matrix.ipynb
├── tests/                       # Test files
│   └── test_app.py
├── docs/                        # Documentation
│   └── Optimised_Resource_Intelligence_Matrix_Implementation_Guide.docx
├── assets/                      # Generated assets
│   └── zimbabwe_schools_map.html
├── main.py                      # Main entry point
├── requirements.txt             # Python dependencies
└── README.md                    # Project documentation
```

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd MATRIX
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Generate the dataset**:
   ```bash
   python scripts/generate_education_dataset.py
   ```

5. **Train and save models**:
   ```bash
   python scripts/save_models.py
   ```

6. **Run the application**:
   ```bash
   python main.py
   ```

7. **Access the application**:
   Open your browser and navigate to `http://localhost:5000`

## Usage

### Dashboard
- View key metrics and statistics
- Analyze resource distribution across provinces
- Monitor performance trends

### Predictions
- Input school information to predict:
  - Resource availability
  - Academic performance
  - Future enrollment
  - Cluster assignment

### Optimization
- Set budget constraints
- Choose optimization goals
- Get resource allocation recommendations

### Analysis
- Geographic analysis of resource distribution
- Performance correlation analysis
- Trends and insights

## API Endpoints

- `GET /api/school-data` - Get all school data
- `GET /api/provincial-stats` - Get provincial statistics
- `GET /api/resource-distribution` - Get resource distribution data
- `GET /api/performance-by-location` - Get performance by location
- `POST /api/predict` - Make predictions for a school
- `POST /api/optimize` - Run resource optimization
- `GET /api/recommendations` - Get system recommendations

## Machine Learning Models

1. **Resource Classifier**: Random Forest model to predict resource availability levels
2. **Performance Regressor**: Random Forest model to predict academic performance
3. **Enrollment Predictor**: Gradient Boosting model to forecast future enrollment
4. **Cluster Model**: K-Means clustering to identify school archetypes

## Dataset

The system uses a synthetic dataset of 10,000 schools across Zimbabwe with the following features:
- School demographics (enrollment, teachers, classrooms)
- Resource availability (equipment, internet, infrastructure)
- Academic performance (pass rates, dropout rates)
- Economic indicators (budget, local economic index)
- Geographic information (province, location type, coordinates)

## Technologies Used

- **Backend**: Flask, Python
- **Machine Learning**: scikit-learn, pandas, numpy
- **Visualization**: Chart.js, Plotly
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Data Processing**: pandas, numpy
- **Optimization**: PuLP (Linear Programming)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support and questions, please contact the development team.

## Acknowledgments

- Zimbabwe Ministry of Education
- Data science community
- Open source contributors
