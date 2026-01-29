from pandas import read_csv
import matplotlib.pyplot as plt
from tabulate import tabulate
import seaborn as sns
import pandas
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


data_diabetes = read_csv('C:/Learn_AI/diabetes_project/data/diabetes.csv', header = 0)
# print(tabulate(data_diabetes, headers='keys', tablefmt='psql'))
data_diabetes.dropna(inplace=True)
# print(tabulate(data_diabetes, headers='keys', tablefmt='psql'))
# Data visualization
# sns.histplot(data_diabetes['Age'], kde=True)
# plt.show()

#Question
# Question 1:
# data_outcome = data_diabetes[data_diabetes['Outcome'] == 1]
# data_mean_age_in_diabetes = data_outcome['Age'].mean()
# print(data_mean_age_in_diabetes)

# Question 2:
# #create list BMI
# BMI_group = [0,18.5, 25, 30,35,40, 70]
# #pandas.cut (...bin = ...., right =...)
# """
# trong do : bin = BMI_group : dung danh sach cac vach o tren de chia bang
# right = False : nghia la lay khoang gia tri ben trai nhung khong lay gia tri ben phai, VD: [18.5, 25)
# pandas.crosstab(..., normalize = 'index')*100:
# crosstab: tao bang cheo, trong do hang la BMI_group, cot la Outcome
# normalize = 'index': thay vi dem so nguoi , no se tinh toan phan tram theo tung hang,no se traloi cho cau hoi trong 100 nguoi se co bao nhieu % bi tieu duong
# """
# data_diabetes['BMI_groups'] = pandas.cut(data_diabetes['BMI'], bins = BMI_group, right = True)
# df2 = pandas.crosstab(data_diabetes['BMI_groups'], data_diabetes['Outcome'],normalize='index')*100
#
# print(df2)

"""
feature variables: la cac cot thong so , cung cap thong tin ( se duoc dung de train, test mo hinh )
target variables : la cot can huong toi ( dap an , dung de check xem prediction cua model co dung hay khong)

"""


x_train = data_diabetes[['Pregnancies','Glucose','BloodPressure','SkinThickness','Insulin','BMI','DiabetesPedigreeFunction','Age']][:int(0.9*len(data_diabetes))]
y_train = data_diabetes['Outcome'][:int(0.9*len(data_diabetes))]

x_test = data_diabetes[['Pregnancies','Glucose','BloodPressure','SkinThickness','Insulin','BMI','DiabetesPedigreeFunction','Age']][int(0.9*len(data_diabetes)):]
y_test = data_diabetes['Outcome'][int(0.9*len(data_diabetes)):]

scaler = StandardScaler()
x_train = scaler.fit_transform(x_train)
x_test = scaler.transform(x_test)

from sklearn.linear_model import LinearRegression
