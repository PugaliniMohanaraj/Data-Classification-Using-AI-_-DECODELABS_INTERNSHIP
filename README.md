# Iris Flower Classification Web App

A beginner-friendly machine learning web application that predicts Iris flower species using a trained K-Nearest Neighbors (KNN) model.

## Features

- Flask backend with a REST API endpoint: `POST /predict`
- Scikit-learn pipeline with:
  - Iris dataset loading
  - Train/test split (80/20)
  - Feature scaling using `StandardScaler`
  - KNN model training (`k=5`)
- Simple frontend (HTML/CSS/JavaScript) for entering flower measurements
- Dynamic prediction display with loading state
- Input validation on both frontend and backend

## Project Structure

```text
project02/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Installation

1. Clone or download this project.
2. Open a terminal in the project folder.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python app.py
```

Then open your browser and visit:

`http://127.0.0.1:5000`

## API Endpoint

### `POST /predict`

#### Request JSON

```json
{
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2
}
```

#### Success Response

```json
{
  "prediction": "Iris Setosa"
}
```

#### Error Response Example

```json
{
  "error": "Field 'sepal_length' must be a number."
}
```

## How It Works

1. On startup, `app.py` trains a KNN model using the Iris dataset.
2. When `/predict` is called, input data is validated.
3. The backend scales the input using the trained `StandardScaler`.
4. The model predicts a class index and maps it to:
   - Iris Setosa
   - Iris Versicolor
   - Iris Virginica
5. The result is returned as JSON and shown in the UI.

## Requirements

- Python 3.8+
- Packages:
  - Flask
  - scikit-learn

Install directly with:

```bash
pip install flask scikit-learn
```

## Learning Goals

This project demonstrates:

- Supervised learning basics
- Data preprocessing for inference consistency
- Training and serving an ML model with Flask
- Frontend-backend integration using `fetch()`
