import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset from CSV file safely
csv_path = "/Users/aaryamanparulekar/Documents/PInnacle/Sem 2/Health_Fitness_Survey_Data.csv"
if not os.path.exists(csv_path):
    raise FileNotFoundError(f"CSV file not found at path: {csv_path}. Please check the file name or location.")

df = pd.read_csv(csv_path)

# Basic info
print("\nData Summary:\n", df.describe(include='all'))

# Question 1: Gender distribution
sns.countplot(data=df, x='Gender')
plt.title("Gender Distribution")
plt.show()

# Question 2: Exercise frequency per week
sns.histplot(df['Exercise Frequency (per week)'], bins=5, kde=True)
plt.title("Exercise Frequency per Week")
plt.xlabel("Days of Exercise")
plt.show()

# Question 3: Water intake
sns.boxplot(data=df, y='Water Intake (liters/day)')
plt.title("Boxplot of Water Intake")
plt.show()

# Question 4: Sleep vs Stress
sns.scatterplot(data=df, x='Sleep Hours', y='Stress Level', hue='Gender')
plt.title("Sleep Hours vs Stress Level")
plt.show()

'''# Question 5: Correlation heatmap
sns.heatmap(df[["Exercise Frequency (per week)", "Water Intake (liters/day)", "Sleep Hours", "Stress Level"]].corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()'''

# Question 6: Fitness app usage
colors = ["#00C49F", "#FFBB28"]
df['Uses Fitness App/Device'].value_counts().plot.pie(autopct='%1.1f%%', colors=colors)
plt.title("Fitness App Usage")
plt.ylabel('')
plt.show()

# Question 7: Diet types
sns.countplot(data=df, x='Diet Plan', palette="pastel")
plt.title("Diet Type Distribution")
plt.xticks(rotation=45)
plt.show()

# Question 8: Sleep Hours by Gender
sns.boxplot(data=df, x='Gender', y='Sleep Hours')
plt.title("Sleep Hours by Gender")
plt.show()

# Question 9: Stress Level by Gender
sns.boxplot(data=df, x='Gender', y='Stress Level')
plt.title("Stress Level by Gender")
plt.show()

# Question 10: Fitness App vs Sleep/Stress
sns.boxplot(data=df, x='Uses Fitness App/Device', y='Sleep Hours')
plt.title("Sleep Hours vs Fitness App Usage")
plt.show()

'''sns.boxplot(data=df, x='Uses Fitness App/Device', y='Stress Level')
plt.title("Stress Level vs Fitness App Usage")
plt.show()'''

'''# Question 11: Pairplot
sns.pairplot(df, hue='Gender', vars=["Exercise Frequency (per week)", "Water Intake (liters/day)", "Sleep Hours", "Stress Level"])
plt.suptitle("Pairwise Analysis", y=1.02)
plt.show()'''

# Question 12: Preferred time for physical activity
sns.countplot(data=df, x='Workout Duration (mins)')
plt.title("Preferred Time for Physical Activity")
plt.xticks(rotation=45)
plt.show()

# Question 13: Awareness of daily health guidelines
sns.countplot(data=df, x='Chronic Conditions')
plt.title("Awareness of Health Guidelines")
plt.show()

# Question 14: Frequency of junk food consumption
sns.countplot(data=df, x='Fruits & Vegetables Frequency')
plt.title("Fruits & Vegetables Consumption Frequency")
plt.xticks(rotation=45)
plt.show()

# Question 15: Perceived energy level
sns.countplot(data=df, x='Physical Activities')
plt.title("Physical Activities")
plt.show()

# Question 16: Mental health rating
sns.boxplot(data=df, y='Biggest Challenge')
plt.title("Mental Health Rating")
plt.show()

# Question 17: Source of health knowledge
sns.countplot(data=df, x='Main Fitness Goal')
plt.title("Main Fitness Goal")
plt.xticks(rotation=45)
plt.show()

# Question 18: BMI Awareness
#df['BMI'].value_counts().plot.pie(autopct='%1.1f%%', colors=["skyblue", "salmon"])
sns.boxplot(data=df,x='BMI')
plt.title("BMI")
plt.ylabel('')
plt.show()

# Question 19: Access to health facilities
sns.countplot(data=df, x='Fitness App/Device')
plt.title("Access to Health Facilities")
plt.xticks(rotation=45)
plt.show()

# Question 20: Academic stress impact on health
sns.violinplot(data=df, x='Gender', y='Stress Level')
plt.title("Academic Stress Impact by Gender")
plt.show()

plt.scatter(data=df,x='Height (cm)',y='Weight (kg)')
plt.ylabel('Weight')
plt.xlabel('Height')
plt.show()

plt.scatter(data=df,x='Meals per Day',y='Workout Duration (mins)')
plt.ylabel('Weight')
plt.xlabel('Height')
plt.show()

pairplot_columns = ["Age Group", "Exercise Frequency (per week)", "Water Intake (liters/day)", "Sleep Hours", "Stress Level", "BMI"]

# Create pairplot with Gender as hue
sns.pairplot(df[pairplot_columns + ['Gender']], hue="Gender", diag_kind="kde")
plt.suptitle("Pairplot of Health and Fitness Data", y=1.02)
plt.show()
