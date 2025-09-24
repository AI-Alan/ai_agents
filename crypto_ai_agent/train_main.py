# train_main.py
import yaml
import os
from ml.train import train_model

if __name__ == "__main__":
    print("🚀 Training ML Models for all symbols...")

    # Load config
    with open("config/config.yaml") as f:
        cfg = yaml.safe_load(f)

    os.makedirs("models", exist_ok=True)

    # Train models for each symbol in universe
    for symbol in cfg["universe"]:
        print(f"\n🔍 Training model for {symbol}...")
        train_model(symbol, cfg["timeframe"])
