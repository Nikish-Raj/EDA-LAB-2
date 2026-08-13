import pandas as pd
import numpy as np
import matplotlib as plt
df = pd.read_csv("Electrical data/Diode_IV_Temperature.csv")

print("columns")
print(df.columns)

print("\nshape")
print(df.shape)

print("\ndescribe")
print(df.describe)

