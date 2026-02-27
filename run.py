import numpy as np
import pandas as pd
import yaml
import argparse
import os
import json
import logging
import time
import sys

#Arguments
parser = argparse.ArgumentParser(description="MLOps Trading Signal Pipeline")
parser.add_argument("--input", required=True, help="Path to input CSV file")
parser.add_argument("--config", required=True, help="Path to config YAML file")
parser.add_argument("--output", required=True, help="Output path for metrics.json")
parser.add_argument("--log-file", required=True, help="Path to log file")
args = parser.parse_args()

#Configure Logging
logging.basicConfig(
    filename=args.log_file,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filemode='a'
)

#Load Config
try:
    with open(args.config, "r") as f:
        config = yaml.safe_load(f)
    
    Seed_val = config["seed"]
    Window_val = config["window"]
    Version_val = config["version"]
    np.random.seed(Seed_val)
    logging.info(f"--- Job Started ---")
    logging.info(f"Config loaded: seed={Seed_val}, window={Window_val}")
except Exception as e:
    print(json.dumps({"status": "error", "error_message": f"Config Error: {str(e)}"}))
    sys.exit(1)

start_time = time.time()

try:
    # Validation: File exists
    if not os.path.exists(args.input):
        raise FileNotFoundError(f"Missing input File: {args.input}")
    
    # Load Data
    logging.info(f"Reading input file: {args.input}")
    run = pd.read_csv(args.input, quotechar='"', skipinitialspace=True)
    
    #Table Conversion 
    if len(run.columns) == 1:
        logging.info("Detected single-column quoted CSV structure. Splitting...")
        new_cols = run.columns[0].replace('"', '').split(',')
        run = run[run.columns[0]].str.split(',', expand=True)
        run.columns = [c.strip().lower() for c in new_cols]
    else:
        run.columns = [col.strip().replace('"', '').lower() for col in run.columns]

    logging.info(f"Rows loaded: {len(run)}")

    # Empty File
    if run.empty:
        raise ValueError("The provided CSV file is empty")

    # Required Column
    if "close" not in run.columns:
        raise ValueError(f"Missing required column 'close'. Found: {list(run.columns)}")

    run["close"] = pd.to_numeric(run["close"], errors="coerce")
    run = run.dropna(subset=["close"])
    
    logging.info(f"Calculating rolling mean (window={Window_val})...")
    run["rolling_mean"] = run["close"].rolling(window=Window_val).mean()
    
    logging.info("Generating binary signal...")
    run['signal'] = (run['close'] > run['rolling_mean']).astype(int)

    # Metrics Summary
    latency_ms = int((time.time() - start_time) * 1000)
    signal_rate = float(run['signal'].mean())
    
    success_metrics = {
        "version": Version_val,
        "rows_processed": len(run),
        "metric": "signal_rate",
        "value": round(signal_rate, 4),
        "latency_ms": latency_ms,
        "seed": Seed_val,
        "status": "success"
    }

    with open(args.output, "w") as f:
        json.dump(success_metrics, f, indent=4)
    
    print(json.dumps(success_metrics))
    logging.info(f"Job completed successfully. signal_rate={round(signal_rate, 4)}, latency={latency_ms}ms")
    sys.exit(0)

except Exception as e:
    error_msg = str(e)
    logging.error(f"Execution Error: {error_msg}")
    
    error_metrics = {
        "version": Version_val,
        "status": "error",
        "error_message": error_msg
    }
    
    with open(args.output, "w") as f:
        json.dump(error_metrics, f, indent=4)
    
    print(json.dumps(error_metrics))
    sys.exit(1)