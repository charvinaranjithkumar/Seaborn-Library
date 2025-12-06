import numpy as np ; np.random.seed(0)
import seaborn as sns; sns.set_theme()
uniform_data = np.random.rand(55,57)
ax=sns.heatmap(uniform_data)