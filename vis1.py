import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
data=pd.read_csv("D:\A.sharmila\dataset\SNAP_history_1969_2019.csv")
sns.scatterplot(x="Fiscal Year",y="Average Participation",data=data)
plt.show()

