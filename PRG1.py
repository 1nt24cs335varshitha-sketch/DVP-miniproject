import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

data = {
    'Category': ['Entertainment','Education','Messaging','News','Gaming'],
    'Usage': np.random.randint(40,100,5)
}

df = pd.DataFrame(data)

plt.figure(figsize=(8,5))
sns.barplot(x='Category', y='Usage', data=df, palette='viridis')

plt.title("Social Media Category Usage Analysis", fontsize=14, fontweight='bold')
plt.xlabel("Category")
plt.ylabel("Usage (minutes)")
plt.tight_layout()
plt.savefig("graph1.png")
plt.show()