import math
from cgi import print_environ_usage
from math import degrees
from struct import pack_into
from time import process_time_ns
from wsgiref.util import request_uri

# from main import result

# BT1:
# t = int(input("Nhập vào số nguyên dương t :")) # nhập một giá trị nguyên dương từ bàn phím vào máy tính
# hours = (t // 3600) % 24 # lấy t chia hết cho 3600 sau đó lấy giá trị đó chia lấy dư cho 24, vì một ngày có 24 tiếng nên cần chia cho 24
# minutes = (t % 3600) // 60 # lấy t chia lấy dư cho 3600 sau đó chia lấy nguyên cho 60 để tìm ra được số phút
# seconds = t % 60
# print(hours, ":", minutes, ":", seconds )

# BT2
# win = int(input("Nhập số trận thắng: "))
# draw = int(input("Nhập số trận hòa: "))
# lose = int(input("Nhập số trận thua: "))
# Tổng_điểm  = ( win * 3) + (draw * 1) + ( lose * 0)
# print("Trận thắng", win, "Trận hòa", draw, "Trận thua", lose, "Tổng điểm", Tổng_điểm)

# BT3
# random_number = int(input("Nhập một số tự nhiên bất kỳ: "))
# # First solution
# # don_vi = (random_number % 10 )
# # print(" The unit  digit is: ", don_vi)
# # Second solution
# don_vi = input("Nhập vào một số tự nhiên bất kỳ: ")
# print(" The unit  digit is: ", don_vi[-1]) # hỏi lại Minh phần này

# BTVN buoi 2
# BT1
# Electric_number = float(input("Enter Electric_number: "))
# if ( Electric_number <= 100):
#     print("Bill is free")
# elif (Electric_number > 100) and ( Electric_number <= 200):
#         Total_bill = 5 * Electric_number
#         print("Total bill: ", Total_bill)
# if (Electric_number > 200):
#         Total_bill = 10 * Electric_number
#         print("Total bill: ", Total_bill)

# BT2
# Score = float(input("Enter student's score ( 0-100): "))
# if ( Score > 90) and (Score <= 100):
#     print("Student's score is A")
# elif (Score > 80) and (Score <= 90):
#     print("Student's score is B")
# elif (Score > 60) and (Score <= 80):
#     print("Student's score is C")
# elif (Score <= 60):
#     print("Student's score is D")

# BT3
# Water_used = float(input("Enter Water_used: "))
# if (Water_used > 0) and (Water_used <= 8000):
#     Total_bill = (Water_used/1000) * 5
#     print("Total bill is: " , Total_bill)
# elif (Water_used >= 8001) and (Water_used <= 22000):
#     Total_bill = (Water_used/1000) * 6
#     print("Total bill is: ", Total_bill)
# elif (Water_used >= 22001) and (Water_used <= 30000):
#     Total_bill = (Water_used/1000) * 7
#     print("Total bill is: ", Total_bill)
# elif ( Water_used > 30000):
#     Total_bill = (Water_used / 1000) * 10
#     print("Total bill is: ", Total_bill)

# BT4
# radius_circle = int(input("Enter radius circle: "))
# square_area = int(input("Enter square area: "))
# Chu_vi_hinh_tron = 3.14 * 2 * radius_circle
# Chu_vi_hinh_vuong = square_area**0.5 * 4
# if (Chu_vi_hinh_tron > Chu_vi_hinh_vuong):
#     print(True)
# else:
#     print(False)



# BTVN phần vòng lặp
# BT1
# task1
# number = int(input("Enter a number: "))
# for number_check in range(2, int(number**0.5) + 1):
#     if number % number_check == 0:
#         print("Composite number")
#         break
# else:
#   print("Prime number")
# task2
# number = int(input("Enter a number: "))
# for i in range (2,number+1):
#     for number_check in range(2, int(i ** 0.5) + 1):
#         if i % number_check == 0:
#             print(i, "Composite number")
#             break
#     else:
#         print(i, "Prime number")

# BT2
# number = int(input("Enter a number: "))
# result = 1

# for i in range (1, number+1):
#     result *= i    #gt = n*(n-1)!
#     i += 1
# print(result)
# while number > 0:
#     result *= number
#     number -= 1
# print(result)

# BT3 : Day so Fibonacy
# num = int(input("Enter a number: "))
# n0, n1 = 1, 1
# print(n0)
# print(n1)
# for new_num in range(1, num-1):
#     new_num = n0 + n1
#     n0 = n1
#     n1 = new_num
#     print(new_num)

# cach 2:
# num = int(input("Enter a number: "))
# n1, n2 = 1, 1
# count = 0
# while count < num:
#     print(n1)
#     new_n = n1 + n2
#     n1 = n2
#     n2 = new_n
#     count += 1

# BT4: Cm so Amstrong
# num = int(input("Enter a num: "))
# num_digits = len(str(num))
# total = 0
# for i in str(num):
#     total += int(i)**num_digits
# if num == total:
#     print(num, "is a amstrong number")
# else:
#     print(num, "is not a amstrong number")

# bai nang cao , tim tat ca cac so amstrong trong mot day
# num = int(input("Enter a num: "))
# for digit in range(1, num + 1):
#     num_digit = len(str(digit))
#     total = 0
#     for number_check in str(digit):
#         total += int(number_check)**(num_digit)
#     if digit == total:
#         print(digit, "is a amstrong number")
#     else:
#         print(digit, "is not a amstrong number")

# BT5: dem so chan, le, am , duong, tim so lon nhat, so be nhat]
# from math import inf
# numbers = [2, -3, 1, 5, -6, 3, 2, -4, 0, 5, 1, -3, -1, 2, 6, 3, -5, 0, 1, -4, 2, 3, -1, 0, 3, 2, -4, 2, 3]
# min_number = inf
# max_number = -inf
# for i in numbers:
#     # if i < 0:
#     #     print(i, "la so am")
#     # if i == 0:
#     #     print(i, "la luong so")
#     # if i > 0:
#     #     print(i, "la so duong")
#     # if i % 2 == 0 and i != 0:
#     #     print(i, " la so duong")
#     # if i % 2 == 1 and i != 0:
#     #     print(i, "la so le")
#     if i < min_number:
#         min_number = i
#     if i > max_number:
#         max_number = i
# print(min_number, "La so nho nhat")
# print(max_number, "la so lon nhat")

# Bt6: chuyen doi nhi phan sang thap phan ,convert binary to decimal
# num = input("Enter a num: ")
# decimal = 0
# digit = len(str(num))
# for index, number_digit in enumerate(num):
#     decimal += int(number_digit) * 2**(digit - index - 1)
# print(decimal)

# BT7: CM cac mang sau mang nao la mang don dieu, mang don dieu la mang khong tang cung khong giam          hoi Minh
# array = [1, 3, 3, 4, 6, 7, 7]
# array_1 = [5, 3, 2, 2, 1]
# array = [2, 3, 2, 1]
# n0 = 2
# for number in array:
#     if number >= n0 :
#         n0 = number
#         print(n0)
# #         print(array, " k la mang don dieu")
# #     break
# # else:
# #     print(array, "la mang don dieu")

# BT8 :
# num = input("Enter a number: ")
# num_digit = len(str(num))
# for digit in range(1, int(num) + 1):
#     if num_digit > 4:
#         print("No access")
#     else:
#         if int(digit) % 5 == 0 and int(digit) % 7 == 0:
#             print(digit, "is Access number")
#         else:
#             print(digit, "No")


# BTVN ve function
# BT 1:
"""
    Viết 1 hàm nhận 2 tham số đầu vào:
    1. 1 list bao gồm các số bất kì
    2. 1 số tự nhiên k
    Trả về kết quả là 1 list, trong đó các phần tử bị dịch
    sang trái k đơn vị
    Ví dụ:
    Input:
        array = [1, 2, 3, 4, 5]
        k = 2
    Output:
        array = [3, 4, 5, 1, 2]
"""
# def change_position(array, k):
#     number_of_list = len(array)
#     new_array = [0]*number_of_list
#     for i in range(number_of_list):
#         new_array[i] = array[(i + k) % number_of_list]
#     return new_array
# data = [1, 2, 3, 4, 5, 6]
# k = 2
# result = change_position(data, k)
# print(result)
"""
khoi tao ham change_position voi hai tham so la list array va k , sau do thao bien number_of_list se bang voi do dai cua list array, khoi tao mot list moi voi so phan tu 
ben trong tuong ung voi so phan tu cua list array , sau do dung vong lap for de chay tung gia tri trong do dai cua list array, sau do list new_array cua i se duoc gan voi 
array[(i + k) % number_of_list], code nay co nghia la muon dich sang k vi tri thi se lay i + k sau do lay  tong do chia lay du cho number_list, phan du se la ket qua ta can lay
vi du de hieu la theo list data = [1, 2, 3, 4, 5, 6], sau khi dich k = 2, thi ket qua cuoi cung in ra man hinh la [3, 4, 5,..] tuy nhien gia tri 1 va 2 bi loi
vi len cua list khong du , vay nen khi chia lay du thi vi tri cua gia tri 1 se la vi tri -2 va gia tri 2 vi tri la -1
"""

# BT2:
"""
    Viết 1 hàm nhận 2 tham số đầu vào:
    1. 1 list bao gồm các số bất kì
    2. 1 số tự nhiên k
    tách hàm ban đầu thành 2 nửa, được phân cách bởi
    phần tử có vị trí là k (phần tử này sẽ thuộc về
    nửa thứ 2) rồi sau đó nối chúng lại sao cho nửa
    thứ 2 đứng ở trước nửa thứ nhất
    Ví dụ:
    Input:
        array = [1, 2, 3, 4, 5]
        k = 3
    Output:
        array = [4, 5, 1, 2, 3]
"""
# def split_array(array, k):
#      new_array = array[k::] + array[:k]
#      return new_array
#
# data = [1, 2, 3, 4, 5]
# k = 3
# result = split_array(data, k)
# print(result)
# bai o day dung cach don gian la dung toan tu cong de tach hai chuoi va cong thanh 1 chuoi moi

# BT3:
"""
    Viết 1 hàm nhận 2 tham số đầu vào là 2 ma trận,
    kết quả trả về là ma trận tổng của chúng. Nếu phép
    cộng không thực hiện được thì trả về giá trị 0
    Ví dụ:
    Input:
        mat1 = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    mat2 = [
        [9, 8, 7],
        [6, 5, 4],
        [3, 2, 1],
    ]
    Output:
        array = [
        [10, 10, 10],
        [10, 10, 10],
        [10, 10, 10],
    ]

"""

# def mix_matrix(mat1, mat2):
#     if len(mat1) != len(mat2) or len(mat1[0]) != len(mat2[0]):
#         return 0
#     result = []
#     for i in range(len(mat1)):
#         row = []
#         for j in range(len(mat1[0])):
#             row.append(mat1[i][j] + mat2[i][j])
#         result.append(row)
#     return result
#
#
# mat1 = [
#         [1, 2, 3],
#         [4, 5, 6],
#         [7, 8, 9],
#     ]
#
# mat2 = [
#     [9, 8, 7],
#     [6, 5, 4],
#     [3, 2, 1],
# ]
# print(mix_matrix(mat1, mat2))

# def mix_matrix(mat1, mat2):
#     new_matrix = []
#     for i in range(len(mat1)):
#         pack_list = []
#         for j in range(len(mat1[0])):
#             pack_list.append(mat1[i][j] + mat2[i][j])
#         new_matrix.append(pack_list)
#     return new_matrix
# mat1 = [
#         [1, 2, 3],
#         [4, 5, 6],
#         [7, 8, 9],
#     ]
#
# mat2 = [
#     [9, 8, 7],
#     [6, 5, 4],
#     [3, 2, 1],
# ]
# print(mix_matrix(mat1, mat2))
"""
o day chung ta can giai quyet van de la dau tien can tao mot list rong sau do se chay vong lap trong matrix 1, sau do lai tao tiep 1 list rong khac sau do chajy vong lap 
trong matrix 1 [0], sau do o list rong thu 2 vua tao ta se dung append() de co the them phan tu moi vao cuoi cua list , tai sao lai dung append ma khong dung extend thi 
xem lai ly thuyet , sau do su dung list rong dau tien vaf dung ham append() voi cau truc sau new_matrix.append(pack_list) de co the hien thi duoc dang matrix moi 
"""

# BT4   nho Minh giai thich
# """
#     Viết 1 hàm nhận 2 tham số đầu vào là 2 ma trận cùng kích thước,
#     kết quả trả về là ma trận tích của chúng
#     Ví dụ:
#     Input:
#         mat1 = [
#         [1, 2, 3],
#         [4, 5, 6],
#     ]
#     mat2 = [
#         [7, 8],
#         [9, 10],
#         [11, 12],
#     ]
#     Output:
#         array = [
#         [58,  64],
#         [139, 154],
#     ]
#
# """
#
#
# def plus_matrix(mat1, mat2):
#     # Kiểm tra kích thước ma trận
#     if len(mat1[0]) != len(mat2):
#        return ValueError("Số cột của ma trận 1 phải bằng số hàng của ma trận 2")
#
#     # Kích thước ma trận kết quả
#     rows = len(mat1)  # Số hàng của mat1
#     cols = len(mat2[0])  # Số cột của mat2
#     common = len(mat1[0])  # Số cột của mat1 = số hàng của mat2
#
#     # Khởi tạo ma trận kết quả
#     new_matrix = [[0 for _ in range(cols)] for _ in range(rows)]
#
#     # Tính nhân ma trận
#     for i in range(rows):
#         for j in range(cols):
#             for k in range(common):
#                 new_matrix[i][j] += mat1[i][k] * mat2[k][j]
#
#     return new_matrix
#
#
# # Test
# mat1 = [
#     [1, 2, 3],
#     [4, 5, 6],
# ]
# mat2 = [
#     [7, 8],
#     [9, 10],
#     [11, 12],
# ]
# result = plus_matrix(mat1, mat2)
# print(result)  # Output: [[58, 64], [139, 154]]
# """
# Giải thích code sửa
# Kiểm tra kích thước:
# Kiểm tra len(mat1[0]) != len(mat2) để đảm bảo phép nhân ma trận hợp lệ.
# Khởi tạo ma trận kết quả:
# new_matrix là danh sách lồng nhau với kích thước rows x cols, khởi tạo bằng list comprehension.
# Logic nhân ma trận:
# Sử dụng 3 vòng lặp:
# i: lặp qua các hàng của mat1.
# j: lặp qua các cột của mat2.
# k: lặp qua các phần tử để tính tổng tích hàng và cột.
# Công thức: new_matrix[i][j] = mat1[i][0]*mat2[0][j] + mat1[i][1]*mat2[1][j] + ...
# Đầu ra đúng định dạng:
# Trả về ma trận 2D dưới dạng danh sách lồng nhau, đúng như yêu cầu: [[58, 64], [139, 154]].
# """

# BT5:
# """
#     Yêu cầu người dùng nhập vào 1 số nguyên dương
#     Kiểm tra xem số đó có phải là 1 số may mắn hay không
#
#     Số may mắn là số được định nghĩa theo quá trình sau: bắt đầu với số nguyên dương x
#     và tính tổng bình phương y các chữ số của x, sau đó tiếp tục tính tổng bình phương
#     các chữ số của y. Quá trình này lặp đi lặp lại cho đến khi thu được kết quả là 1
#     thì dừng (tổng bình phương các chữ số của số 1 chính là 1) hoặc quá trình sẽ kéo dài vô tận.
#     Số mà quá trình tính này kết thúc bằng 1 gọi là số may mắn.
#     Số có quá trình tính kéo dài vô tận là số không may mắn hay còn gọi là số đen đủi
#     Ví dụ: 19 là số may mắn vì
#     1^2 + 9^2 = 82
#     8^2 + 2^2 = 68
#     6^2 + 8^2 = 100
#     1^2 + 0^2 + 0^2 = 1 (End)
#
#     Some happy numbers are: 1, 7, 13, 19, 23, 28, 44, 49, 68, 79, 129, 133, 139, 167, 188,
#     226, 236, 239, 338, 356, 367, 368, 379, 446, 469, 478, 556, 566, 888, 899
# """
# def check_lucky_number(number):
#     new_list = []
#     while number != 1 and number not in new_list:
#         new_list.append(number)
#         total = 0
#         for i in str(number):
#             total += int(i)**2
#         number = total
#     return number == 1
#
# number_input = int(input("Enter number:"))
# if check_lucky_number(number_input):
#     print("is lucky number")
# else:
#     print("is not lucky number")
#
# """
# Giai thich cho bai nay, dau tien khoi tao ham check_lucky_number(voi tham so la number)
# sau do khoi tao mot list moi, tiep theo se khoi tao nested loop, voi vong lap while truoc
# dieu kien o day la number khac 1 va number khong phai la thanh vien trong list moi
# sau do se la dua number vao trong list moi bang cau lejnh new_list.append(number), sau do se
# khoi tao bien total va gan no bang 0
# tiep theo se chay vong lap for i in str(number), total sex duoc gan bang gia tri nguyen cua i mu 2
# ket qua cuoi cung return number == 1
# """


# lam lai btvn phan function :list
"""
    Viết 1 hàm nhận 2 tham số đầu vào:
    1. 1 list bao gồm các số bất kì
    2. 1 số tự nhiên k
    Trả về kết quả là 1 list, trong đó các phần tử bị dịch
    sang trái k đơn vị
    Ví dụ:
    Input:
        array = [1, 2, 3, 4, 5]
        k = 2
    Output:
        array = [3, 4, 5, 1, 2]
"""

# def change_array(array, k):
#     digit = len(array)
#     new_array = [0]*digit
#     for i in range(digit):
#         new_array[i] =  array[(i + k) % digit ]
#     return new_array
# array = [1, 2, 3, 4, 5]
# k = 2
# new_array = change_array(array, k)
# print(new_array)

# BT2
"""
    Viết 1 hàm nhận 2 tham số đầu vào:
    1. 1 list bao gồm các số bất kì
    2. 1 số tự nhiên k
    tách hàm ban đầu thành 2 nửa, được phân cách bởi
    phần tử có vị trí là k (phần tử này sẽ thuộc về
    nửa thứ 2) rồi sau đó nối chúng lại sao cho nửa
    thứ 2 đứng ở trước nửa thứ nhất
    Ví dụ:
    Input:
        array = [1, 2, 3, 4, 5]
        k = 3
    Output:
        array = [4, 5, 1, 2, 3]
"""
# def change_array(array, k):
#     new_array = array[k:] + array[:k]
#     return new_array
#
# array = [1, 2, 3, 4, 5]
# k = 3
# result = change_array(array, k)
# print(result)


# BT3
"""
    Viết 1 hàm nhận 2 tham số đầu vào là 2 ma trận,
    kết quả trả về là ma trận tổng của chúng. Nếu phép
    cộng không thực hiện được thì trả về giá trị 0
    Ví dụ:
    Input:
        mat1 = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    mat2 = [
        [9, 8, 7],
        [6, 5, 4],
        [3, 2, 1],
    ]
    Output:
        array = [
        [10, 10, 10],
        [10, 10, 10],
        [10, 10, 10],
    ]

"""
# def sum_matrix(mat1, mat2):
#     if len(mat1) != len(mat2) or len(mat1[0]) != len(mat2):
#         return 0
#     for i in range(len(mat1)):
#         for j in range(len(mat1[0])):
#             mat1[i][j] = mat1[i][j] + mat2[i][j]
#     return mat1
#
# mat1 = [
#         [1, 2, 3, 9],
#         [4, 5, 6, 7],
#         [7, 8, 9, 6],
#         [2, 3, 4, 5]
# ]
# mat2 = [
#         [9, 8, 7, 7],
#         [6, 5, 4, 5],
#         [3, 2, 1, 4],
#         [2, 3, 4, 5]
# ]
# result = sum_matrix(mat1, mat2)
# print(result)

#BT3:
"""
    Viết 1 hàm nhận 2 tham số đầu vào là 2 ma trận cùng kích thước,
    kết quả trả về là ma trận tích của chúng
    Ví dụ:
    Input:
    mat1 = [
        [1, 2, 3],
        [4, 5, 6],
    ]
    mat2 = [
        [7, 8],
        [9, 10],
        [11, 12],
    ]
    Output:
        array = [
        [58,  64],
        [139, 154],
    ]
"""


# def multiplication_matrix(mat1, mat2):
#     col_mat1 = len(mat1[0])
#     row_mat1 = len(mat1)
#     col_mat2 = len(mat2[0])
#     row_mat2 = len(mat2)
#     if col_mat1 != row_mat2:
#         return 0
#     new_array = [[0 for _ in range(col_mat2)] for _ in range(row_mat1)]
#     for i in range(row_mat1):
#         for j in range(col_mat2):
#             for k in range(col_mat1):
#                 new_array[i][j] += mat1[i][k] * mat2[k][j]
#     return new_array
#
#
# mat1 = [
#     [1, 2, 3],
#     [4, 5, 6],
# ]
# mat2 = [
#     [7, 8],
#     [9, 10],
#     [11, 12],
# ]
# result = multiplication_matrix(mat1, mat2)
# print(result)

# BT4;
"""
    Yêu cầu người dùng nhập vào 1 số nguyên dương
    Kiểm tra xem số đó có phải là 1 số may mắn hay không

    Số may mắn là số được định nghĩa theo quá trình sau: bắt đầu với số nguyên dương x
    và tính tổng bình phương y các chữ số của x, sau đó tiếp tục tính tổng bình phương
    các chữ số của y. Quá trình này lặp đi lặp lại cho đến khi thu được kết quả là 1
    thì dừng (tổng bình phương các chữ số của số 1 chính là 1) hoặc quá trình sẽ kéo dài vô tận.
    Số mà quá trình tính này kết thúc bằng 1 gọi là số may mắn.
    Số có quá trình tính kéo dài vô tận là số không may mắn hay còn gọi là số đen đủi
    Ví dụ: 19 là số may mắn vì
    1^2 + 9^2 = 82
    8^2 + 2^2 = 68
    6^2 + 8^2 = 100
    1^2 + 0^2 + 0^2 = 1 (End)

    Some happy numbers are: 1, 7, 13, 19, 23, 28, 44, 49, 68, 79, 129, 133, 139, 167, 188,
    226, 236, 239, 338, 356, 367, 368, 379, 446, 469, 478, 556, 566, 888, 899
"""

# def check_number(number):
#     check_list = []
#     while int(number) != 1 and number not in check_list:
#         check_list.append(number)
#         total = 0
#         for i in str(number):
#             total += int(i)**2
#         number = total
#     return number
#
# number = input("Enter a number: ")
# result = check_number(number)
# print("----------------------------")
# if result == 1:
#     print("Happy number")
# else:
#     print("Not Happy number")

# BT6
"""
    Cho 1 danh sách gồm các số
    Viết các chương trình để tìm ra:
    1. Số lớn nhất
    2. Số lớn thứ nhì
    3. k số lớn nhất

"""
# def check_number(numbers):
#     max_num = []
#     min_num = []
#     for i in numbers:
#         digit = 0
#         digit += 1
#         if i > numbers[digit]:
#             max_num.append(i)
#         else:
#             min_num.append(i)
#
#     return max_num
# numbers = [20, 10, -4, 5, 15, 36, -16]
# print(check_number(numbers))

# bt7
"""
    Viết 1 hàm nhận 2 tham số đầu vào:
    1. 1 list bao gồm các số bất kì
    2. 1 số tự nhiên k
    Đếm xem số k xuất hiện trong list bao nhiêu lần
"""

# numbers = [20, 10, -4, 5, 10, 36, -16, 3, 5, 10, 16, -5, 5]
# k = 10
#
# def count_k(numbers, k):
#     count = 0
#     for i in numbers:
#         if i == k:
#             count += 1
#
#     return count
#
# print(count_k(numbers, k))


# bt8
"""
    Viết 1 hàm nhận 2 tham số đầu vào:
    1. 1 list bao gồm các từ bất kì
    2. 1 số tự nhiên k
    In ra các từ trong list có độ dài lớn hơn k ký tự
"""

# word_list = ["apple", "banana", "cherry", "date", "monkey", "blackpink"]
# k = 5
#
# def check_len_item(word_list, k):
#     new_word_list = []
#     for word_item in word_list:
#         if len(word_item) > k:
#             new_word_list.append(word_item)
#     return new_word_list
#
# print(check_len_item(word_list, k))

# bt9: can nghien cuu tiep
"""
    Viết hàm nhận 1 tham số đầu vào là 1 số tự nhiên n
    In ra kết quả là tích các thừa số nguyên tố của số đó
    Ví dụ, với n = 100
    Kết quả in ra màn hình là:
        100 = 2 x 2 x 5 x 5
"""

# n = 100
# def get_string(n):
#
#     i = 2
#     if n == 1:
#         exit()
#     else:
#         while n > 1:
#             if n % i == 0:
#                 print(i)
#                 n = n // i
#                 if n == 1 :
#                     exit()
#             else:
#                 i += 1
#                 if n % i == 0:
#                     print(i)
#                     n = n // i
#                     if n == 1:
#                         exit()
#
#
# print(get_string(n))


# bt 10
"""
    Yêu cầu người dùng nhập vào 1 số nguyên dương
    Kiểm tra xem số đó có phải là 1 số may mắn hay không

    Số may mắn là số được định nghĩa theo quá trình sau: bắt đầu với số nguyên dương x
    và tính tổng bình phương y các chữ số của x, sau đó tiếp tục tính tổng bình phương
    các chữ số của y. Quá trình này lặp đi lặp lại cho đến khi thu được kết quả là 1
    thì dừng (tổng bình phương các chữ số của số 1 chính là 1) hoặc quá trình sẽ kéo dài vô tận.
    Số mà quá trình tính này kết thúc bằng 1 gọi là số may mắn.
    Số có quá trình tính kéo dài vô tận là số không may mắn hay còn gọi là số đen đủi
    Ví dụ: 19 là số may mắn vì
    1^2 + 9^2 = 82
    8^2 + 2^2 = 68
    6^2 + 8^2 = 100
    1^2 + 0^2 + 0^2 = 1 (End)
    1 vài số may mắn: 1, 7, 10, 13, 19, 23, 28, 31, 32, 44, 49, 68, 70, 79, 82, 86, 91, 94, 97, 100
"""

# number = input("Enter a number: ")
# check_list = []
# if number == 1:
#     print(number, "Is a happy number")
#
# else:
#     while number != 1 and number not in check_list:
#         check_list.append(number)
#         print(number)
#         sum_digit = 0
#         for num_digit in number:
#             sum_digit += int(num_digit)**2
#         number = str(sum_digit)
#
# print("--------------------------------")
# if int(number) == 1:
#     print("Is a happy number")
# else:
#     print("Is not a happy number")
#


# bt ve string
# bt1
"""
    Viết 1 hàm nhận 2 tham số đầu vào:
    1. 1 chuỗi ký tự bất kỳ
    2. 1 số tự nhiên i bất kỳ
    Loại bỏ phần tử thứ k khỏi chuỗi và trả về chuỗi kết quả
"""

# string = "Today is a beautiful day!"
# i = 5
#
# def split_string(string, i):
#     new_string = string[:i] + string[i+1:]
#     return new_string
#
# print(split_string(string, i))

# bt2:
"""
    Yêu cầu người dùng nhập vào 2 chuỗi ký tự bất kỳ.
    Kiểm tra xem chúng có phải anagrams (phép đảo chữ)
    của nhau không?
    Định nghĩa anagram: 2 từ là anagram của nhau nếu ta có thể
    thu được từ này bằng cách đổi vị trí các ký tự của từ kia
    Các ví dụ:
    "New York Times" và "monkeys write"
    "coronavirus" và "carnivorous"
    "a gentleman" = "elegant man"
    "silent" = "listen"
"""
# cach 1
# str1 = "New York Times"
# str2 = "monkeys write"
# def checking_anagram(str1, str2):
#     dict ={}
#     for letter_digits in str1.lower():
#         if letter_digits in dict.keys() and letter_digits != ' ':
#             dict[letter_digits] += 1
#         if letter_digits not in dict.keys() and letter_digits != ' ':
#             dict[letter_digits] = 1
#     dict1 ={}
#     for letter_digits in str2.lower():
#         if letter_digits in dict1.keys() and letter_digits != ' ':
#             dict1[letter_digits] += 1
#         if letter_digits not in dict1.keys() and letter_digits != ' ':
#             dict1[letter_digits] = 1
#
#     if dict == dict1:
#         print("is a anagram")
#     else:
#         print("is not a anagram")
#     return dict1, dict
#     # return dict
#
# print(checking_anagram(str1, str2))

#cach 2
# def are_anagram(str1, str2):
#     str1 = sorted(str1.lower().replace(" ",""))
#     str2 = sorted(str2.lower().replace(" ",""))
#     # if str1 == str2:
#     #     return True
#     # else:
#     #     return False           cach van dai
#
#     return str1 == str2
#
#
# str1 = "New York Times"
# str2 = "London city"
#
# print(are_anagram(str1, str2))
# bt3
"""
    Viết 1 hàm nhận 2 tham số đầu vào là 2 chuỗi ký tự bất kỳ,
    hàm trả về 1 danh sách bao gồm các ký tự xuất hiện ở cả
    2 chuỗi

"""
str1 = "Today is a beautiful day !"
str2 = "I live in Ha Noi, here is a capital city"
# cach 1
# def common_chars(str1, str2):
#     new_list =[]
#     for letter_digits in str1.lower().replace(" ",""):
#         if letter_digits in str2.lower().replace(" ","") and letter_digits not in new_list:
#             new_list.append(letter_digits)
#
#     return new_list
#
# print(common_chars(str1, str2))

# cach 2
# def common_chars(str1, str2):
#     str1 = set(str1.lower().replace(" ",""))
#     str2 = set(str2.lower().replace(" ",""))
#     return str1 & str2
# print(common_chars(str1, str2))


# bt4
"""
    Viết 1 hàm nhận tham số đầu vào là 1 chuỗi ký tự bất kỳ,
    hãy loại bỏ toàn bộ các dấu câu cũng như ký tự đặc biệt
    khỏi chuỗi ký tự đó và trả về kết quả
"""
# from string import punctuation
#
#
# def remove_punctuations(text, punctuation):
#     for special_digits in punctuation:
#         if special_digits in text:
#             text = text.replace(special_digits, "")
#     print(text)
#
#
# # print(punctuation)
# text = """
#     Maya Angelo said, "If you don't like something, change it.
#     If you can't change it, change your attitude."
# """
#
# print(remove_punctuations(text, punctuation))

# bt5
"""
    Viết 1 hàm nhận tham số đầu vào là 1 chuỗi ký tự bất kỳ,
    đếm và trả về số lượng nguyên âm trong chuỗi đó
"""
# text = "Today is a beautiful day"
# def count_letter(text):
#     count = 0
#     check_list = ["u", "e", "o", "a", "i"]
#     for letter_digits in text:
#         if letter_digits in check_list :
#             count += 1
#     return  count
#
# print(count_letter(text))

# bt6 con y thu 2 chua giai quyet duoc

"""
    Viết 1 hàm nhận tham số đầu vào là 1 chuỗi ký tự bất kỳ,
    trả về ký tự xuất hiện nhiều nhất trong chuỗi cùng với số
    lần ký tu đó xuất hiện(không tính ký tự khoảng trắng,
    không phân biệt chữ biết hoa chữ viết thường)
"""

# text = "Today is a beautiful day. Everything will be better"
# from math import inf
# def get_most_frequent_char(text, inf):
#     max_digits = -inf
#     dict = {}
#     for letter_digits in text.lower():
#         if letter_digits  in dict.keys() and letter_digits != ' ':
#             dict[letter_digits] += 1
#         if letter_digits not in dict.keys() and letter_digits != ' ':
#             dict[letter_digits] = 1
#
#     return dict
#
# print(get_most_frequent_char(text, inf))


# bt7
"""
    Viết 1 hàm nhận tham số đầu vào là 1 chuỗi ký tự bất kỳ,
    trả về số lần 1 ký tự lặp lại liên tiếp cho đến khi ký tự
    đó thay đổi
    Ví dụ, với input đầu vào là chuỗi "aabbbaccba"
    Output là [2, 3, 1, 2, 1, 1]
"""


# def get_frequences(text):
#     repeat_words_list = []
#     count_a = 0
#     count_b = 0
#     count_c = 0
#     for repeat_words in text:
#         if repeat_words == "a":
#             count_a += 1
#             repeat_words_list.append(count_a)
#         if repeat_words == "b":
#             count_b += 1
#             repeat_words_list.append(count_b)
#         if repeat_words == "c":
#             count_c += 1
#             repeat_words_list.append(count_c)
#
#
#     return repeat_words_list
#
#
#
# text = "aabbbaccba"
# print(get_frequences(text))


# bt8:
"""
    Yêu cầu người dùng nhập vào 1 chuỗi ký tự bất kỳ
    Kiểm tra xem chuỗi đó có phải là 1 palindrome hay không
    Định nghĩa palindrome: 1 palindrome là 1 từ hoặc số mà
    nếu từ hoặc số đó giữ nguyên giá trị bất kể đọc từ
    trái sang phải hay đọc từ phải sang trái
"""
# n = input("Enter a string/number: ")
# def checking_panlindrome(n):
#     n_str = str(n)
#     if n_str == n_str[::-1]:
#         print("is a palindrome")
#     else:
#         print("is not a palindrome")
#
# print(checking_panlindrome(n))

# Ex1: Write a program to count positive and negative numbers in a list
# data1 = [-10, -21, -4, -45, -66, 93, 11, -4, -6, 12, 11, 4]
#
# def classification_num(data1):
#     positive_num = 0
#     negative_num = 0
#     for num in data1:
#         if int(num) > 0:
#             positive_num += 1
#         else:
#             negative_num += 1
#
#     return print("Total positive number :", positive_num, "\nTotal negative number :", negative_num)
#
# print(classification_num(data1))

# Ex2: Given a list, extract all elements whose frequency is greater than k.
# data2 = [4, 6, 4, 3, 3, 4, 3, 4, 3, 8]
# k = 3
#
# def frequency_greater_than_k(data2, k):
#     new_list = []
#     for num in data2:
#         if int(num) > k:
#             new_list.append(num)
#
#     return new_list
#
# print(frequency_greater_than_k(data2, k))


# Ex3: find the strongest neighbour. Given an array of N positive integers.
# The task is to find the maximum for every adjacent pair in the array.
# data3 = [4, 5, 6, 7, 3, 9, 11, 2, 10]
#
# def find_the_maximum_for_every_adjacent_pair_in_the_array(data3):
#     new_list = []
#     for num in range(len(data3) - 1):
#         new_list.append(max(data3[num], data3[num+1]))
#     return new_list
#
# print(find_the_maximum_for_every_adjacent_pair_in_the_array(data3))


# Ex4: print all Possible Combinations from the three Digits
# import itertools
#
# data4 = [1, 2, 3]  # Replace with your desired three digits
#
# # Generate all permutations of length 3 from the given digits
# permutations_list = list(itertools.permutations(data4, 3))
#
# print("All possible three-digit combinations (permutations):")
# for combo in permutations_list:
#     print(list(combo))

"""import itertools : nhap module itertools cung cap cac ham de tao trinh lap
itertools.permutations(data4, 3)): ham tao ra tat ca cac sap xep co thu tu (hoan vi) co do dai 3 digits tu data4 , no tra ve 1 loops
sau do bien ham tren thanh list va gan cho no 1 bien 
sau do se dung vong lap for de duyet cac phan tu trong list do , va in ra man hinh ket qua dang list 
"""



# Ex5: Given two matrices (2 nested lists), the task is to write a Python program
# to add elements to each row from initial matrix.
# For example: Input : test_list1 = [[4, 3, 5,], [1, 2, 3], [3, 7, 4]], test_list2 = [[1], [9], [8]]
# Output : [[4, 3, 5, 1], [1, 2, 3, 9], [3, 7, 4, 8]]
# data5_list1 = [[4, 3, 5], [1, 2, 3], [3, 7, 4]]
# data5_list2 = [[1, 3], [9, 3, 5, 7], [8]]
#
# def mix_matrix(data5_list1, data5_list2):
#     for i in range(len(data5_list1)):
#         data5_list1[i] = data5_list1[i] + data5_list2[i]
#
#     return data5_list1
#
#
# print(mix_matrix(data5_list1, data5_list2))

# Ex6:  Write a program which will find all such numbers which are divisible by 7
# but are not a multiple of 5, between 2000 and 3200 (both included).
# The numbers obtained should be printed in a comma-separated sequence on a single line.

# def number_divisible_7():
#     list=[]
#     for num in range(2000, 3201):
#         if num % 7 == 0 and num % 5 != 0:
#             list.append(num)
#     new_list = ", ".join(map(str, list))
#     return new_list
#
# print(number_divisible_7())


# Ex7: Write a program, which will find all such numbers between 1000 and 3000 (both included) such that each digit of the number is an even number.
# The numbers obtained should be printed in a comma-separated sequence on a single line.

# def even_number():
#     list =[]
#     for num in range(1000, 3001):
#         if num % 2 == 0:
#             list.append(num)
#
#     list = ", ".join(map(str, list))
#     return list
#
# print(even_number())




# Ex8: Let user type 2 words in English as input. Print out the output
# which is the shortest chain according to the following rules:
# - Each word in the chain has at least 3 letters
# - The 2 input words from user will be used as the first and the last words of the chain
# - 2 last letters of 1 word will be the same as 2 first letters of the next word in the chain
# - All the words are from the file wordsEn.txt
# - If there are multiple shortest chains, return any of them is sufficient


