from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import average_precision_score, precision_score, recall_score, mean_absolute_error
from sklearn.model_selection import train_test_split

DATA = Path(__file__).resolve().parent / "data"
SENSORS = ["Air temperature [K]", "Process temperature [K]", "Rotational speed [rpm]",
           "Torque [Nm]", "Tool wear [min]"]
SETS = ["FD001", "FD002", "FD003", "FD004"]
ENGINE = ["unit", "cycle"] + [f"setting{i}" for i in range(1, 4)] + [f"s{i}" for i in range(1, 22)]

def features(df):
    x = df[SENSORS].copy()
    x["delta_K"] = x[SENSORS[1]] - x[SENSORS[0]]
    x["power_W"] = x[SENSORS[2]] * x[SENSORS[3]] * np.pi / 30
    for kind in "LMH":
        x["type_" + kind] = (df["Type"] == kind).astype(int)
    return x

def classification():
    df = pd.read_csv(DATA / "ai4i2020.csv")
    y = df["Machine failure"]
    train, test, yt, yv = train_test_split(features(df), y, test_size=.2, stratify=y, random_state=42)
    model = RandomForestClassifier(n_estimators=150, min_samples_leaf=2,
                                   class_weight="balanced_subsample", n_jobs=4, random_state=42)
    model.fit(train, yt)
    score = model.predict_proba(test)[:, 1]
    pred = score >= .5
    metrics = {"Precisión media (AP)": average_precision_score(yv, score),
               "Precisión": precision_score(yv, pred, zero_division=0),
               "Sensibilidad": recall_score(yv, pred, zero_division=0),
               "Proporción de fallas": yv.mean()}
    return model, metrics, pd.DataFrame({"Falla observada": yv.to_numpy(), "Puntuación": score})

def remaining(df):
    return df.groupby("unit")["cycle"].transform("max") - df["cycle"]

def regression(dataset):
    if dataset not in SETS:
        raise ValueError("Subconjunto desconocido")
    base = DATA / "NASA_CMAPSS"
    def read(split):
        return pd.read_csv(base / f"{split}_{dataset}.txt", sep=r"\s+", header=None)
    train, test = read("train"), read("test")
    train.columns = test.columns = ENGINE
    last = test.sort_values(["unit", "cycle"]).groupby("unit").tail(1)
    truth = read("RUL").iloc[:, 0].to_numpy()
    if not np.array_equal(last.unit.to_numpy(), np.arange(1, len(truth) + 1)):
        raise ValueError("Las etiquetas de vida útil no coinciden con los motores.")
    model = RandomForestRegressor(n_estimators=80, max_depth=14, min_samples_leaf=5,
                                  n_jobs=4, random_state=42)
    model.fit(train[ENGINE[1:]], remaining(train))
    pred = model.predict(last[ENGINE[1:]])
    metrics = {"MAE en ciclos": mean_absolute_error(truth, pred),
               "RMSE en ciclos": np.sqrt(np.mean((truth - pred) ** 2))}
    return model, metrics, pd.DataFrame({"Motor": last.unit.to_numpy(), "Real": truth, "Estimación": pred})
