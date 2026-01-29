# #
# # A_point = (1, 2)
# # B_point = (3, 1)
# # C_point = (2, 3)
# # D_point = (5, 7)
# # E_point = (8, 5)
# # F_point = (7, 6)
# #
# # class_1 = [A_point, B_point, C_point]
# # class_2 = [D_point, E_point, F_point]
# #
# # x = float(input("Enter a number: "))
# # y = float(input("Enter a number: "))
# # H_point = (x, y)
# # max = 9999999
# #
# #
# # #a,
# # ### function calculate distance from H to ... point
# # def calculate_distance(a, b):
# #     distance = ((a[0] - b[0])**2 + (a[1] - b[1])**2)**0.5
# #     return distance
# #
# # # ### suppose H_class = 1
# # # class_H_point = 1
# # #
# # # ### suppose min distance point = distance from H point to A point , if we have new min distance, old distance will substitute
# # # min_distance_point = calculate_distance(H_point, class_1[0])
# # #
# # # ### we will calculate in class 1 and class 2
# # # for item in class_1:
# # #     distance_from_H_to = calculate_distance(H_point, item)
# # #     if distance_from_H_to < max:
# # #         max = distance_from_H_to
# # #
# # # for item in class_2:
# # #     distance_from_H_to = calculate_distance(H_point, item)
# # #     if distance_from_H_to < max:
# # #         max = distance_from_H_to
# # #         class_H_point = 2
# # # print("Min distance from H to {} and H point in class {}".format(min_distance_point, class_H_point))
# #
# #
# # #b, calculate mean distance from class to H point
# # distance_in_class_1_to_H = 0
# # distance_in_class_2_to_H = 0
# # for item in class_1:
# #     distance_from_class = calculate_distance(item, class_1[0])
# #     distance_in_class_1_to_H += distance_from_class
# #
# # for item in class_2:
# #     distance_from_class = calculate_distance(item, class_2[0])
# #     distance_in_class_2_to_H += distance_from_class
# #
# # mean_distance_to_H_from_class_1 = distance_in_class_1_to_H / len(class_1)
# # mean_distance_to_H_from_class_2 = distance_in_class_2_to_H / len(class_2)
# #
# # if mean_distance_to_H_from_class_1 > mean_distance_to_H_from_class_2:
# #     class_H_point = 1
# #     print("Class H point: {} and mean distance : {}".format(class_H_point, mean_distance_to_H_from_class_1))
# #
# # else:
# #     class_H_point = 2
# #     print("Class H point: {} and mean distance : {} ".format(class_H_point, mean_distance_to_H_from_class_2))
# #
# #
# #
# import csv
#
# # import pandas as pd
# # import matplotlib.pyplot as plt
# # import seaborn as sns
# # from pandas import read_csv
# #
# # data = read_csv('IRIS.csv')
# # print(data.head())
# #
# # IRIS_color = {'Iris-setosa': 'blue', 'Iris-versicolor': 'green', 'Iris-virginica': 'red' }
# # sns.scatterplot(x = 'sepal_length', y = 'sepal_width', data = data, palette=IRIS_color,hue='species')
# #
# # plt.show()
#
# with open(file='IRIS.csv', mode='r') as csv_file:
#     data = csv_file.readlines()
#
# # for item in data[1:]:
# #     textline = item.split(sep=',')
# #     print(textline[1:3])
#
#
# #a, tinh trung binh chieu dai, chieu rong cua tung loai hoa
# # new_data = [s.replace('\n', '') for s in data]
# # sum_width_setosa = 0
# # sum_length_setosa = 0
# # sum_width_virginica = 0
# # sum_length_virginica = 0
# # sum_width_versicolor = 0
# # sum_length_versicolor = 0
# #
# # mean_width_setosa = 0
# # mean_length_setosa = 0
# # mean_width_virginica = 0
# # mean_length_virginica = 0
# # mean_width_versicolor = 0
# # mean_length_versicolor = 0
# #
# # for sample in new_data[1:]:
# #     sum = sample.split(sep=',')
# #     if sum[4] == 'Iris-setosa':
# #         sum_width_setosa += float(sum[0])
# #         sum_length_setosa += float(sum[1])
# #
# #     elif sum[4] == 'Iris-versicolor':
# #         sum_width_versicolor += float(sum[0])
# #         sum_length_versicolor += float(sum[1])
# #
# #     elif sum[4] == 'Iris-virginica':
# #         sum_width_virginica += float(sum[0])
# #         sum_length_virginica += float(sum[1])
# #
# #
# # mean_width_setosa = sum_width_setosa/50
# # mean_length_setosa = sum_length_setosa/50
# # mean_width_virginica = sum_width_virginica/50
# # mean_length_virginica = sum_length_virginica/50
# # mean_width_versicolor = sum_width_versicolor/50
# # mean_length_versicolor = sum_length_versicolor/50
# # print("Mean width of setosa is : {} and mean length of setosa is : {}".format(mean_width_setosa, mean_length_setosa))
# # print("Mean width of virginica is : {} and mean length of virginica is : {}".format(mean_width_virginica, mean_length_virginica))
# # print("Mean width of versicolor is : {} and mean length of versicolor is : {}".format(mean_width_versicolor, mean_length_versicolor))
#
#
# #2a
# # width_setosa = []
# # length_setosa = []
# # width_versicolor = []
# # length_versicolor = []
# # width_virginica = []
# # length_virginica = []
# # new_data = [s.replace('\n', '') for s in data]
# # for item in new_data:
# #     sample = item.split(sep=',')
# #     if sample[4] == "Iris-setosa":
# #         width_setosa.append(float(sample[1]))
# #         length_setosa.append(float(sample[0]))
# #     if sample[4] == "Iris-versicolor":
# #         width_versicolor.append(float(sample[1]))
# #         length_versicolor.append(float(sample[0]))
# #     if sample[4] == "Iris-virginica":
# #         width_virginica.append(float(sample[1]))
# #         length_virginica.append(float(sample[0]))
# #
# # print("The Max sepal_width of Iris-sentosa is : {} and The Max sepal_length of Iris-sentosa is : {}".format(max(width_setosa), max(length_setosa)))
# # print("The Max sepal_width of Iris-virginica is : {} and The Max sepal_length of Iris-virginica is : {}".format(max(width_virginica), max(length_virginica)))
# # print("The Max sepal_width of Iris-versicolor is : {} and The Max sepal_length of Iris-versicolor is : {}".format(max(width_versicolor), max(length_versicolor)))
#
# #cach toi uu hon
# # species_dict = {"Iris-setosa": {"sepal_width": [], "sepal_length": []}, "Iris-virginica": {"sepal_width": [], "sepal_length": []},"Iris-versicolor": {"sepal_width": [], "sepal_length": []}}
# # new_data = [s.replace("\n", "") for s in data]
# # for item in new_data:
# #     try:
# #         sample = item.split(sep=",")
# #         sepal_width = float(sample[0])
# #         sepal_length = float(sample[1])
# #         species = sample[4]
# #         if species in species_dict:
# #             species_dict[species]["sepal_width"].append(sepal_width)
# #             species_dict[species]["sepal_length"].append(sepal_length)
# #
# #     except (ValueError, IndexError):
# #         continue
# #
# # print("---- Ket qua toi uu bang Dictionary ----")
# # for species, measure in species_dict.items():
# #     print("The Max sepal width of {} is: {}".format(species,max(species_dict[species]["sepal_width"])))
# #     print("The Max sepal length of {} is: {}".format(species,max(species_dict[species]["sepal_length"])))
#
#
#
#
#
# #3a
# # new_data = [s.replace('\n', '') for s in data]
# # class_1 =[]
# # class_2 =[]
# # class_3 = []
# #
# # for item in new_data:
# #     sample = item.split(sep=',')
# #     if sample[4] == 'Iris-setosa':
# #         class_1.append((float(sample[1]),float(sample[0])))
# #     if sample[4] == 'Iris-virginica':
# #         class_2.append((float(sample[1]),float(sample[0])))
# #     if sample[4] == 'Iris-versicolor':
# #         class_3.append((float(sample[1]),float(sample[0])))
# #
# #
# # width = float(input("Enter a width of flower: "))
# # length = float(input("Enter a length of flower: "))
# # flower = (width, length)
# # max = 99999999
# # def calculate_distance(a, b):
# #     distance = ((a[0] - b[0]) ** 2+ (a[1] - b[1]) ** 2)**0.5
# #     return distance
#
# # #suppose min class new flower = class "Iris-setosa"
# # class_flower = 1
#
# #suppose min distance from new flower to class_1 is min_distance(flower, class_1[0])
# # min_distance = calculate_distance(flower, class_1[0])
#
#
# # section 1
# ##calculate from new flower to class_1, class_2, class_3
# #class_1
# # for item in class_1:
# #     min_distance_new_flower = calculate_distance(flower, item)
# #     if min_distance_new_flower < max:
# #         max = min_distance_new_flower
# #
# # #class_2
# # for item in class_2:
# #     min_distance_new_flower = calculate_distance(flower, item)
# #     if min_distance_new_flower < max:
# #         max = min_distance_new_flower
# #         class_flower = 2
# # #class_3
# # for item in class_3:
# #     min_distance_new_flower = calculate_distance(flower, item)
# #     if min_distance_new_flower < max:
# #         max = min_distance_new_flower
# #         class_flower = 3
# #
# #
# # print("Min distance is {} and New flower in class: {}".format(min_distance, class_flower))
#
# #section 2
# #min mean from new flower to all points
# # min_distance = 0
# #
# # for item in class_1:
# #     min_distance += calculate_distance(flower, item)
# # mean_distance_class_1 = min_distance / 50
# # for item in class_2:
# #     min_distance += calculate_distance(flower, item)
# # mean_distance_class_2 = min_distance / 50
# # for item in class_3:
# #     min_distance += calculate_distance(flower, item)
# # mean_distance_class_3 = min_distance / 50
# #
# # if mean_distance_class_1 < mean_distance_class_2 and mean_distance_class_1 < mean_distance_class_3:
# #     class_flower = 1
# # elif mean_distance_class_2 < mean_distance_class_1 and mean_distance_class_2 < mean_distance_class_3:
# #     class_flower = 2
# # elif mean_distance_class_3 < mean_distance_class_1 and mean_distance_class_3 < mean_distance_class_2:
# #     class_flower = 3
# #
# # print("New flower in class: {}".format(class_flower))
#
#
# #Hard working
# #1b
# #
# # def find_max_item(i, j):
# #     a = []
# #     for line in data[i:j]:
# #         text = line.split(',')
# #         a.append(float(text[1]))
# #     a.sort(reverse=True)
# #     return a[0:10]
# #
# # print("Iris-setosa", find_max_item(1, 51))
# # print("Iris-versicolor", find_max_item(51, 101))
# # print("Iris-virginica", find_max_item(101, 151))
#
#
# #3b
# x = float(input("Enter : "))
# y = float(input("Enter : "))
# x /= 10
# y /= 10
#
# a = []
# for line in data[1:151]:
#     text = line.split(',')
#     distance = ((x - float(text[1])) ** 2 + (y - float(text[0])) ** 2) ** 0.5
#     a.append([distance, text[4]])
#
# for i in range(0, 149):
#     for j in range(i+1, 150):
#         if a[i][0] > a[j][0]:
#             a[i], a[j] = a[j], a[i]
#
# def working(a):
#     Iris_setosa = 0
#     Iris_versicolor = 0
#     Iris_virginica = 0
#
#     for i in range(len(a)):
#         if a[i][1] == "Iris-setosa":
#             Iris_setosa += 1
#
#         if a[i][1] == "Iris-versicolor":
#             Iris_versicolor += 1
#         if a[i][1] == "Iris-virginica":
#             Iris_virginica += 1
#
#     if Iris_setosa > Iris_versicolor and Iris_setosa > Iris_virginica:
#         return "Iris-setosa"
#     if Iris_versicolor > Iris_virginica:
#         return "Iris-versicolor"
#     elif Iris_versicolor <  Iris_virginica:
#         return "Iris-virginica"
#     else:
#         return "False"
# for i in range(7, 11):
#     x = a[0:i]
#     if working(x) != "False":
#         print(working(x))
#         break
#
#
#
from pandas import read_csv
data_science_job_salaries = read_csv('ds_salaries.csv')

# task 10:
data_group_level = data_science_job_salaries.groupby(['job_title', 'experience_level'])['salary_in_usd']
for idx,sort_salary  in data_group_level:
    sort_salary = data_group_level.mean().sort_values(ascending=False)
    print(sort_salary)






