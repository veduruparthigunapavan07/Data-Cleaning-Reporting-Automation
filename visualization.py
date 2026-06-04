import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("cleaned_dataset.csv")

df.hist(figsize=(10,6))
plt.tight_layout()

plt.savefig("chart.png")
plt.show()