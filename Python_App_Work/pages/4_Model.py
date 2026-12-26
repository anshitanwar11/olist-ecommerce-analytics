import numpy as np, pandas as pd, plotly.express as px, streamlit as st
from sklearn import metrics as sk
from src import ui, model

ui.setup("Model")
ui.hero("Model performance", "Logistic regression results on orders the model has not seen.")
balanced = st.toggle("Show the balanced model")
cut = st.slider("Decision threshold", 0.05, 0.95, 0.50, 0.05)
m = model.train(balanced)
y, p = m["yb"], m["proba"]
q = (p >= cut).astype(int)
vals = [("Accuracy", sk.accuracy_score(y, q)), ("ROC-AUC", sk.roc_auc_score(y, p)), ("Recall", sk.recall_score(y, q)),
        ("Precision", sk.precision_score(y, q, zero_division=0)), ("F1", sk.f1_score(y, q))]
for col, (k, v) in zip(st.columns(5), vals):
    col.metric(k, f"{v:.3f}" if k == "ROC-AUC" else f"{v:.1%}")
st.info(f"Always guessing 'not unhappy' would score {1 - y.mean():.1%} accuracy, so read accuracy together with AUC and recall.")

def show(fig):
    fig.update_layout(template="plotly_white", font=dict(color="#1B2A5B", size=13))
    fig.update_xaxes(automargin=True); fig.update_yaxes(automargin=True)
    st.plotly_chart(fig, use_container_width=True, theme=None)

a, b = st.columns(2)
with a:
    names = ["Not unhappy", "Unhappy"]
    show(px.imshow(sk.confusion_matrix(y, q), x=names, y=names, text_auto=True, color_continuous_scale="Blues",
                   labels=dict(x="Predicted", y="Actual"), title="Confusion matrix (test set)"))
with b:
    fpr, tpr, _ = sk.roc_curve(y, p)
    show(px.line(x=fpr, y=tpr, labels=dict(x="False positive rate", y="True positive rate"), title="ROC curve"))
names = [n.split("__")[1] for n in m["pipe"][0].get_feature_names_out()]
odds = pd.Series(np.exp(m["pipe"][-1].coef_[0]), index=names)
top = odds.loc[np.log(odds).abs().sort_values(ascending=False).head(12).index].sort_values()
show(px.bar(x=top.values, y=top.index, orientation="h", title="Strongest drivers (odds ratio, above 1 = more risk)",
            labels=dict(x="Odds ratio", y="")))
st.subheader("How the model is trained")
st.markdown(f"""
1. **Data:** {len(m['y']):,} delivered orders that have a review and valid delivery dates.
2. **Target:** unhappy = review score of 2 or less ({m['y'].mean():.1%} of orders).
3. **Inputs:** {", ".join(model.NUM + model.CAT)}. Category and seller state come from the order's first item.
4. **Split:** 80% training ({m['n_train']:,} orders) and 20% test ({len(y):,}), stratified.
5. **Preparation:** numbers are scaled and text fields are one-hot encoded.
6. **Model:** logistic regression. 5-fold cross-validated AUC: **{m['cv'].mean():.3f}** (± {m['cv'].std():.3f}).
""")
st.subheader("Test the model on real orders")
if st.button("Pick 10 random test orders"):
    s = m["Xb"].sample(10)
    pr = m["pipe"].predict_proba(s)[:, 1]
    st.dataframe(pd.DataFrame({"Delivery days": s.delivery_days.round(1), "Late": s.is_late.astype(int), "Items": s.n_items.astype(int),
                               "Risk %": (pr * 100).round(1), "Predicted unhappy": pr >= cut, "Actually unhappy": y.loc[s.index] == 1}),
                 hide_index=True, use_container_width=True)
