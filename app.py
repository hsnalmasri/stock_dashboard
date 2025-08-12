import streamlit as st
from lib.data import SUPPORTED_PERIODS, DataError, StockRequest, fetch_yahoo_data
from lib.charts import price_line

st.set_page_config(page_title="Stock Dashboard", layout='wide')
st.title("Stock Dashboard (MVP)")
st.caption("enter a ticker and period to plot Adjusted Close. (Functionality coming next.)")

# Keep period order human-friendly
PERIOD_OPTIONS = ["1d","5d","1mo","3mo","6mo","1y","ytd","5y","max"]

@st.cache_data(ttl=300, show_spinner=False)
def load_data_cashed(ticker: str, period: str):
    """Cache wrapper around our data function."""
    return fetch_yahoo_data(StockRequest(ticker=ticker, period=period))

with st.form("inputs"):
    ticker = st.text_input(
        "yahoo Finance Ticker",
        value="AAPL",
        placeholder="e.g. AAPL, MSFT, TSLA, 7203.T, ^GSPC",
        help="use exchange suffixes when needed (e.g. 7203.T for Toyota in Tokyo)"
    )
    period = st.selectbox("Period", PERIOD_OPTIONS, index=4)
    submitted=st.form_submit_button("Plot")

if submitted:
    try:
        with st.spinner("Fetching data..."):
            df = load_data_cashed(ticker, period)
        st.success(f"Loaded {len(df)} points.")
        fig=price_line(df, ticker=ticker.upper().strip())
        st.plotly_chart(fig, use_container_width=True)
    except DataError as e:
        st.error('Tciker not found or no data for the selected period.'
                 'Double-check the symbol (e.g., AAPL, MSFT, 7203.T).')
        st.caption(f"Details: {e}")
    except Exception as e:
        st.error("Unexpected error while fetching or plottin. Try agin in a minute.")
        st.caption(str(e))
else:
    st.info("Enter a ticker and click **Plot** to see the chart.")