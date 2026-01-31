import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/students.csv")

# Calculate average marks
df["Average"] = df[["Maths", "Physics", "Chemistry"]].mean(axis=1)

print("Student Performance:\n")
print(df)

# Pass / Fail analysis
df["Result"] = df["Average"].apply(lambda x: "Pass" if x >= 50 else "Fail")

print("\nPass/Fail Count:")
print(df["Result"].value_counts())

# Subject-wise average
subjects_avg = df[["Maths", "Physics", "Chemistry"]].mean()

# Plot graph
subjects_avg.plot(kind="bar", title="Subject-wise Average Marks")
plt.ylabel("Average Marks")
plt.show()
