# PrimeTrade

A machine learning operations (MLOps) project for data processing and model evaluation.

## Project Structure

```
├── config.yaml           # Configuration settings
├── data.csv              # Input dataset
├── dockerfile            # Docker container configuration
├── metrics.json          # Model performance metrics
├── requirements.txt      # Python dependencies
├── run.py                # Main entry point
└── README.md             # This file
```

## Prerequisites

- Python 3.x
- Docker (optional, for containerized execution)
- Dependencies listed in `requirements.txt`

## Installation

### Local Setup

1. Install required dependencies:
```bash
pip install -r requirements.txt
```

### Docker Setup

1. Build the Docker image:
```bash
docker build -t mlops-task .
```

2. Run the container:
```bash
docker run --rm mlops-task
```

## Configuration

Edit `config.yaml` to customize project settings including data paths and model parameters.

## Usage

Run the main script:
```bash
python run.py
```

## Data

The project uses `data.csv` as input data. Ensure the data file is present and properly formatted before running.

## Metrics

Model performance metrics are stored in `metrics.json` after execution.

## License

[Add license information here]

## Contact

[Add contact information here]
