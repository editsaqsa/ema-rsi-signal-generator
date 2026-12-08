
import pandas as pd

#sample closing price 
price = [
    100, 102, 101, 104, 106, 105, 108, 110, 109, 112,
    111, 113, 115, 114, 116, 118, 117, 119, 121, 120
]
df = pd.DataFrame({"close": price})

# EMA Exponentiol  Moving Average - period 10
ema_period = 10
df["EMA"] = df["close"].ewm(span=ema_period, adjust=False).mean()
print(df.round(2))


#RSI Relative strength index - period 14
rsi_period = 14
delta = df["close"].diff()

gain = delta.clip(lower=0)
loss = -delta.clip(upper=0)

avg_gain = gain.ewm(alpha=1/rsi_period, min_periods=rsi_period, adjust=False).mean()
avg_loss = loss.ewm(alpha=1/rsi_period, min_periods=rsi_period, adjust=False).mean()
rsi = 100 - (100 / (1 + avg_gain / avg_loss))
df["RSI"] = rsi
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)
def get_signal(row):
    if pd.isna(row["RSI"]):
        return "HOlD"
    if row["close"] > row["EMA"] and row["RSI"] < 70:
        return "BUY"
    elif row["close"] < row["EMA"] or row["RSI"] >= 70:
        return "SELL"
    else:
        return "HOLD"
df["Signal"] = df.apply(get_signal, axis=1)
print(df.round(2))
