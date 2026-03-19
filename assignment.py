import numpy as np
import pandas as pd
data={
    'Name':pd.Series([
        'sharmi',
        'antony',
        'reni',
        'shalini',
        'sekar',
        'mariya',
        'jeyanthi'
        ]),
    'age':pd.Series([19,21,23,24,45,40,43]),
    'work':pd.Series(['developer',
                      'doctor',
                      'police',
                      'pilot',
                      'driver',
                      'teacher',
                      'solider',
                      ])
    }
df=pd.DataFrame(data)
print(df)
print(df.sum())
print(df.count())
print(df.mode())
print(df.max())
print(df.min())
print(df.describe())


