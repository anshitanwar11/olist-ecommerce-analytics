from src import ui

ui.setup("Business Overview")
ui.hero("Business Overview", "Olist is a Brazilian marketplace that connects thousands of independent sellers with customers across Brazil (data from 2016 to 2018).")
ui.section("The customer journey")
ui.tiles([("cart", "1", "Order placed", "A customer buys from one or more sellers."),
          ("wallet", "2", "Payment", "Card, boleto, voucher or debit."),
          ("truck", "3", "Delivery", "The seller ships and a carrier delivers."),
          ("star", "4", "Review", "The customer rates the order 1 to 5.")], n=4)
ui.section("Business problems")
ui.tiles([("truck", "8.1%", "Late deliveries", "Late orders get far more 1-2 star reviews."),
          ("repeat", "3.12%", "Few repeat customers", "Very few customers order more than once."),
          ("bag", "37.4%", "Concentrated sales", "Share of revenue from São Paulo. 18 of 74 categories bring 80%."),
          ("warn", "198", "Sellers need attention", "Low ratings or frequent late delivery."),
          ("frown", "12.8%", "Unhappy customers", "Share of delivered, reviewed orders with 1-2 stars."),
          ("layers", "9", "Separate tables", "Scattered data makes problems hard to see.")])
ui.section("Business objectives")
ui.tiles([("bars", "01", "Track performance", "Revenue and orders by month, state and category."),
          ("clock", "02", "Improve delivery", "Find where and why orders are late."),
          ("smile", "03", "Raise satisfaction", "Understand what drives low reviews."),
          ("check", "04", "Manage sellers", "Reward strong sellers and support weak ones."),
          ("repeat", "05", "Retain customers", "Measure repeat purchases and follow up."),
          ("warn", "06", "Predict risk", "Flag orders likely to get 1-2 stars.")])
