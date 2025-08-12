import plotly.graph_objects as go
import pandas as pd

def price_line(df: pd.DataFrame, ticker: str):
    """
    df columns: ['data','adj_close]

    """

    fig=go.Figure()
    fig.add_trace(
        go.Scatter(
            x=df['date'],
            y=df['adj_close'],
            mode='lines',
            name="Adj Close"
        )
    )

    fig.update_layout(
        title=f'{ticker} - Adjusted Close',
        xaxis_title="Date",
        yaxis_title="price",
        hovermode='x unified',
        margin=dict(l=20, r=20, t=50, b=20),
        template='plotly_white'
    )

    return fig