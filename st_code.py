import streamlit as st
import pandas as pd
import plotly.express as px

df=pd.read_csv("Retail_Data.csv")
df=df.drop(columns="Unnamed: 0")
st.set_page_config(page_title="Retail Performance Dashboard", page_icon=":bar_chart:", layout="wide")
st.title("Retail Performance Dashboard")


col1, col2, col3, col4, col5, col6, col7= st.columns(7)

tab1, tab2 = st.tabs(["Overview", "Price analysis"])

df["price_group"]=pd.qcut(df["price"], q=3, labels=["Low", "Medium", "High"])
df["return_group"]=pd.qcut(df["return_rate"], q=3, labels=["Low", "Medium", "High"])
df["weather_group"]=pd.qcut(df["weather_index"], q=3, labels=["Low", "Medium", "High"])
picked=st.sidebar.pills("Price level", ["Low", "Medium", "High"], selection_mode="multi")

if picked:
    df=df[df["price_group"].isin(picked)]


picked2=st.sidebar.pills("Return rate level", ["Low", "Medium", "High"], selection_mode="multi")
if picked2:
    df=df[df["return_group"].isin(picked2)]


picked3=st.sidebar.pills("Weather level", ["Low", "Medium", "High"], selection_mode="multi")
if picked3:
    df=df[df["weather_group"].isin(picked3)]

df = df.copy()
if len(df) < 20:
    st.warning("Too few rows. Widen the filters.")
    st.stop()
df2=df[["price", "discount", "footfall","promotion_intensity", "ad_spend", "competitor_price", "stock_level", "weather_index", "customer_sentiment", "return_rate"]]

with tab1:

    avg_price=df["price"].mean()
    col1.metric("AVG PRICE", f"{avg_price:.2f}")

    avg_discount=df["discount"].mean()
    col2.metric("AVG DISCOUNT", f"{avg_discount:.2f}%")

    avg_promotion_intensity=df["promotion_intensity"].mean()
    col3.metric("AVG PROMOTION SCORE", f"{avg_promotion_intensity:.1f}")

    avg_ad_spend=df["ad_spend"].mean()
    col4.metric("AVG AD SPEND", f"{avg_ad_spend:.2f}")

    avg_footfall=df["footfall"].mean()
    col5.metric("AVG FOOTFALL", f"{avg_footfall:.0f}")

    avg_customer_sentiment=df["customer_sentiment"].mean()
    col6.metric("AVG CUSTOMER SENTIMENT", f"{avg_customer_sentiment:.2f}")


    avg_return_rate=df["return_rate"].mean()
    col7.metric("AVG RETURN RATE", f"{avg_return_rate:.1%}")

    left, right=st.columns(2)

    # chart -1 promotion intensity vs footfall
    df["promotion_group"]=pd.qcut(df["promotion_intensity"], q=3, labels=["Low", "Medium", "High"])
    promotion_footfall=df.groupby("promotion_group", observed=True)["footfall"].mean().reset_index()
    left.subheader("Promotion Intensity vs Footfall")
    fig1=px.bar(promotion_footfall, x="promotion_group", y="footfall",color="promotion_group", color_discrete_map={"Low":"red", "Medium":"blue", "High":"green"})
    left.plotly_chart(fig1, use_container_width=True)


    # chart -2 ad spend vs footfall
    df["ad_spend_group"]=pd.qcut(df["ad_spend"], q=3, labels=["Low", "Medium", "High"])
    ad_spend_footfall=df.groupby("ad_spend_group", observed=True)["footfall"].mean().reset_index()
    right.subheader("Ad Spend vs Footfall")
    fig2=px.line(ad_spend_footfall, x="ad_spend_group", y="footfall", markers=True)
    right.plotly_chart(fig2, use_container_width=True)



    # chart -3 dicount vs customer sentiment
    df["discount_group"]=pd.cut(df["discount"], bins=[0,5,10,20],include_lowest=True, labels=["0-5%","5-10%","10-20%"])
    discount_sentiment=df.groupby("discount_group", observed=True)["customer_sentiment"].mean().reset_index()
    fig3=px.bar(discount_sentiment, x="customer_sentiment", y="discount_group", color="discount_group", orientation= "h" ,color_discrete_map={"0-5%":"yellow", "5-10%":"blue", "10-15%":"purple", "15-20%":"orange"})
    st.caption("Association only: higher discount goes with higher sentiment.")
    left.subheader("Discount vs Customer Sentiment")
    left.plotly_chart(fig3, use_container_width=True)
    
    #chart -6 footfall correlation with price, discount, promotion intensity, ad spend, competitor price, stock level, weather index, customer sentiment, return rate
    footfall_corr=df2.corr(numeric_only=True)["footfall"].drop("footfall").sort_values()
    fig6=px.bar(x=footfall_corr.values, y=footfall_corr.index, orientation="h")
    right.subheader("Footfall Correlation with Other Variables")
    right.plotly_chart(fig6)
    



   
with tab2:
    left, right=st.columns(2)
    #chart -5 price vs footfall
    price_footfall=df.groupby("price_group",observed=True)["footfall"].mean().reset_index()
    left.subheader("Price level vs Footfall")
    fig5=px.bar(price_footfall, x="price_group", y="footfall", color="price_group", color_discrete_map={"Low":"purple", "Medium":"blue", "High":"green"})
    left.plotly_chart(fig5)

     # chart -4 price difference vs footfall
    df["price_diff"]=df["competitor_price"]-df["price"]
    df["price_diff_group"]=pd.cut(df["price_diff"], bins=[-float("inf"),-2,0,2,float("inf")],labels=["Much costlier", "Slightly costlier", "Slightly cheaper", "Much cheaper"])
    fig4=px.box(df, x="price_diff_group", y="footfall", color="price_diff_group", color_discrete_map={"Much costlier":"red", "Slightly costlier":"orange", "Slightly cheaper":"blue", "Much cheaper":"green"},category_orders={"price_diff_group": ["Much costlier", "Slightly costlier", "Slightly cheaper", "Much cheaper"]})
    right.subheader("Price Difference vs Footfall")
    right.plotly_chart(fig4)
    right.caption("Weak link (correlation about -0.16). Price and competitor price are almost identical (0.97), so the gap is small.")
    


