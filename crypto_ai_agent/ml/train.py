# ml/train.py
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from ml.dataset import build_dataset

def train_model(symbol="BTC/USDT", timeframe="1h"):
    X, y, df = build_dataset(symbol, timeframe)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)

    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)

    acc = model.score(X_test, y_test)
    print(f"📊 Model trained for {symbol} | Test Accuracy: {acc:.2%}")

    # Save model
    joblib.dump(model, f"models/{symbol.replace('/', '_')}_rf.pkl")

    return model
