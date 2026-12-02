import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_wine, load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, roc_curve, auc
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
from catboost import CatBoostClassifier

st.set_page_config(page_title="Классика vs Ансамбли", layout="wide")
st.title("Бенчмарк: Классика vs Ансамбли")

# Выбор датасета
dataset_name = st.selectbox("Датасет", ["Wine", "Breast Cancer"])
if dataset_name == "Wine":
    data = load_wine()
    class_names = list(data.target_names)
else:
    data = load_breast_cancer()
    class_names = list(data.target_names)

X, y = data.data, data.target
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s  = scaler.transform(X_test)

# Чекбоксы выбора моделей
st.subheader("Выберите модели")
col1, col2 = st.columns(2)
with col1:
    st.markdown("**Классика**")
    use_knn  = st.checkbox("kNN", True)
    use_tree = st.checkbox("Decision Tree", True)
    use_svm  = st.checkbox("SVM", True)
with col2:
    st.markdown("**Ансамбли**")
    use_rf   = st.checkbox("Random Forest", True)
    use_xgb  = st.checkbox("XGBoost", True)
    use_lgbm = st.checkbox("LightGBM", True)
    use_cat  = st.checkbox("CatBoost", True)

# Собираем выбранные модели
models = {}
if use_knn:  models["kNN"]  = KNeighborsClassifier(n_neighbors=5)
if use_tree: models["Tree"] = DecisionTreeClassifier(max_depth=5, random_state=42)
if use_svm:  models["SVM"]  = SVC(C=1, kernel="rbf", probability=True, random_state=42)
if use_rf:   models["RF"]   = RandomForestClassifier(n_estimators=200, random_state=42)
if use_xgb:  models["XGB"]  = XGBClassifier(n_estimators=200, learning_rate=0.1,
                                            max_depth=3, random_state=42,
                                            eval_metric="logloss", verbosity=0)
if use_lgbm: models["LGBM"] = LGBMClassifier(n_estimators=200, learning_rate=0.1,
                                             max_depth=3, random_state=42, verbose=-1)
if use_cat:  models["Cat"]  = CatBoostClassifier(iterations=200, learning_rate=0.1,
                                                 depth=3, random_state=42, verbose=0)

if not models:
    st.warning("Выберите хотя бы одну модель")
    st.stop()

# Обучение и сбор метрик
rows = []
plt.figure(figsize=(7, 5))
for name, model in models.items():
    model.fit(X_train_s, y_train)
    y_pred = model.predict(X_test_s)
    rows.append({"Модель": name,
                 "Accuracy": round(accuracy_score(y_test, y_pred), 4)})

    # ROC-кривая только для бинарной задачи
    if len(class_names) == 2 and hasattr(model, "predict_proba"):
        proba = model.predict_proba(X_test_s)[:, 1]
        fpr, tpr, _ = roc_curve(y_test, proba)
        plt.plot(fpr, tpr, label=f"{name} (AUC={auc(fpr, tpr):.3f})")

st.subheader("Сравнение Accuracy")
st.bar_chart(pd.DataFrame(rows).set_index("Модель"))

if len(class_names) == 2:
    st.subheader("ROC-кривые")
    plt.plot([0, 1], [0, 1], "k--", label="random")
    plt.xlabel("FPR")
    plt.ylabel("TPR")
    plt.legend()
    plt.tight_layout()
    st.pyplot(plt)
