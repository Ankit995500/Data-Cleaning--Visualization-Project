import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv('student_data.csv')
df['StudyHours'].fillna(df['StudyHours'].mean(), inplace=True)
df['Marks'].fillna(df['Marks'].mean(), inplace=True)
df.drop_duplicates(inplace=True)
sns.histplot(df['Marks'])
plt.show()
