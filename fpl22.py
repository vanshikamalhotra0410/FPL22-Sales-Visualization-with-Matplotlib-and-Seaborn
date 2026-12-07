import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())

labels = []
sales = []

for i in range(n):
    label, value = input().split()
    labels.append(label)
    sales.append(float(value))

df = pd.DataFrame({
    "Label": labels,
    "Sales": sales
})

# Matplotlib line chart
plt.figure()
plt.plot(df["Label"], df["Sales"], marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.savefig("sales_line.png")
plt.close()

# Seaborn bar chart
plt.figure()
sns.barplot(x=range(n), y=df["Sales"], order=range(n))
plt.xticks(range(n), df["Label"])
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.savefig("sales_bar.png")
plt.close()

total = df["Sales"].sum()
highest_index = df["Sales"].idxmax()
highest_label = df.loc[highest_index, "Label"]
highest_value = df.loc[highest_index, "Sales"]

print("Total Sales: {:.2f}".format(total))
print("Highest Sales: {} {:.2f}".format(
    highest_label, highest_value
))