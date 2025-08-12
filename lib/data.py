from dataclasses import dataclass
import pandas as pd
import yfinance as yf

SUPPORTED_PERIODS = {"1d","5d","1mo","3mo","6mo","1y","ytd","5y","max"}

class DataError(Exception):
    """Raised when the ticker/period yields no data or inputs are invalid."""

def _normalize_ticker(t: str) -> str:
    return (t or "").strip().upper()

@dataclass(frozen=True)
class StockRequest:
    ticker: str
    period: str  # expected in SUPPORTED_PERIODS

def fetch_yahoo_data(req: StockRequest) -> pd.DataFrame:
    """
    Returns DataFrame with columns: ['date', 'adj_close'].
    Raises DataError on invalid input or empty data.
    """
    ticker = _normalize_ticker(req.ticker)
    period = req.period

    if ticker == "" or period not in SUPPORTED_PERIODS:
        raise DataError("Invalid ticker or period.")

    df = yf.Ticker(ticker).history(period=period, interval="1d", auto_adjust=False)

    if df is None or df.empty:
        raise DataError("No data found for this ticker/period.")

    if "Adj Close" not in df.columns:
        raise DataError("Adjusted Close not available for this ticker/period.")

    out = (
        df[["Adj Close"]]
        .rename(columns={"Adj Close": "adj_close"})
        .reset_index()
        .rename(columns={"Date": "date", "index": "date"})
    )

    out = out.dropna(subset=["adj_close"])
    if out.empty:
        raise DataError("No price points available after cleaning.")

    if pd.api.types.is_datetime64_any_dtype(out["date"]):
        out["date"] = out["date"].dt.tz_localize(None)

    return out
