"""BTVD cho tuan 1: bao gom vong lap, ham, dieu kien"""
from itertools import count

from sklearn.externals.array_api_extra import nunique

# from operator import index
# from zipfile import stringEndArchive64Locator

# Exercise 1: Print first 10 natural numbers using while loop
# n = int(input("Enter a number: "))
# dung for
# for i in range(1, n+1):
#     print(i)

# dung while
# i = 1
# while n > 0 and i < n:
#     print(i)
#     i += 1

# Exercise 2: Print the following pattern
# n = int(input("Enter a num: "))
# for i in range(0, n+1, 1):
#     for j in range(1, i+1):
#         print(j, end='')
#     print("")
#

# Exercise 3: Calculate sum of all numbers from 1 to a given number
# n = int(input("Enter a number: "))
# sum = 0
# for i in range(1, n+1, 1):
#     sum += i
# print(sum)

# Exercise 4: Print multiplication table of a given number
# i = 2
# num = int(input("Enter a number: "))
# multiplication = 0
# for number in range(1, num+1):
#     multiplication = number * i
#     number += 1
#     print(multiplication)

# cach ngan hon
# n = 2
# for i in range(1, 11, 1):
#     s = n * i
#     print(s)

# Exercise 5: Display numbers from a list using a loop
# data = [12, 75, 150, 180, 145, 525, 50]
# for i in data:
#     if i % 5 == 0:
#         if i > 150:
#             continue
#         elif i > 500:
#             break
#         print(i)

# cach khac
# data = [12, 75, 150, 180, 145, 525, 50]
# for i in data:
#     if i > 500:
#         break
#     elif i > 150:
#         continue
#     if i % 5 == 0:
#             print(i)

# Exercise 6: Count the total number of digits in a number
# num = input("Enter a num: ")
# while len(num) > 0:
#     print(len(num))
#     break

#cach khac:
# num = 789564
# count = 0
# while num != 0:
#     num = num // 10
#     count += 1
# print(count)

# Exercise 7: Print the following pattern
# n = 5
# k = 5
# for i in range(0,n+1):
#     for j in range(k-i,0,-1):
#         print(j,end=' ')
#     print()

# ở đây thì cài vào hai biến là n và k và cho giá trị = 5, đầu tiền sẽ cho chạy vòng lặp i trong dãy n , sau đó cho chạy vòng lặp j trong  k - i

# Exercise 8: Print list in reverse order using a loop
# list1 = [10, 20, 30, 40, 50]
# # cach 1
# # new_list = reversed(list1)
# # for i in new_list:
# #     print(i)
#
# # cach 2
# size = len(list1) - 1
# for i in range(size , -1, -1):
#     print(list1[i])


# Exercise 9: Display numbers from -10 to -1 using for loop
# n = -10
# for i in range(n , 0):
#     print(i)

# Exercise 10: Display a message “Done” after the successful execution of the for loop
# for i in range(5):
#     print(i)
# print("Done!")

# Exercise 11: Print all prime numbers within a range
# from math import sqrt
# n = int(input("Enter a number")
#         )
# for i in range(25, n+1):
#     for j in range(2, int(sqrt(i)) + 1):
#         if i % j == 0:
#             print(i, "is not a prime")
#             break
#     else:
#         print(i, "is a prime")
#


# Exercise 12: Display Fibonacci series up to 10 terms
# n = int(input("Enter a num: "))
# n0 = 1
# n1 = 1
# print(n0)
# print(n1)
# for _ in range(n+1):
#     new_n = n0 + n1
#     n0 = n1
#     n1 = new_n
#
#     print(new_n)

# Exercise 13: Find the factorial of a given number
# n = int(input("enter a number: "))
# sum = 1
# for i in range(1, n+1):
#     sum *= i
# print(sum)

# Exercise 14: Reverse a integer number
# num = 76542
# reverse_number = 0
# print("Given Number ", num)
# while num > 0:
#     reminder = num % 10
#     reverse_number = (reverse_number * 10) + reminder
#     num = num // 10
# print("Revere Number ", reverse_number)

# Exercise 15: Print elements from a given list present at odd index positions
# my_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# my_list_long = len(my_list)
# for i in range(my_list_long):
#     if i % 2 != 0:
#         print(my_list[i])
#     else:
#         continue


# Exercise 16: Calculate the cube of all numbers from 1 to a given number
# input_number = 6
# for i in range(1, input_number + 1):
#     z = i**3
#     print("Current number is ", i, "Cube of number: ", z)


# Exercise 17: Find the sum of a series of a number up to n terms
# number_of_terms =5
# number = 2
# s = 0
# while number_of_terms > 0 :
#     s += number
#     new_num = number * 10
#     number = new_num + 2
#     number_of_terms -= 1
# print(s)

# Exercise 18: Print the following pattern
# n = '*'
# number_of_terms = 5
# num = []
# while number_of_terms > 0:
#     num += n
#     n = n
#     number_of_terms -= 1
#     print(num)

# rows = 5
# for i in range(0, rows):
#     for j in range(0, i + 1):
#         print("*", end=' ')1
#     print("\r")
#
# for i in range(rows, 0, -1):
#     for j in range(0, i - 1):
#         print("*", end=' ')
#     print("\r")

# Exercise 19: Print Full Multiplication Table
# rows = 10
# column = 10
#
# for i in range(1, rows + 1):
#     print("multiplication table of:", i)
#     for j in range(1, column + 1):
#         print(f" {i * j}", end='' )
#     print("\r")

# # Full multiplication table from 1 to 10
# for i in range(1, 11):
#   print('multiplication table of:', i)
#   for j in range(1, 11):
#     print(f" {i * j}", end="")
#   print() # Move to the next line after each row

# Exercise 20: Print the alternate numbers pattern
# def print_alternate_pattern(rows):
#     num = 1
#     for i in range(1, rows + 1):
#         if i % 2 != 0: # Odd row: increasing order
#             for x in range(num, num + i):
#               print(x, end=' ')
#             print() # to diaply next row of number on new line
#         else: # Even row: decreasing order
#             for y in range(num + i - 1, num - 1, -1):
#               print(y, end=' ')
#             print() # # to diaply next row of number on new line
#         num += i
#
# # Call the function to print the pattern with a specified number of rows
# print_alternate_pattern(5)


# Exercise 21: Flatten a nested list using loops
# nested_list = [1, [2, 3], [4, 5, 6], 7, [8, 9]]
# flattened = flatten_list(nested_list)
# print("Flattened list:", flattened)

# BT ve string
"""
Viet 1 ham nhan 2 tham so dau vao 
1. 1 chuoi ki tu bat ky
2. 1 so tu nhien k bat ky
loai bo phan thu thu k khoi chuoi va tra ve chuoi ket qua 
"""

# string = "Today is a beautiful day !"
# k = 5
#
# def remove_element(string, k):
#     new_string = string[:k] + string[k+1:]
#     return new_string
# print(remove_element(string, k))
#

# BT2
"""
Viet 1 ham nhan tham so dau vao la 1 chuoi ky tu bat ky
dem va tra ve so luong nguyen am trong chuoi do 
"""


# string = "Today is a beautiful day !"
#
# def count_vowels(string):
#     dictionary = ["u", "e", "o", "a", "i"]
#     count = 0
#     for i in string:
#         if i in dictionary:
#             count += 1
#     return count
# print(count_vowels(string))

# BT3:
"""
Yeu cau nguoi dung nhap vao  2 chuoi ki tu bat ky . Kiem tra xem chung
co phai anagrams(phep dao chu) cua nhau khong.
dinh nghia anagram: 2 tu la anagram cua nhau neu ta co the thu duoc tu nay bang cach doi vi tri cac ki tu cua tu kia
cac vi du:
New York Times -> Monkeys write

"""
#cach1: Tuy nhien thay chua toi uu code
# str1 = "house"
# str2 = "found"
#
# def are_anagram(str1, str2):
#     if (len(str1) != len(str2)):
#         exit()
#     else:
#         dict1 = {}
#         for i in str1:
#             if i in dict1.keys():
#                 dict1[i] += 1
#             if i not in dict1.keys():
#                 dict1[i] = 1
#         dict2 = {}
#         for i in str2:
#             if i in dict2.keys():
#                 dict2[i] += 1
#             if i not in dict2.keys():
#                 dict2[i] = 1
#
#         if dict1 == dict2:
#             print("It is a anagram!")
#         else:
#             print("It is not a anagram")
#         return  dict1, dict2
#
# print(are_anagram(str1, str2))



### nhap tu ban phim 3 so nguyen, so dau tien so tien gui (don vi: trieu VND), so thu hai la lai suat (theo nam), so thu 3 la  ky han gui (tinh theo nam)
## output : cuoi ky han se co bao nhieu tien
# bank_deposit = float(input("Enter money: "))
# interest_rate = float(input("Enter interest rate: "))
# limited = float(input("Enter limited money: "))
#
# amount_of_money_received = bank_deposit*(1  + interest_rate/100)**(limited*12)
# print("Amount of money received in {} years is: {} VND".format(limited, amount_of_money_received))



# income_before_tax = float(input("Enter income_before_tax: "))
# age = int(input("Enter age: "))
# marital_status = input("Enter marital_status (1: Single, 2: Married, 3: Single mom/ Single dad):  ")
# many_children = int(input("Enter many_children: "))
# tax = 0
#
# #a,
# # if marital_status == "1":
# #     tax += 5
# #
# # elif marital_status == "2":
# #     tax += 3
# # elif marital_status == "3":
# #     tax += 2
#
# #b,
# # if many_children == 1:
# #     tax -= 3
# # if many_children == 2:
# #     tax -= 5
# # if many_children >= 3:
# #     tax -= 5
# #     tax = tax - (many_children - 2)*1
# # income_after_tax = income_before_tax - (income_before_tax * (tax/100))
# # print('Income after tax: {}'.format(income_after_tax))
#
#
# #c,
# # if income_before_tax <= 10:
# #     tax = 0
# # if income_before_tax > 10 and income_before_tax < 20:
# #     tax += 10
# # if income_before_tax >= 20:
# #     tax_add = 0.1*(income_before_tax-20)
# #     if tax_add <= 5:
# #         tax = tax_add + 10
# #     else:
# #         tax = 15
# # income_after_tax = income_before_tax - ((income_before_tax -10) * (tax/100))
# # print('Income after tax: {}'.format(income_after_tax))
#
#
#
# #d,
# # if age >= 18 and age <= 30:
# #     tax += 6
# # elif age >= 31 and age <= 45:
# #     tax += 9
# # elif age > 45 and age < 60:
# #     tax += 9 - (age - 45)*0.1
# # elif age > 60:
# #     tax += 4
# # income_after_tax = income_before_tax - (income_before_tax * (tax/100))
# # print('Income after tax: {}'.format(income_after_tax))
#




from pandas import read_csv

with open(file='Bank Customer Churn Prediction.csv', mode='r') as csv_file:
    data_customer = csv_file.readlines()

#task1

new_data_customer = [s.split(',') for s in data_customer]
# new_data_customer_sort = sorted(new_data_customer, key=lambda x: x[1], reverse=True)
# for sample in new_data_customer_sort[1:21]:
#     print(sample)

#task2
# new_data_customer_sorted = sorted(new_data_customer, key=lambda x: x[6], reverse=True)
# for sample in new_data_customer_sorted[1:21]:
#     print(sample)


#task3
# france_sum = 0
# len_france = 0
# ger_sum= 0
# len_ger = 0
# spain_sum=0
# len_spain = 0
# for sample in new_data_customer:
#     if "France" in sample[2]:
#         len_france += 1
#         france_sum += int(sample[1])
#     elif "Germany" in sample[2]:
#         len_ger += 1
#         ger_sum += int(sample[1])
#     elif "Spain" in sample[2]:
#         len_spain += 1
#         spain_sum += int(sample[1])
#
# mean_france = france_sum / len_france
# mean_ger = ger_sum / len_ger
# mean_spain = spain_sum / len_spain
# if mean_france > mean_ger and mean_france > mean_spain:
#     print("France has credit score highest in the world! {}".format(len_france))
# elif mean_ger > mean_france and mean_ger > mean_spain:
#     print("Germany has credit score highest in the world! {}".format(len_ger))
# elif mean_spain > mean_france and mean_spain > mean_ger:
#     print("Spain has credit score highest in the world! {}".format(len_spain))

#task4
# new_data_customer_sort = new_data_customer[1:]
# new_data_customer_sort_1st = sorted(new_data_customer_sort, key=lambda x: (x[1], float(x[10])), reverse=True)
# for sample in new_data_customer_sort_1st[1:100]:
#     print(sample)

#task5
# sum_churn_0 = 0
# len_churn_0 = 0
# sum_churn_1 = 0
# len_churn_1 = 0
# for sample in new_data_customer[1:]:
#     if "0" in sample[11]:
#         sum_churn_0 += float(sample[10])
#         len_churn_0 += 1
#     elif "1" in sample[11]:
#         sum_churn_1 += float(sample[10])
#         len_churn_1 += 1
#
# mean_churn_0 = sum_churn_0 / len_churn_0
# mean_churn_1 = sum_churn_1 / len_churn_1
# if mean_churn_0 < mean_churn_1:
#     print("Mean salary's customer used higher than mean salary's customer using")
# else:
#     print("Mean salary's customer used lower than mean salary's customer using")

# #task6: category
# churn_31_to_40 = 0
# len_churn_31_to_40 =0
# churn_41_to_50 = 0
# len_churn_41_to_50 =0
# churn_51_to_60 = 0
# len_churn_51_to_60 =0
# for sample in new_data_customer[1:]:
#     if 31<= int(sample[4]) <= 40:
#         len_churn_31_to_40 += 1
#         if "1" in sample[11]:
#             churn_31_to_40 += 1
#
#     elif 41<= int(sample[4]) <= 50:
#         len_churn_41_to_50 += 1
#         if "1" in sample[11]:
#             churn_41_to_50 += 1
#
#     elif 51<= int(sample[4]) <= 60:
#         len_churn_51_to_60 += 1
#         if "1" in sample[11]:
#             churn_51_to_60 += 1
#
#
# rate_31_to_40 = (churn_31_to_40/len_churn_31_to_40)*100
# rate_41_to_50 = (churn_41_to_50/len_churn_41_to_50)*100
# rate_51_to_60 = (churn_51_to_60/len_churn_51_to_60)*100
#
# if rate_31_to_40 > rate_41_to_50 and rate_31_to_40 > rate_51_to_60:
#     print("Age from 31 to 40 is highest {}".format(rate_31_to_40))
# elif rate_41_to_50 > rate_31_to_40 and rate_41_to_50 > rate_51_to_60:
#     print("Age from 41 to 50 is highest {}".format(rate_41_to_50))
# elif rate_51_to_60 > rate_31_to_40 and rate_51_to_60 > rate_41_to_50:
#     print("Age from 51 to 60 is highest {}".format(rate_51_to_60))


#task7: regressionfor
# ds_tuoi_da_set =[]
# ds = []
#
# for line in new_data_customer[1:]:
#     dotuoi = int(line[4])
#
#     if (ds_tuoi_da_set.count(dotuoi) == 1):
#         continue
#     ds.append({
#         "do_tuoi": dotuoi,
#         "so_luong": 0,
#         "churn": 0,
#         "ti_le": 0
#     })
#     for line2 in new_data_customer[1:]:
#         do_tuoi = int(line2[4])
#         churn = int(line2[11])
#
#         if (dotuoi == do_tuoi):
#             ds[len(ds) - 1]['so_luong'] += 1
#             if churn == 1:
#                 ds[len(ds) - 1]['churn'] += 1
#     ds_tuoi_da_set.append(dotuoi)
#
# for list in ds[1:]:
#     so_luong = float(list['so_luong'])
#     churn = float(list['churn'])
#     if (so_luong !=0 and churn != 0):
#         list['ti_le'] = (churn/so_luong) * 100
#
# xac_suat_max = 0
# for list in ds[1:]:
#     dotuoi = list["do_tuoi"]
#     xac_suat = list["ti_le"]
#     if xac_suat > xac_suat_max:
#         do_tuoi_co_xac_suat_churn_1_cao = dotuoi
#         xac_suat_max = xac_suat
#
# print("Do tuoi co xac suat churn 1 cao nhat {}".format(do_tuoi_co_xac_suat_churn_1_cao))


#Bai moi - su dung pandas va numpy
import pandas as pd
import numpy as np

#read csv
data = pd.read_csv('List of world cities by population density.csv')

# task1
# #values in population (is string) column has ',' -> change',' to ''
# data['Population'] = data['Population'].str.replace(',', '')
# #converse population's values from string to int
# data['Population'] = data['Population'].astype('int')
# #sort values in population column by ascending = False
# data_sorted = data.sort_values(by=['Population'], ascending=False)
# print(data_sorted[1:10])

# task2
###step 1: tao set de dua ra gia tri duy nhat, khong lap lai
# set_country = set(data['Country'])
### tao vong lap dua sample di qua tung phan tu trong set_country
# for sample in set_country:
    ### kiem tra: neu data['Country'] == sammple thi se hien thi toan bo hang cua sample do ra
    ### tao dataframe cho toan bo du lieu do
    ### sau do se lay series city tu data frame do ra, tuy nhien phai cai thanh set de tranh du lieu trung nhau
    ### sau do kiem tra len() xem do dai la bao nhieu neu lon hon hoac bang 3 thi in ra man hinh
#     if len(set(data[data['Country'] == sample]['City'])) >= 3 :
#         print(sample)


### cach 2: using groupby and nunique()
# print("Cách tiếp cận hiệu quả:")
# result = data.groupby('Country')['City'].nunique()
# for country, count in result[result >= 3].items():
#     print(f"  {country}: {count} thành phố")

### how to print row in pandas
## cach 1: using iloc[]
## cach 2: using loc[]
## cach 3: using tail()


# task 3
### cach 1: dau tien se groupby toan bo cac country lai sau do se lay ra series City (nunique(): dem so luong cac gia tri khac nhau / tranh trung lap ), sau khi lay ra series City chung ta se di dem cac gia tri trong cot city do va de
### tranh trung lap gia tri , chung ta se dung nunique(), sau khi dem xong thi chung ta se sort_values voi ascending = False, sau do in ra 5 thanh pho dau tien voi head(5)
# result = data.groupby('Country')['City'].nunique().sort_values(ascending=False).head(5)
# print(result)

### cach 2:
# result = data.groupby('Country')['City'].nunique()
# result_sorted = result.sort_values(ascending=False)
# result_top_5 = result_sorted[:5]
# print(result_top_5)

# task 4
# data['Population'] = data['Population'].str.replace(',', '')
# data['Population'] = data['Population'].astype('int')
# population_sorted = data.sort_values('Population', ascending=False)['City']
#
# data['Area (km2)'] = data['Area (km2)'].astype('float')
# area_sorted = data.sort_values('Area (km2)', ascending=False)['City']
#
#
# new_df = []
# for pop in population_sorted[:20]:
#     for area in area_sorted[:20]:
#         if (pop == area):
#             new_df.append([pop])
#
# print(new_df)


#task 5:
### cach 1
# data['Population'] = data['Population'].str.replace(',','')
# data['Population'] = data['Population'].astype(int)
#
# data['Area (/km2)'] = data['Area (/km2)'].astype(float)
#
# data_groupby_population_and_area = data.groupby('Country')[['Population', 'Area (/km2)']].sum()
# data_groupby_population_and_area['Density'] = data_groupby_population_and_area['Population'] / data_groupby_population_and_area['Area (/km2)']
# print(data_groupby_population_and_area['Density'])

### cach 2
# set_country = set(data['Country'])
# def calculate_density(a, b):
#     mean = a/b
#     return mean
# data['Population'] = data['Population'].str.replace(',', '')
# data['Population'] = data['Population'].astype(int)
#
# data['Area (km2)'] = data['Area (km2)'].astype(float)
# data = data.set_index('Country')
#
# for country in set_country:
#     if country in data.index:
#         sum_population = data['Population'][country].sum()
#         sum_area = data['Area (km2)'][country].sum()
#         mean_density = calculate_density(sum_population, sum_area)
#         print(f'{country}: {mean_density}')


### task 6
# set_country = set(data['Country'])
# city_count = data.groupby('Country')['City'].nunique()
# for country, count in city_count[city_count>= 2].items():
#     city_has_max_population = data['Population'][country].max()
#     print(country, city_has_max_population)






### new excercise
import pandas as pd
from pandas import read_csv
import numpy as np

# data_customer = read_csv('marketing_campaign.csv', sep='\t')

## task 1
# cach 1
# customer_knowledge = data_customer.groupby('Education')['ID'].nunique()
# for education_level, count in customer_knowledge.items():
#     print(f'Customer education level {education_level}: {count} ')
# cach 2
# customer_knowledge = data_customer.groupby('Education')['ID'].size()
# print(customer_knowledge)
## task 2
# customer_income = data_customer.sort_values(by = 'Income',ascending=False).head(20)
# for index,  customer in customer_income.iterrows():
#     print(f"Top 20 Customer - ID: {int(customer['ID'])} | Income: {customer['Income']}")

## task 3
## cach 1 : de loi , khong khuyen khich dung
# data_customer['Year_Birth'] = data_customer['Year_Birth'].astype(int)
# for customer_year_birth in data_customer['Year_Birth']:
#     if (customer_year_birth > 1960) and (data_customer['Income'][customer_year_birth] > 50000):
#         print(f'customer is {customer_year_birth} has income is {data_customer["Income"][customer_year_birth]}')

## cach 2: toi uu hon, de lam hon
# data_customer_fillter = data_customer[(data_customer['Year_Birth'] > 1960) & (data_customer['Income'] > 50000)]
# for index, row in data_customer_fillter.iterrows():
#     print(f'Customer ID is {int(row['ID'])} born {int(row['Year_Birth'])} | income {float(row['Income'])}')

## task 4:
# data_customer_fillter = data_customer[(data_customer['Year_Birth'] > 1960) & (data_customer['Income'] > 50000)]
# customer_income = data_customer_fillter.sort_values(by='Income' ,ascending=False).head(20)
# # neu muon lay ra tu 2 phan tu tro len thi phai dung [[..]]
# print(customer_income[['ID', 'Year_Birth', 'Income']])

## task 5:
# data_customer_status = data_customer[(data_customer['Marital_Status'] == 'Single') | (data_customer['Marital_Status'] =='Divorced')]
# for index, row in data_customer_status.iterrows():
#     print(f'Customer ID is {int(row['ID'])} has status {row["Marital_Status"]}')

## task 6:
# cach 1 : chua toi uu, chi ro rang ve mat toan hoc
# data_customer_education_level = data_customer.groupby('Education').size()
# data_customer_income = data_customer.groupby('Education')['Income'].sum()
# mean_income_follow_education = data_customer_income / data_customer_education_level
# print(f'Mean income following education level: {mean_income_follow_education}')

# cach 2:
# mean_income_folliwing_education = data_customer.groupby('Education')['Income'].mean()
# print(mean_income_folliwing_education)

## task 7:
"""
o code cua task 7, day se la dang multiple groupby , chung ta se groupby 2 thanh phan la education va marital_status sau do se lay phan income tu trong do ra , sau khi hoan tat viec nhom
va lay ra duoc series income thi chung ta se di tinh gia tri trung binh 
-> ket qua thu duoc la chung ta se co voi moi nhoms education thi moi marital_status trong do se co muc luong trung binh khac nhau 
"""
# mean_income_folliwing_education = data_customer.groupby(['Education','Marital_Status'])['Income'].mean()
# print(mean_income_folliwing_education)

## task 8:
# import matplotlib.pyplot as plt
# import seaborn as sns
# from seaborn import scatterplot
# data_customer_loc = data_customer.dropna()
# data_visualization = sns.jointplot(data_customer_loc, x= 'Education' ,y= 'Marital_Status')
# plt.show()






### New task - Student score
from tabulate import tabulate
# data_student = read_csv('Student_score.csv')
# with open('Student_score.csv', mode='r') as csv_file:
#     data_student = csv_file.readlines()

## task 1:
# cach 1 : su dung pandas
# data_student_loc = data_student.sort_values(by=['math score'], ascending=[False]).head(10)
# data_student_loc_2 = data_student_loc.sort_values(by=['reading score'], ascending=[False]).head(10)
# for index, row in data_student_loc_2.iterrows():
#     print(f"student has math score is {row['math score']} and reading score is {row['reading score']}")

# cach 2: khong su dung pandas
# ds_math_score = []
# ds_reading_score = []
#
# for index, line in enumerate(data_student[1:]):
#     text = line.split(sep=',')
#     math_score = int(text[5])
#     reading_score = int(text[6])
#
#     result_for_math = {
#         'idx':index,
#         'math_score':math_score
#     }
#     result_for_reading = {
#         'idx':index,
#         'reading_score':reading_score
#     }
#     ds_math_score.append(result_for_math)
#     ds_reading_score.append(result_for_reading)
# student_math_sort = sorted(ds_math_score, key=lambda x: x['math_score'], reverse=True)
# student_reading_sort = sorted(ds_reading_score, key=lambda x: x['reading_score'], reverse=True)
#
# top_10_student =[]
# for student_math in student_math_sort[:100]:
#     for student_reading in student_reading_sort[:100]:
#         if student_math['idx'] == student_reading['idx']:
#
#             top_10_student.append(student_math['idx'])
# print(top_10_student)





## task 2:
#cach 1: dung pandas
# # 1. Groupby để gom điểm theo nhóm
# data_student_race = data_student.groupby('race/ethnicity')['writing score']
#
# # 2. Duyệt qua từng nhóm để sort điểm bên trong nhóm đó
# for name, group_series in data_student_race:
#     print(f"\n--- Nhóm {name} (Điểm giảm dần) ---")
#
#     # group_series là danh sách điểm của nhóm, ta dùng sort_values của Pandas luôn cho nhanh
#     sorted_scores = group_series.sort_values(ascending=False)
#
#     print(sorted_scores.head(20))  # In ra top 5 của nhóm đó
# cach 2 : khong dung pandas
# race_groups = {}
# for student in data_student:
#     race_group = student['race/ethnicity']
#     if race_group not in race_groups:
#         race_groups[race_group] = []
#     race_groups[race_group].append(student)
#
# for race_group , students_list in race_groups.items():
#     sorted_students_list = sorted(students_list, key=lambda x:x['writing score'], reverse=True)
#     top_20_student = sorted_students_list[:20]
#     print(f"top 20 highest writing score for {race_group}")
#     for i, student in enumerate(top_20_student, start=1):
#         print(f"{i}. {student}")
#     print()

#task 3:
# cach 1
# data_student_loc_group_A = data_student['race/ethnicity'].loc[data_student['race/ethnicity'] == 'group A']
# data_student_group_A = data_student.groupby([data_student_loc_group_A,'parental level of education'])['parental level of education'].count()
# print(data_student_group_A)

#cach 2:
# data_student_group_A = data_student[data_student['race/ethnicity'] == 'group A']
# data_student_group_A_sorted = data_student_group_A.groupby('parental level of education')['parental level of education'].count()
# print(data_student_group_A_sorted)

# task 4:
# cach 1: calculate each student with score
# def calculate_mean_score(a, b, c):
#     mean_score = (a+b+c)/3
#     return mean_score
#
# for index, student_score in data_student.iterrows():
#     calculate = calculate_mean_score(student_score['math score'], student_score['reading score'], student_score['writing score'])
#     print(f"student has parental level of education {student_score['parental level of education']} mean score {calculate}")

# cach 2: calculate each group with mean score
# data_student_group_race = data_student.groupby('parental level of education')['parental level of education'].count()
# data_student_group_reading_score = data_student.groupby('parental level of education')['reading score'].sum()
# data_student_group_writing_score = data_student.groupby('parental level of education')['writing score'].sum()
# data_student_group_math_score = data_student.groupby('parental level of education')['math score'].sum()

# data_student_mean_score_each_education = data_student.groupby('parental level of education')[['math score', 'reading score', 'writing score']].mean().sort_values(['math score', 'reading score', 'writing score'], ascending=False)
# print(data_student_mean_score_each_education)


# task 5:
# data_lunch_for_student = data_student.groupby('lunch')[['math score', 'reading score', 'writing score']].mean().sort_values(['math score', 'reading score', 'writing score'], ascending=False)
# print(data_lunch_for_student)

# task 6:
# data_top_10_student_highest_math_score = data_student.groupby('race/ethnicity')['math score']
# for student, group_student in data_top_10_student_highest_math_score:
#     top_10_student_score = group_student.sort_values(ascending=False).head(10)
#     print(f"group student {student} : {top_10_student_score}")

# task 7:
# data_student_group = data_student.groupby(['race/ethnicity','parental level of education', 'lunch','test preparation course'])[['math score','reading score', 'writing score']].mean()
# print(data_student_group)



#new task
# from pandas import read_csv
#
# data_sale = read_csv('summer-products-with-rating-and-performance_2020-08.csv', header=0)

#task 1:
# data_sale_loc = data_sale.dropna()
# for idx, row in data_sale_loc.iterrows():
#     data_income = row['price'] * row['units_sold']
#     if (data_income >100000):
#         print(f"Product name is {row['title']} has price is {data_income}")

#task 2:
"""loc du lieu/tao dataframe moi"""
# df = data_sale[['title','units_sold','rating']]
# df = df.dropna()

"""Sắp xếp: Bạn xếp các sản phẩm từ cao xuống thấp dựa trên rating.

Tìm ngưỡng x: * df.shape[0] là tổng số sản phẩm.

// 10 lấy vị trí ở mốc 10%.

Mục đích: x chính là giá trị điểm số để một sản phẩm được lọt vào Top 10% những sản phẩm có điểm cao nhất.

Ví dụ: Nếu thị trường có 1000 sản phẩm, và sản phẩm đứng thứ 100 có rating là 4.6, thì x = 4.6. Bất kỳ ai trên 4.6 sẽ là "tinh hoa"."""
# df = df.sort_values("rating", ascending=False)
# x = df.loc[df.shape[0] // 10, 'rating']
# df = df.sort_values("units_sold", ascending=False)
# df = df.head(100)
# print(df[(df['rating']>x)])






#task 3:
# data_rating_over_4 = data_sale[data_sale['rating'] >= 4]['units_sold'].mean()
# data_rating_over_3 = data_sale[(data_sale['rating'] >= 3) & (data_sale['rating'] < 4)]['units_sold'].mean()
# data_rating_over_2 = data_sale[(data_sale['rating'] >= 2) & (data_sale['rating'] < 3)]['units_sold'].mean()
# data_rating_over_1 = data_sale[(data_sale['rating'] >= 1) & (data_sale['rating'] < 2)]['units_sold'].mean()
#
# print(data_rating_over_4)
# print(data_rating_over_3)
# print(data_rating_over_2)
# print(data_rating_over_1)


#task 4:
# data_sorted_rating = data_sale[(data_sale['rating'] > 3) & (data_sale['rating'] < 4)]
# data_top_50_units_sold = data_sorted_rating['units_sold'].sort_values(ascending=False)[:50]
# print(data_top_50_units_sold)

# task 5:
# data_sum_price_over_50_euro = data_sale[data_sale['retail_price'] > 50]
# print(data_sum_price_over_50_euro)



#New work
# task 1:
from pandas import read_csv
data_science_job_salaries = read_csv('ds_salaries.csv')


#task 1:
# data_top_job_salary_usd = data_science_job_salaries.groupby('job_title')['salary_in_usd'].mean().sort_values(ascending=False)
# print(data_top_job_salary_usd)

# task 2:
# data_scientist_job = data_science_job_salaries[data_science_job_salaries['job_title'] == 'Data Scientist']
# data_scientist_highest_salary = data_scientist_job.groupby(['job_title','employee_residence'])['salary_in_usd'].mean().sort_values(ascending=False)
# print(data_scientist_highest_salary)

# task 3:
#cach 1
# data_company_location = data_science_job_salaries[data_science_job_salaries['company_location'] =='US']
# data_mean_salaries_between_US_and_other_countries = data_company_location.groupby(['company_location','employee_residence'])['salary_in_usd'].mean().sort_values(ascending=False)
# print(data_mean_salaries_between_US_and_other_countries)

#cach 2:
# data_company_location = data_science_job_salaries[data_science_job_salaries['company_location'] =='US']
# data_employee_US = data_company_location[data_company_location['employee_residence'] =='US']
# data_employee_other_countries = data_company_location[data_company_location['employee_residence'] !='US']
#
# data_employee_US_mean_salary = data_employee_US['salary_in_usd'].mean()
# data_employee_other_countries_mean_salary= data_employee_other_countries['salary_in_usd'].mean()
# print(f"Mean salary employee US is :{data_employee_US_mean_salary} and Mean salary other countries is :{data_employee_other_countries_mean_salary}")

# task 4:
# data_data_engineer_SE = data_science_job_salaries[(data_science_job_salaries['job_title'] == 'Data Engineer') & (data_science_job_salaries['experience_level'] == 'SE') & (data_science_job_salaries['company_size'] != "L" ) & (data_science_job_salaries['company_location'] == 'US')]
# data_mean_salary_data_engineer = data_data_engineer_SE.groupby(['job_title','experience_level','company_size', 'company_location'])['salary_in_usd'].mean()
# print(data_mean_salary_data_engineer)

#task 5:
# data_scientist_in_US = data_science_job_salaries[(data_science_job_salaries['employee_residence'] == 'US') & (data_science_job_salaries['job_title'] == 'Data Scientist')]
# data_scientist_compare = data_scientist_in_US.groupby(['job_title','employee_residence', 'experience_level'])['salary_in_usd'].mean()
# print(data_scientist_compare)

#task 6:
# all_employee = data_science_job_salaries[data_science_job_salaries['company_location'] == 'US']
# data_bigger_company_in_US_employee_US = data_science_job_salaries.loc[(data_science_job_salaries['company_size'] == 'L') & (data_science_job_salaries['employee_residence'] != 'US') & (data_science_job_salaries['company_location'] == 'US')]
# other_countries_percentage = data_bigger_company_in_US_employee_US.count()/all_employee.count()[0] *100
# print(other_countries_percentage)

# task 7:
# data_7 = data_science_job_salaries[(data_science_job_salaries['company_location'] == data_science_job_salaries['employee_residence']) & (data_science_job_salaries['experience_level']=='MI')].groupby('job_title')['salary_in_usd'].mean().sort_values(ascending=False).head(3)
# print(data_7)

# task 8:
# data_8 = data_science_job_salaries[data_science_job_salaries['company_location'] == 'DE']
# salary_employee_mean = data_8.groupby("job_title")['salary_in_usd'].mean().sort_values(ascending=True).head(1)
# print(salary_employee_mean)

# task 9:
# Tính lương trung bình theo Job và Trình độ
# df_grouped = data_science_job_salaries.groupby(['job_title', 'experience_level'])['salary_in_usd'].mean().reset_index()
#
# # Xoay bảng: Job làm hàng, Level làm cột, Lương làm giá trị
# df_pivot = df_grouped.pivot(index='job_title', columns='experience_level', values='salary_in_usd')
#
# # Lọc: Chỉ giữ lại những Job nào có cả lương MI và SE (để có cái mà trừ chứ)
# df_pivot = df_pivot.dropna(subset=['SE', 'MI'])
# # Tính giá trị tuyệt đối của hiệu lương (tránh trường hợp MI > SE gây số âm)
# df_pivot['salary_gap'] = (df_pivot['SE'] - df_pivot['MI']).abs()
#
# # Tìm Job có khoảng cách ít nhất
# result = df_pivot.sort_values('salary_gap').head(1)
#
# print("Job có khoảng cách thu nhập giữa SE và MI ít nhất là:")
# print(result[['SE', 'MI', 'salary_gap']])

# task 10:
# data_group_level = data_science_job_salaries.groupby(['job_title','experience_level'])['salary_in_usd'].mean()
# top_5 = data_group_level.sort_values(ascending=False)[:5]
# print(top_5)

#task 12:
# data_loc = data_science_job_salaries[data_science_job_salaries['employee_residence'] != data_science_job_salaries['company_location']]
# employee_salary = data_loc.groupby(['company_location'])['salary_in_usd'].mean().sort_values(ascending=False)
# print(employee_salary)

# task 13:
# data_group_experience_level = data_science_job_salaries.groupby(['experience_level','company_size'])['salary_in_usd'].mean()
# print(data_group_experience_level)

#TASK 15:
list_job_highest_salary =[]
list_job_lowest_salary = []

group_job_title = data_science_job_salaries.groupby(['company_location', 'job_title'])['salary_in_usd'].mean().reset_index()

idx = group_job_title.groupby('company_location')['salary_in_usd'].idxmax()
result = group_job_title.loc[idx]
list_job_highest_salary.append(result)

# 1. Tính trung bình lương theo Nước và Job (Dùng as_index=False để giữ bảng phẳng)
df_avg = data_science_job_salaries.groupby(['company_location', 'job_title'], as_index=False)['salary_in_usd'].mean()

# 2. Với mỗi nước, bốc ra 3 dòng có lương nhỏ nhất (salary_in_usd)
# Dùng groupby kết hợp với nsmallest
low_salary_top3 = df_avg.groupby('company_location').apply(lambda x: x.nsmallest(3, 'salary_in_usd')).reset_index(drop=True)

# # 3. In kết quả ra xem thử
# print("--- TOP 3 JOB LƯƠNG THẤP NHẤT MỖI QUỐC GIA ---")
# print(low_salary_top3)
list_job_lowest_salary.append(low_salary_top3)
for i in list_job_highest_salary:
    if i in list_job_lowest_salary:
        print(f"job title highest in 1 country but job title in top 3 job lowest salary in other country: {i}")


#### AI Viet Nam
#1.2 Cau hoi tu luan
#1. Viết hàm tính độ đo F1-Score thường được sử dụng để đánh giá mô hình phân loại.
"""
• Precision =
TP
TP + FP
• Recall =
TP
TP + FN
• F1-score = 2 ∗
Precision ∗ Recall
Precision + Recall
• Input: hàm nhận 3 giá trị tp, fp, fn
• Output: trả về và in ra kết quả của Precision, Recall, và F1-
score
Chú ý: Đề bài yêu cầu các điều kiện sau
• Phải kiểm tra giá trị nhận vào tp, fp, fn là kiểu dữ liệu
int, nếu là kiểu dữ liệu khác khác thì in ra thông báo cho người
dùng ví dụ kiểm tra fn là float, in ra thông báo "fn must be int"
và thoát hàm hoặc dừng chương trình.
• Yêu cầu tp, fp, fn phải đều lớn hơn hoặc bằng 0, nếu khác thì
in "tp and fp and fn must be greater than or equal zero"
và thoát hàm hoặc dừng chương trình. Cần kiểm tra trường hợp
phép tính chi 0.

"""

# def calculate_F1_Score(tp, fp, fn):
#     if type(tp) != int and type(fp) != int and type(fn) != int:
#         print("fn must be int")
#         exit()
#     else:
#         if int(tp) <= 0 and int(fp) <= 0 and int(fn) <= 0:
#             print("tp and fp and fn must be greater than  zero")
#         else:
#             Precision = tp / (tp + fp)
#             Recall = tp / (tp + fn)
#             F1_Score = 2 * Precision * Recall / (Precision + Recall)
#
#     return F1_Score, Recall, Precision
#
#
# tp = input("Enter tp number: ")
# fp = input("Enter fp number: ")
# fn = input("Enter fn number: ")
#
# print(calculate_F1_Score(tp, fp, fn))
#
#
# tp = input("Enter : ")
# fp = input("Enter : ")
# fn = input("Enter : ")
# print(tp)
# tpp = int(tp)
# print(tpp, type(tpp))