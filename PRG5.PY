import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

data = {
    'Age': np.random.randint(15,60,50),
    'ScreenTime': np.random.randint(1,10,50)
}

df = pd.DataFrame(data)

plt.figure(figsize=(8,5))
sns.scatterplot(x='Age', y='ScreenTime', data=df, color='purple', s=70)

plt.title("Relationship Between Age and Screen Time", fontsize=14, fontweight='bold')
plt.xlabel("Age")
plt.ylabel("Screen Time (hours)")
plt.grid(True)
plt.tight_layout()
plt.savefig("graph5.png")
plt.show()