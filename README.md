# Retail Performance Dashboard

I built this dashboard to find out what goes with higher footfall (customer visits) in a retail store.

**Live dashboard:** [retail-performance-main-dashboard.streamlit.app](https://retail-performance-main-dashboard.streamlit.app/)

## Data
Retail Store Product Sales Dataset from Kaggle. 15,000 rows, 10 columns. It is synthetic data.

## What I found
- Ad spend, promotion and discount go with higher footfall.
- Higher price goes with lower footfall.
- The competitor price gap shows no clear pattern.
- These are links only, not proof of cause.

Full report: [Retail_Performance_Analysis.pdf](Retail_Performance_Analysis.pdf)

## Screenshots
![Overview](RPD_image/Main_Dashboard_Page1.png)
![Price analysis](RPD_image/Main_Dashboard_Page2.png)

I started with a Matplotlib mock dashboard: [RPD_Mock_Dashboard.png](RPD_Mock_Dashboard.png)

## Run it yourself
    pip install -r requirements.txt
    py -m streamlit run st_code.py

## Tools
Python, Pandas, Plotly, Streamlit

## Note
I used AI (Claude) only for guidance and for fixing mistakes. The analysis, code and report are my own work.
