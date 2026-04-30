# MLOps Project

A machine learning operations project.

## Setup

1. Create virtual environment:
   ```
   python -m venv venv
   ```

2. Activate virtual environment:
   - **Windows**: `venv\Scripts\activate`
   - **Mac/Linux**: `source venv/bin/activate`

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Project Structure

```
MLOps-project/
├── src/                  # Source code
├── tests/                # Unit tests
├── notebooks/            # Jupyter notebooks
├── data/                 # Data files
├── models/               # Trained models
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Development

### Run tests
```
pytest
```

### Format code
```
black src/ tests/
```

### Lint code
```
flake8 src/ tests/
```
