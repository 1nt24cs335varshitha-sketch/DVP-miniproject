import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

time = list(range(10))
battery = [100]

for i in range(1,10):
    battery.append(battery[-1] - np.random.randint(5,15))

data = {
    'Time': time,
    'Battery': battery
}

df = pd.DataFrame(data)

plt.figure(figsize=(8,5))
sns.lineplot(x='Time', y='Battery', data=df, color='red', marker='o')

plt.title("Battery Drain Pattern During Social Media Usage", fontsize=14, fontweight='bold')
plt.xlabel("Time (hours)")
plt.ylabel("Battery (%)")
plt.grid(True)
plt.tight_layout()
plt.savefig("graph6.png")
plt.show()