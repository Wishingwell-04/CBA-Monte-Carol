#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun May 11 22:46:35 2025

@author: ling
"""

import pandas as pd
import numpy as np

coeff_df = pd.read_excel("/Users/ling/Desktop/CBA DPP models.xlsx", sheet_name="Python_Model_Coefficients", index_col=0)
macro_df = pd.read_excel("/Users/ling/Desktop/CBA DPP models.xlsx", sheet_name="Python_Macro_Scenario_Input", index_col=0)

n_simulations = 1000

simulated_params = {
    var: np.random.normal(loc=macro_df.loc[var, "Mean (μ)"], scale=macro_df.loc[var, "STDEV.S(σ)"], size=1000)
    for var in ["Interest Rate (r)", "Inflation Rate (π)", "Real GDP Growth Rate (g)", "Unemployment Rate (u)"]
}

results = {}

for sub_div in coeff_df.index:
    α = coeff_df.loc[sub_div, 'α']
    β_r = coeff_df.loc[sub_div, 'β_r']
    β_π = coeff_df.loc[sub_div, 'β_π']
    β_g = coeff_df.loc[sub_div, 'β_g']
    β_u = coeff_df.loc[sub_div, 'β_u']
    
    roa_simulated = (
        α +
        β_r * simulated_params["Interest Rate (r)"] +
        β_π * simulated_params["Inflation Rate (π)"] +
        β_g * simulated_params["Real GDP Growth Rate (g)"] +
        β_u * simulated_params["Unemployment Rate (u)"]
    )
    
    results[sub_div] = roa_simulated

roa_df = pd.DataFrame(results)
print(roa_df.head())
roa_df.to_excel("/Users/ling/Desktop/Simulated_subROA.xlsx", index=False)

summary = roa_df.describe(percentiles=[0.05, 0.25, 0.5, 0.75, 0.95]).T
print(summary[["mean", "std", "5%", "25%", "50%", "75%", "95%"]])
summary.to_excel("/Users/ling/Desktop/subROA_Summary_Stats.xlsx")

#Gaussian Copula add on
residual_df = pd.read_excel("User/ling/Desktop/CBA DPP models.xlsx", sheer_name = "Python_residuals", index_cole=0)

n_simulations = 1000

simulated_params = {
    }


import matplotlib.pyplot as plt
import seaborn as sns

sns.histplot(roa_df["Home loans"], kde=True)
plt.title("Simulated subROA Distribution - Home loans")
plt.xlabel("subROA")
plt.ylabel("Frequency")
plt.show()

sns.histplot(roa_df["Consumer finance & other"], kde=True)
plt.title("Simulated subROA Distribution - Consumer finance & other")
plt.xlabel("subROA")
plt.ylabel("Frequency")
plt.show()

sns.histplot(roa_df["Business products"], kde=True)
plt.title("Simulated subROA Distribution - Business products")
plt.xlabel("subROA")
plt.ylabel("Frequency")
plt.show()

sns.histplot(roa_df["Retail products"], kde=True)
plt.title("Simulated subROA Distribution - Retail products")
plt.xlabel("subROA")
plt.ylabel("Frequency")
plt.show()

sns.histplot(roa_df["Equities and margin lending"], kde=True)
plt.title("Simulated subROA Distribution - Equities and margin lending")
plt.xlabel("subROA")
plt.ylabel("Frequency")
plt.show()

sns.histplot(roa_df["Institutional products"], kde=True)
plt.title("Simulated subROA Distribution - Institutional products")
plt.xlabel("subROA")
plt.ylabel("Frequency")
plt.show()

sns.histplot(roa_df["Asset leasing"], kde=True)
plt.title("Simulated subROA Distribution - Asset leasing")
plt.xlabel("subROA")
plt.ylabel("Frequency")
plt.show()

sns.histplot(roa_df["Markets (excluding derivative valuation adjustments)"], kde=True)
plt.title("Simulated subROA Distribution - Markets (excluding derivative valuation adjustments)")
plt.xlabel("subROA")
plt.ylabel("Frequency")
plt.show()