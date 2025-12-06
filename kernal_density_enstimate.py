import pandas as pd 
from matplotlib import pyplot as plt
import seaborn as sb
df=sb.load_dataset("iris")
sb.distplot(df['petal_length'],hist=False)
plt.show()