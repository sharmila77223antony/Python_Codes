import pandas as pd
import numpy as np
data=({"A":[14,4,6,6],"B":[3,20,6,41],"C":[20,20,30,4],"D":[2,3,5,12]})
df=pd.DataFrame(data)
print(df.mean())
print(df.median())
print(df.std())
print(df.abs())
print(df.prod())
print(df.cumsum())
print(df.cumprod())
