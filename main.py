import math

import numpy as np

num_steps = 3
num_paths = 10
t = 1
dt = 1/252
r_0_array = num_steps * [num_paths * [5]]
#print(r_0_array[t])
#print(r_0_array[t + 1])
r = np.zeros((num_steps, num_paths))
r[0] = 5
print(r)
#deltaW_t = np.random.normal(0, math.sqrt(dt), size=(num_steps, num_paths))
#print(deltaW_t[t])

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
#           r[t + 1] = r[t] + a(b - r[t])*dt + sigma * detaW[t]
#
#       return r
#
# Apply the future_yields to zero-coupon bond pricing