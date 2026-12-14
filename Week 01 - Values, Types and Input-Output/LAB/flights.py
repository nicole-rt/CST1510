#%%
import pandas as pd

flights = pd.read_csv("https://vincentarelbundock.github.io/Rdatasets/csv/nycflights13/flights.csv")

#%%
flights.head()


#%%
pd.NA

#%%
flights.dtypes

# %%
#Had a delay of two or more hours.
flights.loc[flights['dep_delay'] >=2]

# %%
# Flew to Houston (“IAH” or “HOU”)
flights
