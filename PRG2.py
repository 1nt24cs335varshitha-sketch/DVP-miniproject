import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

data = {
    'Hour': list(range(24)),
    'Usage': np.random.randint(20,80,24)
}

df = pd.DataFrame(data)

plt.figure(figsize=(8,5))
plt.fill_between(df['Hour'], df['Usage'], color='skyblue', alpha=0.6)

plt.title("Peak Social Media Usage Time Throughout the Day", fontsize=14, fontweight='bold')
plt.xlabel("Hour of Day")
plt.ylabel("Usage Level")
plt.grid(True)
plt.tight_layout()
plt.savefig("graph2.png")
plt.show()