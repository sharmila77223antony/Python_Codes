import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
data=pd.read_csv("D:\A.sharmila\dataset\SNAP_history_1969_2019.csv")
sns.scatterplot(x='Fiscal Year',y='Average Participation',data=data,hue='Other Costs')
plt.show()
