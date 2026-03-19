import pandas as pd
import matplotlib.pyplot as plt
data=pd.read_csv("D:\A.sharmila\dataset\SNAP_history_1969_2019.csv")
plt.hist(data['Fiscal Year'])
plt.title("Histrogram")
plt.show()
