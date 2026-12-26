import pandas as pd, streamlit as st
from src import ui, model

ui.setup("Predict")
ui.hero("Predict review risk", "Enter a delivered order to estimate the chance of a 1-2 star review.")
balanced = st.toggle("Catch more unhappy orders (balanced model, more false alarms)")
m = model.train(balanced)
X = m["X"]
with st.form("f"):
    a, b, c = st.columns(3)
    est = a.number_input("Promised delivery time (days)", 1, 200, 23)
    days = b.number_input("Actual delivery time (days)", 0, 220, 10)
    inst = c.number_input("Payment instalments", 0, 24, 1)
    items = a.number_input("Number of items", 1, 21, 1)
    sellers = b.number_input("Number of sellers", 1, 5, 1)
    price = c.number_input("Items price (BRL)", 1.0, 15000.0, 100.0)
    freight = a.number_input("Freight (BRL)", 0.0, 2000.0, 20.0)
    cs = b.selectbox("Customer state", sorted(X.customer_state.unique()), index=sorted(X.customer_state.unique()).index("SP"))
    ss = c.selectbox("Seller state", sorted(X.seller_state.unique()), index=sorted(X.seller_state.unique()).index("SP"))
    cat = a.selectbox("Product category", sorted(X.category_en.unique()))
    cut = st.slider("Flag as risky from this probability", 0.05, 0.95, 0.50, 0.05)
    go = st.form_submit_button("Predict", type="primary")
if go:
    if sellers > items:
        st.error("Sellers cannot be more than items.")
    else:
        row = pd.DataFrame([dict(delivery_days=days, delay_days=days - est, is_late=int(days > est), est_days=est, n_items=items,
                                 n_sellers=sellers, price_sum=price, freight_sum=freight, max_installments=inst,
                                 customer_state=cs, seller_state=ss, category_en=cat)])
        p = m["pipe"].predict_proba(row)[0, 1]
        st.metric("Probability of a 1-2 star review", f"{p:.1%}")
        st.progress(float(p))
        if p >= cut:
            st.error("High risk: contact this customer.")
        else:
            st.success("Low risk: no action needed.")
