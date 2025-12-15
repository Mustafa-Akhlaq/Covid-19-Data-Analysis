import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Loading Files : 

covid_clean = pd.read_csv("covid_19_clean_complete.csv")
full_grouped = pd.read_csv("full_grouped.csv")
day_wise = pd.read_csv("day_wise.csv")
country_latest = pd.read_csv("country_wise_latest.csv")

# Quick check
print(covid_clean.isnull().sum())
print("------------------------------------------------------------------------------------------")
print(full_grouped.isnull().sum())
print("------------------------------------------------------------------------------------------")
print(day_wise.isnull().sum())
print("------------------------------------------------------------------------------------------")
print(country_latest.isnull().sum())




