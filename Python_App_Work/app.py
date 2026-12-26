import streamlit as st
from src import ui, dashboard as dash
from src.app_data import get_orders

ui.setup("Home")
ui.hero("Olist Sales &amp; Customer Analytics", "Explore sales, customers, delivery and sellers, and predict the risk of a 1-2 star review.")
o = get_orders()
e, d = dash.executive(o), dash.delivery(o)
ui.tiles([("bag", f"R$ {e['revenue']/1e6:.2f}M", "Delivered revenue", "Item price plus freight"),
          ("cart", f"{len(o):,}", "Delivered orders", "Orders that reached the customer"),
          ("wallet", f"R$ {e['aov']:.2f}", "Average order value", "Revenue per delivered order"),
          ("truck", f"{d['on_time']:.1f}%", "On-time delivery", "Arrived by the promised date")], n=4)
ui.section("Where do you want to go?")
pages = [("layers", "Overview", "Business Overview", "The business, its problems and objectives", "1_Business_Overview"),
         ("bars", "Insights", "Dashboards", "Five dashboards with filters", "2_Insights"),
         ("warn", "Predict", "Review risk", "Score a delivered order", "3_Predict"),
         ("check", "Model", "Performance", "Accuracy, AUC and testing", "4_Model")]
ui.tiles([p[:4] for p in pages], n=4)
for col, p in zip(st.columns(4), pages):
    if col.button(f"Open {p[1]} →", key=p[4], type="primary", use_container_width=True):
        st.switch_page(f"pages/{p[4]}.py")
