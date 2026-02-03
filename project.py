import pandas as pd
import matplotlib.pyplot as plt


# Load student performance dataset
data = pd.read_csv("student_data.csv")


# Display basic information
print(data.head())
print(data.columns) # print(data.shape)

# Progress Comparision(G1,G2,G3)
print("Average of G1:",data["G1"].mean())
print("Average of G2:",data["G2"].mean())
print("Average of G3:",data["G3"].mean())


# Analyze final gardes(G3)
print("Average Final Score (G3):", data["G3"].mean())
print("Highest Final Score (G3):", data["G3"].max())
print("Lowest Final Score (G3):", data["G3"].min())

# pass&fail count (only no of row , not column)
pass_count=data[data["G3"]>=10].shape[0]
fail_count=data[data["G3"]<10].shape[0]
print("pass_count:",pass_count)
print("fail_count:",fail_count)

# Graph
data["G3"].hist()
plt.title("Distribution of Final Grades (G3)")
plt.xlabel("Final Grade")
plt.ylabel("Number of Students")
plt.show()