import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
from ta.momentum import RSIIndicator

# downloading the data
df = yf.download("AAPL", start = "2018-01-01" )

if(isinstance(df.columns, pd.MultiIndex)):
    df.columns = df.columns.get_level_values(0)
print(df.head())

plt.figure(figsize = (14, 7))
plt.plot(df["Close"])
plt.title("AAPL Closing Price")
plt.xlabel("Date")
plt.ylabel("Price")
plt.show()


# now we mark previous 20 day high as resistance level and if breakout happens so it will break this resistance level
df["20dayhigh"] = df["Close"].rolling(window =  20).max().shift(1)
# we used this shift(1) because we don't want to include the current day's price in the calculation of 20 day high

# plotting the breakout levels
plt.figure(figsize = (14, 7))
plt.plot(df["Close"], label = "Close price")
plt.plot(df["20dayhigh"], label = "20 Day Breakout Level")
plt.legend()
plt.title("Breakout Levels")
plt.show()

# RSI
df["RSI"] = RSIIndicator(df["Close"]).rsi()

# we also want volume confirmation, when the volume is higher than the average volume of the last 20 days, then its a signal
df["AvgVolume"] = df["Volume"].rolling(window = 20).mean()

# now creating buy signal
df["BuySignal"] = ((df["Close"] > df["20dayhigh"]) & (df["Volume"] > df["AvgVolume"]) & (df["RSI"] < 70)).astype(int)
# based on previous 20 day high, volume and rsi confirmations

print(
    df[
        ["Close", "20dayhigh", "RSI", "BuySignal"]
    ].tail(20)
)

# now for closing the trade we are waiting for the price to drop below the 10 moving average
df["MA10"] = df["Close"].rolling(window = 10).mean()

df["Position"] = 0
# writing the position logic
in_position = False
for i in range(len(df)):
    if df["BuySignal"].iloc[i] == 1: #entry condition
        in_position = True 
    elif df["Close"].iloc[i] < df["MA10"].iloc[i]: #exit condition
        in_position = False
    df.loc[df.index[i], "Position"] = int(in_position) #store the position
# working of the strategy
#signal appears -> buy the stock -> hold the position -> now trend weakens then sell the stock

# computing daily returns
df["Returns"] = df["Close"].pct_change()

df["StrategyReturns"] = df["Position"].shift(1) * df["Returns"]
# shift(1) is done taaki signal aane se pehle trade na ho jaaye

df["CumulativeMarket"] = (1 + df["Returns"]).cumprod()
df["CumulativeStrategy"] = (1 + df["StrategyReturns"]).cumprod()

# Sharpe Ratio

sharpe_ratio = (
    df["StrategyReturns"].mean() /
    df["StrategyReturns"].std()
) * (252 ** 0.5)

print("\nSharpe Ratio:", round(sharpe_ratio, 2))
# we have considered risk free rate as 0 for simplicity.
#sharpe ratio < 0  = bad strategy, sharpe ratio  around 1 = decent, sharpe ratio > 2 = good strategy

plt.figure(figsize = (14, 7))
plt.plot(df["CumulativeMarket"], label = "Buy and Hold")
plt.plot(df["CumulativeStrategy"], label = "Breakout Momentum Strategy")
plt.legend()
plt.title("Strategy Performance")
plt.xlabel("Data")
plt.ylabel("Growth")
plt.show()

print(
    "\nNumber of Buy Signals:",
    df["BuySignal"].sum()
)

print(
    "\nDays In Market:",
    df["Position"].sum()
)