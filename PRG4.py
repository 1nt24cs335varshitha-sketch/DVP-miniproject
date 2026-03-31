import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

data = {
    'Switches': np.random.randint(1,50,100)
}

df = pd.DataFrame(data)

plt.figure(figsize=(8,5))
sns.histplot(df['Switches'], bins=10, kde=True, color='teal')

plt.title("Distribution of App Switching Frequency", fontsize=14, fontweight='bold')
plt.xlabel("Switches per Hour")
plt.ylabel("Number of Users")
plt.grid(True)
plt.tight_layout()
plt.savefig("graph4.png")
plt.show()