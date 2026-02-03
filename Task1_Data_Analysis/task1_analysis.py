import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load CSV file
data = pd.read_csv("data.csv")

print("Dataset:")
print(data)

# Average marks
print("\nAverage Marks")
print("Math:", data["Math"].mean())
print("Science:", data["Science"].mean())
print("English:", data["English"].mean())

# Bar Chart
plt.bar(data["Name"], data["Math"])
plt.title("Math Marks of Students")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# Scatter Plot
plt.scatter(data["Math"], data["Science"])
plt.title("Math vs Science Marks")
plt.xlabel("Math")
plt.ylabel("Science")
plt.show()

# Heatmap
sns.heatmap(data.corr(), annot=True)
plt.title("Correlation Heatmap")
plt.show()
