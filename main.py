import ta
import yfinance as yf
import pandas as pd
import math
import numpy as np
import matplotlib.pyplot as plt
from func import *
    #getting a ticker
ticker = get_tct()

while True:
    data = get_data(ticker)
    ema = EMA(data)
    macd = MACD(data)
    final_data = get_fdata(data, ema, macd)

    last = final_data.iloc[-1]
    price = last['Price']
    ema_val = last['EMA']
    macd_fast = last['fast']
    macd_sig = last['signal']
    hist = last['Hystogram']

    trend = "выше EMA 200 → бычий тренд 📈" if price > ema_val else "ниже EMA 200 → медвежий тренд 📉"
    momentum = "растущий моментум ↑" if hist > 0 else "падающий моментум ↓"

    if price > ema_val and hist > 0:
        signal = "🟢 BUY"
    elif price < ema_val and hist < 0:
        signal = "🔴 SELL"
    else:
        signal = "🟡 HOLD"

    print(f"\n{'='*40}")
    print(f"  {ticker.replace('-USD','')} / USD")
    print(f"{'='*40}")
    print(f"  Цена:      ${price:,.2f}")
    print(f"  EMA 200:   ${ema_val:,.2f}  ({trend})")
    print(f"  MACD:      {macd_fast:.2f}  ({momentum})")
    print(f"  Сигнал:    {signal}")
    print(f"{'='*40}")
    print("  [Ctrl+C для выхода]")
    break
