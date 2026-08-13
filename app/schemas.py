from pydantic import BaseModel


class StockFeatures(BaseModel):

    Open: float
    High: float
    Low: float
    Close: float
    Volume: float

    Daily_Return: float
    Close_Lag_1: float
    Close_Lag_5: float
    Return_Lag_1: float

    MA_10: float
    MA_20: float
    MA_50: float

    RSI: float
