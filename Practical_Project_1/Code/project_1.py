#step1: Data collection
"""dua vao cac cot trong series-> nam ro duoc thong tin cua tung series do """
#step2: Statistic

from pandas import read_csv
import matplotlib.pyplot as plt
from tabulate import tabulate
import seaborn as sns

data_titanic = read_csv('C:/Learn_AI/Practical_Project_1/DATA/train.csv')
df = data_titanic[['PassengerId', 'Survived', 'Pclass', 'Sex', 'Age','SibSp', 'Parch','Fare']]
df = df.dropna()
# Attribute construction by combining 2 closely related columns into one
df['Family_number'] = df['SibSp'] + df['Parch']
df.drop(['SibSp', 'Parch'], axis=1, inplace=True)
# convert gender to number
df["Sex"] = df["Sex"].replace({'male':1, 'female':0})
print(tabulate(df, headers='keys', tablefmt='psql'))

# Visualization
# sns.histplot(data = df['Fare'], kde= True)
# plt.title('Ticket Fare')
# plt.xlabel('Fare', fontsize = 30)
# plt.ylabel('Count', fontsize = 30)
# plt.show()

#Question for dataset
#Question 1:
# mean_age_customer_for_pclass = df.groupby('Pclass')['Age'].mean()
# print(mean_age_customer_for_pclass)

#Question 2:
# # 1. Lọc dữ liệu: Hạng nhất VÀ Nữ (Sex đã được đổi thành 0)
# data_female_first_class = df[(df['Pclass'] == 1) & (df['Sex'] == 0)]
#
# # 2. Đếm số lượng bằng len() - Trả về một con số duy nhất
# total_female_1st = len(data_female_first_class)
#
# # 3. In ra kết quả sạch sẽ
# print(f"The first class has {total_female_1st} female passengers.")

# data_female_first_class = df[((df['Sex'] == 0) & df['Pclass'] == 1)]
# print(len(data_female_first_class))

