import pandas as pd


def preprocess(X):
    X = X.copy()

    # date -> year, month, day
    date = pd.to_datetime(X["date"])
    X["year"] = date.dt.year
    X["month"] = date.dt.month
    X["day"] = date.dt.day
    X = X.drop(columns=["date"])

    # encodage des catégories
    X = pd.get_dummies(X, columns=["state_holiday", "day_of_week"], dtype=int)

    return X