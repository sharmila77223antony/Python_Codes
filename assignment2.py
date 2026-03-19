import pandas as pd
import numpy as np
dict={'First Score':[100,90,np.nan,95],
      'second score':[35,49,np.nan,60],
      'Third Score':[29,28,90,np.nan]}
df=pd.DataFrame(dict)
df.fillna(value=0,inplace=True)
print(df)
