import math
import numpy as np
import yfinance as yf
from datetime import date, timedelta
import pandas as pd

def get_data():
    interest_rate_name = "^IRX" #Will use the 3-month rates. ^IRX for US T-Bills.
    ticker_object = yf.Ticker(interest_rate_name)

    historical_data = ticker_object.history(period = "3y", interval = "1d")
    historical_data = historical_data['Close']
    historical_data = historical_data / 100

    r_0 = ticker_object.history(start = date.today()) #Yield rate of today.
    while r_0.empty: #If there is no data today, get the most recent data that exists.
        delta = 1
        r_0 = ticker_object.history(start = date.today() - timedelta(days = delta))
        delta += 1
    r_0 = r_0['Close']
    r_0 = r_0 / 100

    return r_0, historical_data

if __name__ == '__main__':
    dt = 1 / 252 #Small change in time. In this case, it is 1/252 of a trading year, which is one trading day.
    num_steps = 252 #Number of steps (in days) we are modeling into the future. 252 days = 1 trading year. Make it configurable.
    num_paths = 10000 #Number of different simultaneous potential paths modeled. Make it configurable.
    yield_today, historical_yield_data = get_data()
    print(yield_today)
    print(historical_yield_data)


# TODO:
# Rename repo to Vasicek
# Assume market price of risk lambda = 0; P = Q
# Understand the goal: predicting future interest rates for zero coupon bond,Bond Option, and Swaption, valuations and interest rate futures.
# High level application functionality:
#       Get the required variables from an online source, and understand how far back should the model look for the variables. Use daily yields.
#       Input the required future timeframe for modelling
#       Model the interest rates
#       Apply the interest rate model to the asset to get a fair price
#
# Application Vasicek calculation:
#       get_data() - Get short term yields with yfinance
#       dt = 1/252
#       yields_series = historical data series
#       r_0 = download today's rate
#       r_0 = r_0 / 100
#       yields_series = yields_series / 100
#       return r_0, yields_series,dt
#
#       regress_yields(r_series, dt)
#       y = r_series[t] - r_series[t-1]
#       x = r_series[t-1]
#       a = -beta/dt
#       b = -intercept/beta
#       sigma = SE/sqrt(dt)
#       return a, b, sigma
#
#       get_future_yields(r_0, dt, a, b, sigma, num_steps, num_paths)
#           deltaW = np.random.normal(0, math.sqrt(dt), size=(num_steps, num_paths))
#           r = np.zeros((num_steps + 1, num_paths))
#           r[0] = r_0
#       for (t in range(num_steps)):
#           r[t + 1] = r[t] + a(b - r[t])*dt + sigma * deltaW[t]
#
#       return r
#
# Apply the future_yields to zero-coupon bond pricing

# TODO:
# # Rename repo to Vasicek
# # Assume market price of risk lambda = 0; P = Q
# # Understand the goal: predicting future interest rates for zero coupon bond,Bond Option, and Swaption, valuations and interest rate futures.
# # High level application functionality:
# #       Get the required variables from an online source, and understand how far back should the model look for the variables. Use daily yields.
# #       Input the required future timeframe for modelling
# #       Model the interest rates
# #       Apply the interest rate model to the asset to get a fair price
# #