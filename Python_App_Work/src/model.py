"""Logistic regression: will a delivered order get a 1-2 star review?"""
import numpy as np, pandas as pd, streamlit as st
from sklearn.compose import make_column_transformer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from src.config import EXTRACT_DIR as E

NUM = ["delivery_days", "delay_days", "is_late", "est_days", "n_items", "n_sellers", "price_sum", "freight_sum", "max_installments"]
CAT = ["customer_state", "seller_state", "category_en"]

def dataset():
    o = pd.read_csv(E / "order_360.csv.gz", parse_dates=["purchase_dt", "estimated_dt"])
    o = o[(o.in_delivery_kpi == 1) & o.review_score.notna()].copy()
    items = pd.read_csv(E / "items.csv.gz")
    first = items.sort_values(["order_id", "order_item_id"]).drop_duplicates("order_id")
    first = first.merge(pd.read_csv(E / "products.csv.gz")[["product_id", "category_en"]], how="left")
    sellers = pd.read_csv(E / "seller_360.csv.gz")[["seller_id", "state"]].rename(columns={"state": "seller_state"})
    o = o.merge(first.merge(sellers, how="left")[["order_id", "category_en", "seller_state"]], on="order_id", how="left")
    o["est_days"] = (o.estimated_dt - o.purchase_dt).dt.total_seconds() / 86400
    o[CAT] = o[CAT].fillna("unknown")
    o[NUM] = o[NUM].fillna(0)
    return o[NUM + CAT], (o.review_score <= 2).astype(int)

@st.cache_resource(show_spinner="Training the logistic regression model...")
def train(balanced=False):
    X, y = dataset()
    Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
    pipe = make_pipeline(make_column_transformer((StandardScaler(), NUM), (OneHotEncoder(handle_unknown="ignore"), CAT)),
                         LogisticRegression(max_iter=3000, class_weight="balanced" if balanced else None))
    cv = cross_val_score(pipe, Xa, ya, cv=StratifiedKFold(5, shuffle=True, random_state=42), scoring="roc_auc")
    pipe.fit(Xa, ya)
    return dict(pipe=pipe, X=X, y=y, Xb=Xb, yb=yb, proba=pipe.predict_proba(Xb)[:, 1], cv=cv, n_train=len(Xa))
