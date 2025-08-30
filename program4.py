import pandas as pd
import numpy as np

data = {
    "A": [1, 2, np.nan, 4, 5],
    "B": [np.nan, 2, 3, np.nan, 5],
    "C": [7, np.nan, np.nan, 10, 11],
    "D": [np.nan, np.nan, 3, 4, 5]
}
df = pd.DataFrame(data)
print("Original DataFrame with NaN:\n", df)

df_filled = df.fillna(df.mean(numeric_only=True))
print("\nAfter filling NaN with column mean:\n", df_filled)


df_cleaned = df.dropna(thresh=df.shape[1]-2)  
print("\nAfter dropping rows with >2 NaN:\n", df_cleaned)
