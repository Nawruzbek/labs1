# app.py — Streamlit-приложение для лабораторной №4
# Запуск:  streamlit run app.py   (из терминала, в активированном gui_env)

import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_wine, load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import (confusion_matrix, classification_report,
                             accuracy_score)

st.set_page_config(page_title="Lab4: Классификация", layout="wide")
st.title("Сравнительный анализ классификаторов")

# --- 1) Выбор датасета ---
dataset_name = st.selectbox("Датасет", ["Wine", "Breast Cancer"])
if dataset_name == "Wine":
    data = load_wine(); class_names = list(data.target_names)
else:
    data = load_breast_cancer(); class_names = list(data.target_names)

X, y = data.data, data.target
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s  = scaler.transform(X_test)

# --- 2) Выбор модели + динамические гиперпараметры ---
model_name = st.selectbox("Модель", ["kNN", "Decision Tree", "SVM", "MLP"])

if model_name == "kNN":
    k = st.slider("n_neighbors", 1, 15, 5)
    w = st.selectbox("weights", ["uniform", "distance"])
    model = KNeighborsClassifier(n_neighbors=k, weights=w)

elif model_name == "Decision Tree":
    d = st.slider("max_depth", 1, 20, 5)
    c = st.selectbox("criterion", ["gini", "entropy"])
    model = DecisionTreeClassifier(max_depth=d, criterion=c, random_state=42)

elif model_name == "SVM":
    C = st.select_slider("C", options=[0.1, 1, 10, 100], value=1)
    kernel = st.selectbox("kernel", ["linear", "rbf"])
    model = SVC(C=C, kernel=kernel, random_state=42)   # без probability

else:  # MLP
    h = st.slider("hidden layer size", 10, 200, 50, step=10)
    a = st.select_slider("alpha", options=[0.0001, 0.001, 0.01, 0.1], value=0.001)
    model = MLPClassifier(hidden_layer_sizes=(h,), alpha=a,
                          max_iter=2000, random_state=42)

# --- 3) Обучение и метрики в реальном времени ---
model.fit(X_train_s, y_train)
y_pred = model.predict(X_test_s)

acc = accuracy_score(y_test, y_pred)
cm  = confusion_matrix(y_test, y_pred)
rep = classification_report(y_test, y_pred, target_names=class_names,
                            output_dict=True, zero_division=0)

col1, col2 = st.columns(2)
with col1:
    st.metric("Accuracy", f"{acc:.4f}")
    fig, ax = plt.subplots(figsize=(4, 3))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", cbar=False,
                xticklabels=class_names, yticklabels=class_names, ax=ax)
    ax.set_xlabel("Predicted"); ax.set_ylabel("Actual")
    st.pyplot(fig)

with col2:
    st.subheader("Classification Report")
    st.dataframe(pd.DataFrame(rep).transpose().round(4))
