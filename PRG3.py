import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = {
    'Type': ['Fast','Medium','Slow'],
    'Users': np.random.randint(20,50,3)
}

df = pd.DataFrame(data)

plt.figure(figsize=(6,6))
colors = ['#66bb6a','#ffa726','#ef5350']   # pastel-like colors

plt.pie(df['Users'], labels=df['Type'], autopct='%1.1f%%', colors=colors)

plt.title("Distribution of App Opening Speed", fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig("graph3.png")
plt.show()