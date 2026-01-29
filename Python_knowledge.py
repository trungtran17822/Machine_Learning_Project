# a = 1
# b= "hello"
# b=True
# print(b)
# print(type(b))
# Toan tử số học
"""
phép chia /
phép chia nguyên //
phép chia lấy dư %
lũy thừa **

Toán tử logic
bao gồm 3 dạng and, or, not
not: phủ định lại toán tử, ví dụ 5>4 nhưng not(5>4) ra kết quả là false
toán tử thành viên: kiểm tra 1 giá trị có nằm trong 1 list giá trị hay không
bao gồm 2 dạng : in và not in
Toán tử với bit

6 dạng toán tử phổ biến : toán tử số học, toán tử logic, toán tử so sánh, toán tử bit, toán tử thành viên, toán tử gán
toán tử số học : + - * / // % **
toán tử logic: and, not, or
toán tử so sánh: < > <= >= !=
toán tử bit cái này dùng nhiều trong lĩnh vực điện
toán tử thành viên: in, not in
toán tử gán: a = b , a == 0, a+=b có nghĩa là a = a+b,tương tụ với các dấu còn lại
Thứ tự ưu tiên của toán tử

"""
from itertools import count
from time import process_time_ns

# from calendar import month
# from time import process_time_ns
# from turtledemo.penrose import inflatedart

# câu lệnh pass
# a = 4
# if a > 3:
#     pass
# print("Next")

# moojt bieu thuc giong voi if.. else la match..case , match..case it duoc su dung vi no la phien ban moi nen it nguoi dung
# day = "Monday"
# match day:
#     case "Monday":
#         print("Today is Monday")
#     case " Tuesday":
#         print("Today is Tuesday")
#     case _:
#         print("Another day")

"""
bieu thuc if rut gon, truong hop nay chi su dunng khi khoi lenh trong if co dung mot khoi lenh 1 dong
vi du
Cach viet thong thuong
a = 5 
if a > 3:
    print("Correct")

Trong if chi co dung mot khoi lenh 1 dong nen ta co the viet rut gon la
a = 5
if a > 3: print("Correct")
"""

"""
Toan tu 3 ngoi ( ternary operator ) dung de gan gia tri cho bien
a = 5
if a % 2 == 0:
    number = "Even"
else:
    number = "Odd"

Tuy nhien co the viet gon theo hinh thuc sau 
a = 5
number = "Even" if a % 2 == 0 else "Odd"
"""

"""
Bieu thuc if long nhau ( Nested if statement )
Trong code truong hop nao nhieu dieu kien hon se xet truoc sau do moi den cac truong hop it dieu kien hon

"""

# bt tren lop
# bai 1 : Nam nhuan
# year = int(input("Nhap so nam vao day : "))
# month = int(input("Nhap so thang vao day : "))
# if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#     if month == 2:
#         print("Thang 2 co 29 ngay")
#         print("Nam nhuan")
#     elif month in [1,3,5,7,8,10,12]:
#         print("Thang co 31 ngay")
#         print("Nam nhuan")
#     elif month in [4, 6, 9, 11]:
#         print("Thang co 30 ngay ")
#         print("Nam nhuan")
# else:
#     if month in [1, 3, 5, 7, 8, 10, 12]:
#         print("Thang co 31 ngay")
#         print("Nam khong nhuan")
#     elif month in [4, 6, 9, 11]:
#         print("Thang co 30 ngay ")
#         print("Nam khong nhuan")
#     elif month == 2:
#         print("Thang 2 co 28 ngay")
#         print("Nam khong nhuan")

# bai 2 : Tim nghiem cua phuong trình bậc 2
# import math
# a = float(input("Enter a: "))
# b = float(input("Enter b: "))
# c = float(input("Enter c: "))
# delta = b**2 - 4*a*c
# x1 = (-b + math.sqrt(delta))/(2*a)
# x2 = (-b - math.sqrt(delta))/(2*a)
# if a == 0 :
#     if b == 0 and c == 0:
#         print(" Phuong trinh co vo so nghiem")
#     if b == 0 and c != 0:
#         print(" Phuong trinh vo nghiem")
#     else:
#         print("Phuong trinh co 1 nghiem x = ", -c / b)
# else:
#     if delta <= 0:
#         print("Phuong trinh vo nghiem")
#     elif delta == 0:
#         print("phuong trinh co nghiem kep x1, x2 =" , x1)
#     elif delta > 0:
#         print("Phuong trinh co hai nghiem rieng biet", "x1 = ", x1, "x2 = ", x2)

# BT3: Tam giác
import math

# a = int(input("Enter a: "))
# b = int(input("Enter b: "))
# c = int(input("Enter c: "))
# if ( a + b > c ) and ( a + c > b) and ( b + c > a) and ( a,b,c > 0):
#     print("Triangle")
#     if ( a ==  b == c):
#         print("Tam giac deu")
#     elif ( a == b ) or ( a == c) or ( b == c):
#         print("Tam giac can")
#         if ( a**2 == b**2 + c**2) or ( b**2 == a**2 + c**2) or ( c**2 == b**2 + a**2):
#             print("Taam giac vuong can")
#     elif ( a**2 == b**2 + c**2) or ( b**2 == a**2 + c**2) or ( c**2 == b**2 + a**2) :
#         print("Tam giac vuong")
#
#     # p = (a + b + c)/2
#     # S = (p * (p - a)*(p - b)*(p - c))**0.5
#     # print("S = ", S)
#     if (c**2 > a**2 + b**2) or (b**2 > a**2 + c**2) or (a**2 > c**2 + b**2): #Cách xác định tam giác có góc tù là a**2 + b**2 < c**2 , giả sử c là cạnh lớn nhất của tam giác
#         print("Tam giac co goc tu")
#     else:
#         print("Tam giac khong co goc tu")
# else:
#     print("khong phai tam giac")


"""
Vòng lặp while : lặp đi lặp lại một công việc nào đó cho đến khi thỏa mãn điều kiện, vòng lặp while hoạt động theo mô hình kiểm tra trước rồi thực hiện sau, còn lặp do...while trong C là thực hiện trước rồi kiểm tra sau
hàm range()
range( begin, end, step ) kết quả trả về là các số tự nhiên
ví dụ : range (1, 10, 2) -> 1,3,5,7,9 con số bắt đầu là 1, kết thúc là 10 khoảng cách giữa các giá trị là 2
không khai báo step thì step mặc định là 1
Nếu không khai báo begin thì sẽ trả về kết quả mà giá trị cuối cùng sẽ trước giá trị end , nếu end là 10 thì giá trị trước nó là 9
Nếu giá trị begin lớn hơn end thì step phải là số âm
Vòng lặp for: 
sự khác nhau giữa vòng lặp for và while, với vòng lặp for sẽ được biết trước số lượng bước lặp trước khi chương trình chạy, còn vòng lặp while thì không biết trước
câu lệnh break : thoát ra khỏi vòng lặp chứa nó ngay lập tức 
câu lệnh continue: câu lệnh giúp nhảy sớm đến bước lặp tiếp theo, có nghĩa là nếu trong một str "HIPHOP NEVER DIE" có một giá trị nằm trong trong str này và giá trị đó 
được gán bằng E: char = "E" thì khi chạy vòng lặp, kết quả vẫn sẽ hiển thị từng giá trị một tuy nhiên khi đến giá trị "E" thì câu lệnh continue sẽ nhảy luôn đến vòng lặp sau 
và không hiển thị giá trị "E" đó nữa
Sự khác biệt của câu lệnh break và câu lệnh continue là : Break sẽ dừng chương trình ngay lập tức nếu điều kiện sai, continue sẽ bỏ qua và chạy tiếp vòng lặp tiếp theo
Vòng lặp for..else và vòng lặp while...else: nó sẽ kết thúc vòng lặp một cách bình thường mà không có sự can thiệp của câu lệnh break
Ít khi dùng for...else và while...else
Vòng lặp lồng nhau 

"""
# BT1  cách kiểm tra một số có phải số nguyên tố hay không thì cần chứng mình số đó chỉ chia hết cho 1 và chính nó, kiểm tra bằng thuật toán, kiểm tra từ 2 đến căn bậc 2 của n
# n = int(input("Enter n: "))
# if n < 2:
#     print(n, " is composite number")
# else:
#     for i in range(2, int(n**0.5)+1):
#         if n % i == 0:
#             print(n, "khong phai so nguyen to")
#             break
#         else:
#             print("La so nguyen to")
#             break
# cach cua anh Viet
# n = int(input("Enter n: "))
# if n < 2:
#     print(n, " is composite number")
# else:
#     for i in range(2, int(n**0.5)+1):
#         if n % i == 0:
#             print(n, "khong phai so nguyen to")
#             break
#     else:
#         print(n, "La so nguyen to")

# trong số nguyên tố, ước chung lớn nhất có thể xét là n/2 , không thể có giá trị nào vượt qua đc, tuy nhiên nếu để sử dụng trong thuật toán thì giá trị hơi thừa
# nên chúng ta chỉ dùng sqrt(n) là đủ
"""Trong toán học nếu một số bằng tích của hai số thì căn bậc hai của số ban đầu sẽ nhỏ hơn một số và lớn hơn một số ( một số = hai ước nhân với nhau )
ví dụ : 10 = 2 * 5 => căn 10 sẽ lớn hơn 2 và nhỏ hơn 5 
"""

# BT2
# Bai chữa
# n = int(input("Enter n: "))
# result = 1
# if n == 0:
#     print("Khong hop le")
# else:
#     for i in range (1,n+1):
#         result *=i
#     print("Total: ", result)

# bai chua
# n = int(input("Enter n: "))
# gt = 1
# while n > 1:
#     gt = gt*n
#     n-=1
# print(gt)
"""bài ở đây dung vòng lặp while, sau khi nhập n từ bàn phím vào thì sẽ gán biến gt bằng n , n -=1 , trong vòng lặp while sẽ cần có điều kiện là n>1, sau đó sẽ là khối lệnh
gt = gt*n đi kèm là n-=1 , có nghĩ là gt sẽ nhân với n giảm dần"""

"""Dãy số Fibonacy
dãy số Fibo là dãy số có thể bắt đầu bằng 0,1 hoặc 1,1, và các giá trị sau đó thì sẽ bằng tổng của hai số liền trước
"""

# BT3
# num = int(input("Enter number :"))
# num0 = 1
# num1 = 1
# num2 = 2
# print(num0)
# print(num1)
# print(num2)
# for i in range(2, num-1):
#     num0 = num1
#     num1 = num2
#     num2 = num1 + num0
#     print(num2)

# num = int(input("Enter number :"))
# n0 = 1
# n1 = 1
# for i in range (num):
#     print(n0)
#     new_n = n0 + n1
#     n0 = n1
#     n1 = new_n
# trong vòng lặp trên i không có giá trị và k được dùng , trong bài này là muốn lặp một cái gì đó n lần , tuy nhiên không cần sử dụng đến biến nào cả nên có thể để là
# underscore "_"

# BT4 nhap vao so n kiem tra xem no co phai so Amstrong khong
# n = int(input("Enter n: "))
# num_digits = len(str(n))
# total = 0
# while n > 0:               # day la cach nang cao hon
#     digits = n % 10       #chia so n 10 lay phan du roi in ra man hinh
#     print(digits)
#     n = n // 10           #sau do chia lay phan nguyen de thuc hien tiep vong lap cho den khi ra so cuoi cung

# cach don gian hon bien doi ve dang str
# n = int(input("Enter n: "))
# num_digits = len(str(n))
# total = 0
# for digits in str(n):
#     total += int(digits)**num_digits
# if n == total:
#     print("Phai")
# else:
#     print("khong phai")

# bai nang cao hon,hien thi ra tat ca cac so Amstrong nho hon so n
# n = int(input("Enter number: "))
# for number in range(1, n+1):
#     num_digits = len(str(number))
#     total = 0
#     for digits in str(number):
#         total += int(digits) ** num_digits
#     if number == total:
#             print(number, "Phai")
# else:
#     print("khong phai")
"""Đã hiểu"""

# BT 5: convert binary to decimal
# hệ nhị phân là máy đọc được , hệ thập phân là con người hiểu được, heej thập lục phân bao gồm cả chữ và số
# bài chữa
# n = int(input("Enter binary number: "))
# sum = 0
# head = 0
# while n != 0: # minh bảo là chuyển đổi nhị phân sang thập phân thì giá trị nhập vào không được  = 0
#     k = n % 10 # bóc tách từng số ra một
#     n = n // 10 # bóc tách từng số ra một
#     sum = sum + k * (2 ** head) # ở đây hàm sum mới  = sum cũ cộng với giá trị vừa tách nhân với hai mũ vị trí
#     head += 1
# print(sum)
"""cách của anh Việt
giải thích: sau khi nhập n từ bàn phím vào , n không được ép kiểu int nên sẽ mặc định ở dạng str, sau đó cần gán biến number_digits để xem độ dài của n là bao nhiêu
vì chuyển từ nhị phân sang thập phân nên decimal sẽ đặt bằng 0 biến count là số mũ hay còn gọi là vị trí của từng phần tử trong n.Sau đó sẽ xét vòng lặp for digit trong n 
ở đây decimal_number sẽ được gán tăng dần với hàm digit nhân với 2 mũ độ dài của n - số mũ ban đầu, đi kèm đó là số mũ sẽ tăng dần lên và từ đó sẽ giải quyết bài toán"""
# n = input("Enter binary number: ")
# number_digits = len(n)
# decimal_number = 0
# count = 1
# for digits in n:
#     decimal_number += int(digits) * 2**(number_digits - count)
#     count += 1
# print(decimal_number)

"""Hàm enumerate giúp hiển thị vị trí phần tử trong chuỗi hoặc list 
ví dụ"""
# n = "abcgfgogjo"
# for index, i in enumerate(n):
#     print(index, i)

# bản update khi dùng hàm enumarate
# n = input("Enter binary number: ")
# number_digits = len(n)
# decimal_number = 0
# for index, digits in enumerate(n) :
#     decimal_number += int(digits) * 2**(number_digits - index - 1) # tại sao number_digits - index - 1: giả sử number_digits = 4 , index của phần tử đầu tiên = 0, 1,2 nếu làm như này sẽ không cần biến đếm bên ngoài
# print(decimal_number)

# BT7: tìm max min của một dãy  số
number = [3, -3, 1, 4, 5, 9, 4, -2, 4, -1, -10, 9, -1, -2, -4, -5, 9, -20, 10, 100]
# print(max(number))
# print(min(number))
"""sử dụng hàm inf trong thư viện math"""
# from math import inf
# min_number = inf
# max_number = - inf
# for i in number:
#     if  i < min_number:
#         min_number = i
#     if i > max_number:
#         max_number = i
# print("Max", max_number)
# print("Min", min_number )
""" bài toàn ở đây là gắn biến min_number bằng dương vô cùng và max_number bằng âm vô cùng sau đó đi xét từng phần tử trong chuỗi, 
nếu phần tử bé hơn min thì min sẽ được gán bằng giá trị đó tương tự nếu có phần từ lớn hơn max  thì max sẽ được gán giá trị đó, vòng lặp sẽ kết thúc
khi có kết quả cuối cùng"""

# Buổi học 4: hàm (function)
"""
Tác dụng khi sử dụng hàm trong code: có thể sử dụng lại nhiều lần, giúp code gọn và dễ học hơn, dễ sửa nếu xảy ra sai sót
bất lợi khi k dùng hàm: khó viết code chính xác trong dự án lớn, khó debug, khó mở rộng chương trình 
các loại hàm: hàm thư viện và hàm người dùng định nghĩa 
hàm thư viện đã được xây dựng sẵn chỉ việc gọi ra dùng không cần code lại
hàm người dùng tự định nghĩa: là khi có một task mà k có thư viện nào có để có theer giải quyết và người dùng tự tạo ra nó
định nghĩa hàm (function defination)
def function_name([parameters])
parameters là tham số, cái này không bắt buộc, có thể có 1, 2 ,3,..... nhiều tham số hoặc k có cx đc
    statement
    [return values]  , dấu [] có nghĩa là có thể trả về giá trị hoặc k 

gọi hàm , cần gọi đúng tên  và truyên vào đối số
đối số(argument) và tham số(parameters) khác nhau, đối số là khi gọi hàm sau đó truyền đối số để thực hiện, tham số được định địanh nghĩa trong hàm 
khi gọi hàm cần chú ý hàm có tham số gì hay không để còn truyền đối số vào , thứ 2 là hàm có trả về giá trị gì không
các loại đối số có trong Python 
có 5 kiểu đối số trong Python: 
3 kiểu hay dùng nhất :
- Positional Arguments : đối số vị trí
- Keyword Arguments: đối số từ khóa 
- Default Argument : đối số mặc định 
đặt tên hàm cần có ý nghĩa
1. Đối số vị trí 
là giá trị của đối số sẽ tương ứng với tham số được khai báo 
các đối số cần được truyền vào đúng giá trị, đúng vị trí với tham số 

2. Đối số từ khóa 
Để tránh cho đối số vị trí bị sai, các thứ tự ở đây k còn quan trọng mà chúng được match với nhau bằng tên chứ kp vị trí 

chúng ta có thể kết hợp cả đối số vị trí và đối số từ khóa 
Lưu ý khi sử dụng dạng kết hợp thì cần đưa ra hết đối số vị trí lên trước sau đó mới đến đối số từ khóa , đối số vị trí nằm hết bên trái, đối số từ khóa nằm bên phải 

3. Đối số mặc định 
khi định nghĩa hàm, chúng ta cài vào và không cho đối số vào thì nó sẽ nhận giá trị ban đầu/ mặc định khi khởi tạo tham số 
"""

# # VD: đối số vị trí
# def func(name, job):
#     print(name, "is a ", job)
#
# func("Bob", "developer")
#
# # VD: đối số từ khóa
# def func(name, job):
#     print(name, " is a ", job)
#
# func(name="Bob", job="developer")
#
# # VD: đối số mặc định
# def func(name, job="Developer"):
#     print(name, "is a", job)

# func("Bob", "manager")   # đây là khi truyền đối số mới vào và hàm sẽ hieenr thị ra giá trị đối số mới
# func("Bob")  # nếu chỉ ghi như này thì hàm chỉ hiển thị ra giá trị đối số mặc định là developer

# def func(name, job, location):
#     print(name, "is a", job, "in", location)
# func("London", "Bob", job="Developer")
# nếu sắp xếp không đúng hoặc thừa giá trị trong một tham số nó sẽ bị lỗi
"""
Giá trị trả về 
hàm có thể trả về 1 hoặc nhiều kết quả hoặc không có kết quả nào, điều đó phụ thuộc vào biến return 
nếu không có giá trị trả về ta không cầngasans biến , tuy nhiên nếu có 1 hoặc nhiều giá trị trả về ta cần gán số biến tương ứng với số kết quả 
"""
"""Chuỗi tài liệu ( Docstring)
nó là dạng comment áp dụng cho hàm , giúp người dùng dễ hiểu 
có 3 kiểu Docstring, nó khá giống nhau chỉ khác mỗi cách viết 
- Kiểu 3 dấu nháy kép
- Kiểu Google
- Kiểu Numpy

1. Chuổi nháy 2 dấu nháy kép : thường được đặt ở dưới định nghĩa hàm 
2. Kiểu Google: sẽ gần như là mô tả chi tiết nội dung của hàm
3. Kiểu Numpy: sẽ đầy đủ hơn kiểu Google
"""
"""
các hàm tích hợp sẵn: print, len, range, str, int , float, type
các hàm liên quan đến số: min( trả về giá trị nhỏ nhất trong 1 danh sách), max ( trả về giá trị lớn nhất trong 1 danh sách),
sorted( sắp xếp danh sách theo thứ tự tăng dần hoặc giảm dần reverse = True là giảm dần, = False là tăng dần ), input, sum, abs( trả về giá trị tuyệt đối của 1 số ),  round( làm tròn 1 số thực đến 2 chữ số phần thập phân )
 Thư viện khác module, math là module kp thư viện , module là tập hợp của các hàm và có thể sử dụng được , thư viện là tập hojpw của các module
 một vài giá trị hằng số trong module math: e, pi, tau, inf, nan
 một vài hàm trong moodule toán: sqrt, pow ( lũy thừa), log(trả về số loga tự nhiên của 1 số ), log2( trả về log 2 tự nhiên của 1 số ), log10(trả về log10 tự nhiên của 1 số )
 exp( trả về giá trị mũ với cơ số tự nhiên của 1 số)
 randint(trả về 1 số tư nhiên ngẫu nhiên nằm giữa hai số ( bao gồm cả 2 đầu )) : hay đưuọc sử dụng code game, random(trả về 1 số thự ngẫu nhiên nằm giữa 0.0 và 1.0)
 choice( trả 1 phàn tử ngẫu nhiên trong danh sách ), suffle( trộn ngẫu nhiên 1 danh sách )
"""

# BTVD: viet ham tinh va tra ve khoang cach giuwx 2 diem
# from math import sqrt, pow
# def input_point(xa, ya, za, xb, yb, zb):
#     A: (xa, ya, za)
#     B: (xb, yb, zb)
#     return (sqrt(pow(xb-xa, 2)+pow(yb-ya, 2)+pow(zb-za, 2)))
# xa = 1
# xb = 3
# ya = 2
# yb = 6
# za = 10
# zb = 3
# result = input_point(xa, ya, za, xb, yb, zb)
# print(result)
#  cach tren de suy nghi tiep

# cach cua anh Viet
# from math import sqrt, pow
# def caculator_distance(a, b):
#     """
#
#     Parameters
#     ----------
#     a
#     b
#
#     Returns
#     -------
#
#     """
#     xa, ya, za = a
#     xb, yb, zb = b
#     caculator_result = sqrt(pow(xb - xa, 2) + pow(yb - ya, 2) + pow(zb - za, 2))
#     return caculator_result
# a = (1, 4, 6)
# b = (5, 7, 8)
# result = caculator_distance(a, b)
# print(result)
# can khai bao mot bien ben ngoai = ham di kem gia tri doi so, roi print la ra

# bai mau cua mot anh trong lop hoc
# from math import sqrt, pow
# def caculator_distance(a, b):
#     distance = 0.0
#     for i in range(len(a)):
#         distance += pow(b[i] - a[i])
#     return sqrt(distance)
# a = (11, 2, 3)
# b = (3, 5, 7)
# result = caculator_distance(a, b)
# print(result)

# tupper: chuoi phan tu
"""
chung ta co the su dung tupper de co the duyet va hien thi ra cac phan tu cung vi tri o trong nhieu list khac nhau
"""
# VD
# a = [1, 3, 4, 5, 6, 7, 8]
# b = [13, 44, 15, 55, 67, 78, 80 ]
# for i in range(len(a)):
#     print(a[i], b[i])

"""
Tuy nhien chung ta co the co mot cach ngan gon hon la su dung ham zip, zip se nha cac chuoi co cung so luong phan tu, va sau moi lan duyet se hien thi ra man hinh
cac phan tu o vi tri tuong ung, neu cac chuoi khong co cung so luong phan tu thi zip se chi duyet va hien thi ra man hinh cac pha tu o trong chuoi co it phan tu nhat
"""
# VD
# a = [1, 3, 4, 5, 6, 7, 8]
# b = [13, 44, 15, 55, 67, 78 ]
# c = ["a", "b", "c", "d", "e", "g", "h", "i"]
# for i, j, k in zip(a, b, c):
#     print(i, j, k)
#

"""
Cau truc du lieu
4 kieu cau truc du lieu pho bien trong Python 
List
Dictionary :
Tuple:
Set( tap hop ):

List la 1 chuoi cac phan tu, co cac tinh chat
Co thu tu: thu tu cua cac phan tu la cac thu tu duoc gan trong list
Duoc truy cap boi cac chi so (index): cac phan tu cua list co the duoc truy cap boi chi so cua chung
Chua bat ky doi tuong nao: string, number, list, cac cau truc du lieu khac
Kha bien ( thay doi duoc ): co the thay doi ( them , sua, xoa, cap nhat) bat ki gia tri nao, luc nao cung duoc

cach khai bao list: list co the khai bao theo nhieu cach tuy thuoc vao nhiem vu can lam 
list rong : data =[]
list chi so nguyen : data = [1,2,3,4]
list chi chuoi : data = ["banana" , "apple", "fruit"]
list hon hop : data = [1, 5.0, "Monday", [1,12,5,6]]
list co cac gia tri giong nhau : data = [5]*6     => ket qua la [5, 5, 5, 5, 5, 5]
bien doi mot chuoi thanh list: data = list("abc")   => data = ["a", "b", "c"]
list long nhau: data = [[1, 2, 3], ["banana", "apple"]]

Truy cap phan tu trong list
co the duoc coi la moi quan he giua index vaf value , moi quan he nay duoc goi la anh xa( mapping) 
chung ta co the truy cap vao gia tri cua phan tu do thong qua chi so cua phan tu duoc gioi han trong cap ngoac vuong 
co hai cach danh chi so (index)
chieu xuoi (indexing): tu trai qua phai va no se theo chieu duong tuy nhien chi so bat dau se la 0 
chieu nguoc (negative indexing): tu phai qua trai va no se theo chieu am tuy nhien chi so bat dau se la -1
thuong chung ta chi su dung negative indexing khi chung ta muon truy cap vao cac gia tri o gan cuoi 
se hien thi index error neu index nam ngoai pham vi cua list 
Thay doi gia tri cua phan tu trong list
truy cap phan tu o vi tri nao xong cho bang gia tri moi la xong
cach truy cap phan tu trong nested list( list long nhau ) 
chung ta se truy cap vao phan lon o trong list lon, trong phan tu lon se chua phan tu nho dau tien, truy cap vao phan tu nho do va truy cap vao phan tu nho hon 
VD: data= [["a", "b"}, ["eee", "fff"], ["ccc", "ddd"]]
print(data[1][1]) se co ket qua = "fff"

cat list( slice list) se gan giong voi ham range()
list_name[begin: end: step] end o day se la phan tu truoc phan tu cuoi cung
ket qua cua slice list cung la list
VD: list_nem = ["red", "green", "blue", "gray", "yellow"]
print(list_name[1:4])
ket qua la green, blue, gray
khuyet end => lay het
: => lay het

neu ghi la print(data[50])
ma trong list khong co gia tri o vi tri 50 thi se bao loi, con neu ghi la print(data[:50]) day la indexing thi no se hien thi tat ca phan tu trong list ra
print(data[::-1]) duoc su dung pho bien de co the dao nguoc 1 chuoi/list
them phan tu vao list
se dung ham insert 
cau truc: list_name.insert(index, item) , ham insert se khong tra ve gia tri gi ca ma no la inplace function 
"""
# a = [4]
# a = a * 6
# print(a) phan lon cac ham trong python se lam nhu nay neu lam nhu nay se co ket qua tra ve cho ham
"""
tuy nhien trong python lai co inplace function, se truc tiep thuc hien cac phep toan thay doi input luon va khong tra ve cai gi ca, thuc hien xong se cap nhat ngay len cho input
thuc te ham insert it duoc dung 
ham duoc dung nhieu
append: chenn phan tu vao vi tri cuoi cung cua list
cau truc list_name.append(item)

extend(): no cung chen phan tu vao cuoi list giong append tuy nhien, hai cau truc nay lai co su khac nhau 
cau truc cua extend: list_name.extend(iterable) : iterable la doi tuong ma ta co the duyet qua cac phan tu cua no, co the goi nom na la mot chuoi khac 

diem khac nhau cua hai ham nay 
append: se chen cac phan tu moi vao cuoi cua list tuy nhien neu ta co doan code nhu nay : 
data = [90, 59, 39 ,30]
data.append([10, 29, 40]) thi se ra ket qua la [90, 59, 39, 30, [10, 29, 40]] va ca cum [10, 29, 40] se duoc coi la mot phan tu va o vi tri thu 4

extend: se chen cac phan tu moi vao cuoi cua list tuy nhien extend se duyet qua tung phan tu trong iterable sau do moi in vao trong list va moi phan tu do se la phan tu rieng biet
data = [90, 59, 39 ,30]
data.extend([10, 29, 40]) ket qua o day la [90, 59, 39, 30, 90, 59, 39,40] o day tung phan ty moi duoc dua vao se duoc duyet ra va se co vi tri rieng

co mot cach khac la dung toan tu cong, binh thuong neu dung toan tu cong cho hai so a + b thi ket qua se la sum cua hai so
tuy nhien neu su dung toan tu cong cho list thi se la ghep hai list lai voi nhau 

Xoa phan tu khoi list
cau truc: list_name.pop(index) day cung la inplace function
xoa phan tu tai vi tri index ra khoi list 
o day se co gia tri trar ve, do la phan tu chung ta vua xoa di
data = [2, 4, 6]
remove_item = data.pop[1]
print(data) = [2, 6]
print(remove_item) = 4 

cach hai de xoa phan tu khoi list la dung del
cau truc : del list_name[index]
xoa phan tu tai vi tri index khoi list
muon xoa nhieu phan tu thi ket hop dung slicing  
VD: remove_item = data[1:2]
print(remove_item) = 4, 6

Ham remove
cau truc: List_name.remove(item)
xoa phan tu trong list
ham remove khac ham pop la ham pop se xoa phan tu dua vao index con remove xoa phan tu dua vao item 
neu remove phai mot item khong co trong list thi se bao loi va cac cau lenh sau do se khong duoc thuc hien 
neu muon tranh viec remove nham mot phan tu khong ton tai trong list ma code van chay duoc thi nen kiem tra lai trong list co gia tri nao nhu the hay khong neu co thi
moi remove con khong thi thoi de tranh tinh trang bao loi

ham clear() : xoa het cac phan tu trong list
cau truc: list_name.clear()

ham len tra ve so phan tu cua list 
Kiem tra mot phan tu co trong list hay khong chung ta co the su dung ham if..else

Tim vi tri cua mot phan tu trong list ( ham nay dung nhieu trong data machine) 
cau truc: list_name.index(item)
ket qua se la vi tri trong phan tu do trong list, tuy nhien neu co nhieu phan tu do o nhieu vi tri khac nhau thi chi tra ve vi tri phan tu  dau tien 

Duyet qua cac phan tu , su dung vong lap 

Dao nguoc thu tu trong list 
cau truc : list_name.reverse() ham nay cung la inplace function

cach khac cua reverse la dung reverse + slicing 
co the dung ham sort
cau truc: list_name.sort()
thuong sort se la sap xep theo thu tu tang dan
co the dung sort trong list hoac co the dung ham co san la sorted(pugin function): day la ham co san cua Python 
sort la ham co san cua list, con sorted la ham co san cua Python 

Dem so lan phan tu xuat hien trong list
cau truc: List_name.count(value)
se in ra gia tri da xuat hien bao nhieu lan trong list 

"""

# BTVD:
# bai chua cua anh Viet
# def change_position(array, k):
#     num_element = len(array)
#     new_array = [0]*num_element
#     for i in range(num_element):
#         new_array[i] = array[(i+2) % num_element]  # chia lay du , neu bi qua do dai thi chi lay phan du, dam bao ket qua la mot so trong khoang tu 0 den 5, chia lay du la a % b  => so du luc nao cung tu 0 den b-1
#
#     return new_array
#
# data = [1, 2, 3, 4, 5, 6, 7, 8]
# k = 2
# result = change_position(data, k)
# print(result)

# Buoi 6: Function
# Voi bai tap ve ham cua buoi truoc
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
# truong hop hai ma tran khong cong duoc voi nhau la khi hai ma tran khong cung so luong phan tu, hay con goi la kich thuoc khac nhau,
# cach 1
# def add_matrix(mat1, mat2):
#     #check if two matrix could be added
#     if (len(mat1) != len(mat2)) or (len(mat1[0]) != len(mat2)):
#         return 0
#     #initialize row matrix
#     result = []
#     for i in range(len(mat1)):
#         row_result_matrix = [0] * len(mat1[0])
#         result.append(row_result_matrix) #inplace function
#     for i in range(len(mat1)):
#         for j in range(len(mat1[0])):
#             result[i][j] = mat1[i][j] + mat2[i][j]
#     return result
#
#
# mat1 = [
#         [1, 2, 3, 5],
#         [4, 5, 6, 6],
#         [7, 8, 9, 9],
#         [3, 2, 1, 5]
# ]
# mat2 = [
#         [9, 8, 7, 5],
#         [6, 5, 4, 5],
#         [3, 2, 1, 5],
#         [3, 2, 1, 5]
# ]
#
# sum_matrix = add_matrix(mat1, mat2)
# print(sum_matrix)
# tuy nhien cach nay hoi dai va ton bo nho
# cach ngan hon,tu lam
# def add_matrices(mat1, mat2):
#     if len(mat1) != len(mat2) or len(mat1[0]) != len(mat2):
#         return 0
#     for i in range(len(mat1)):
#         for j in range(len(mat1[0])):
#             mat1[i][j] = mat1[i][j] + mat2[i][j]
#     return mat1
#
# mat1 = [
#         [1, 2, 3, 5],
#         [4, 5, 6, 6],
#         [7, 8, 9, 9],
#         [3, 2, 1, 5]
# ]
# mat2 = [
#         [9, 8, 7, 5],
#         [6, 5, 4, 5],
#         [3, 2, 1, 5],
#         [3, 2, 1, 5]
# ]
# sum_matrix = add_matrices(mat1, mat2)
# print(sum_matrix)


# def checking_number(n):
#     result = 0
#     while n > 0:
#         num_digits = n % 10
#         n = n // 10
#         result += num_digits ** 2
#         if result == 1:
#             print("Lucky number")
#         else:
#             print("Not lucky number")
#     return result
#
#
#
# n = int(input("Enter a num: "))
# result = checking_number(n)
# print(result)

"""
cach de biet mot so co phai so may man hay khong ( hoac la so co vong lap vo han hay khong )
neu la so may man thi vong lap cua no se rat ngan tuy nhien neu la so co vong lap vo han thi sau moi lan
tinh tong cac gia tri binh phuong se bi lap lai mot lan 
VD: so 36 la so may man 
so 35 khong phai so may man vi no la so co vong lap vo han
happy number( so may man ) = tong cua tung phan tu trong so binh phuong
cach tinh happy number 36 : 
3**2 + 6**2 = 45
trong thuat toan kiem tra mot so co phai la so may man hay khong thi can them mot buoc la kiem tra xem gia tri tong nay da tung 
xuat hien truoc do hay chua , neu da xuat hien thi no khong phai so may man
"""

# number = input("Enter a number: ")
# # number = "33"
# seen_number = []
# while int(number) != 1 and number not in seen_number:
#     seen_number.append(number)
#     print(number)
#     sum_digit = 0
#     for digit in number:
#         sum_digit += int(digit)**2
#     number = str(sum_digit)
# print("---------------------------")
# if int(number) == 1:
#     print("Happy number")
# else:
#     print("Unhappy number")
#

# Bai tiep theo
# Cau truc du lieu Dictionary
"""
Dictionary la mot tap hop cac phan tu(item) Khong co thu tu, duoc luu tru duoi dang cac cap khoa (key) va gia tri (value)
tap hop cua mot phan tu duoc goi la dictionary
dictionary co the duoc coi la anh xa, giua tap hop giua cac key va value
khai bao dictionary
khai bao dictionary rong: data = {}
khai bao mot dictionary voi cac cap key-value: data = {"name": "Viet", "job": "AI engineer", "age":32 }
khai bao mot dictionary voi 1 list cua cac tuples: data = dict([("name", "Viet"), ("job", "AI engineer")])
khai bao mot dictionary voi 1 tuples cua cac list: data = dict((["name", "Viet"]))
tuples: cac phan tu se duoc viet trong cap ngoac ()
lists: cac phan tu se duoc viet trong cap ngoac []
khai bao mot dictionary voi cac so doi la key: data = dict(name = "Viet")
viet nhu tren thi co the hieu parameter la key
tinh chat cua dictionary :
Key phai la duy nhat: 1 key bat ky chi duoc xuat hien dung 1 lan, neu 1 key duoc khai bao nhieu lan, value cuoi cung se duoc hien thi cung voi key do
Key phai bat bien: key cua dictionary phai la bat bien (immutable) , list co the thay doi (mutable) nen khong the su dung lam key
Value khong co gioi han gi: value trong dictionary co the thuoc bat ky kieu du lieu gi, value trong dictionary co the xuat hien nhieu lan  
trong python co mot vai du lieu dang bat bien la : number, string, boolean, tuples
trong python co mot vai du lieu dang kha  bien la: list, dictionary, set

phan biet kha bien (mutable) va bat bien (immutable)
kha bien: la nhung bien co the thay doi gia tri sau khi khoi tao
bat bien: la nhung bien da khoi tao roi thi khong the thay doi gia tri cua bien
VD: a = 5 print(a)
    a = 10 print(a)
o day thi deu su dung bien a tuy nhien gia tri lai khac nhau, theo quy uoc cua python thi number thuoc vao type immutable
thi bien a o day duoc coi la a = 5 la bien cu, va a = 10 la bien moi, sau khi khoi tao xong thi khong the truy cap lai a = 5 nua, neu kiem tra id cua hai bien tren 
thi cung la bien a nhung lai co hai id khac nhau, dieu do chung minh number thuoc vao kieu immutable
bien dang so thi khong the thay doi no duoc chi co the su dung no, nhu ben tren thi cung la bien a nhung voi gia tri khac nhau thi id cua bien do cung khac nhau
con neu muon bien a do van giu nguyen id ban dau thi chi co the su dung bien a de phat trien no nhu kieu cong, tru, nhan, chia,....

co hai truong hop nhu sau
TH1
a = 5
print(id(a))
print(a + 10)
print(id(a))

TH2
a = 5
print(id(a))
a + 10
print(id(a))

o truong hop 1, chung ta chi su dung a de in ra mot ket qua moi va van su dung gia tri a cu, nen id cua a khong thay doi
tuy nhien o truong hop hai chung ta da su dung phep gan, gan a bang mot gia tri moi la a + 10 nen id cua a cu va a moi se khac nhau

"""
# data = {"name": "Viet", "age": 32, "name": "Thang"}
# print(data)
#
# list = [1, 2, 3]
# list.append(5)
# list.extend([10, 20])
#
# a = {"today" : "Monday"}
# a["year"] = 2025
# print(id(a), a)
# o day dictionary la gia tri kha bien co the thay doi gia tri khac voi gia tri ban dau


# Truy cap phan tu trong dictionary
"""
muon truy cap vao mot phan tu trong dictionary thi chung ta can phai truy cap vao key cua chung 
khi truy cap list chung ta se truy cap vao vi tri cua phan tu do con day se la truy cap bang key cua chung 
o vi du ben duoi khi truy cap vao key "name" chung ta se in ra duoc value la Trung , con khi truy cap vao key "location" lai thong bao la loi vi key 
"location" trong dictionary khong ton tai nen khong in duoc value nao ra man hinh
Neu chung ta muon tranh tinh trang loi khi truy cap vao key ma khong ton tai trong dictionary thi chung ta se su dung ham "get" 
no se bo qua dong lenh loi va thuc hien tiep cac cau lenh ben duoi 
"""
# data = {"name" : "Trung", "age" : 23, "job" : "AI engineer"}
# print(data["name"])
# print(data["location"])

# su dung ham get
# print(data.get("name"))
# print(data.get("location"))

"""Them/cap nhat phan tu trong dictionary
cau lenh: dictionary_name[key name] = value
neu key chua ton tai thi code se thuc hien them phan tu moi vao trong dictionary, con neu no la key da ton tai thi se cap nhat phan tu cho dictionary

cach ket hop 2 dict 
new_dict = dict1 | dict2
Xoa phan tu khoi dictionary: su dung ham pop, sau khi xoa se xoa ca key va value
cau lenh : dictionary_name.pop(key_name)
xoa phan tu voi tu khoa key_name khoi dictionary_name

cach khac de xoa phan tu trong dictionary
su dung ham del
cau lenh: del dictionary_name[key_name]

Xoa toan bo phan tu trong dictionary: su dung ham clear
cau lenh: dictionary_name.clear()
ket qua : xoa toan bo phan tu trong dictionary, no cung giong nhu khi moi khoi tao mot dictionary rong 


Muon duyet qua tat cac key, value, item cua dictionary ta co 3 ham tuong ung
Muon tra ve tat ca cac key:  dictionary_name.keys()
Muon tra ve tat ca cac value:  dictionary_name.values()
Muon tra ve tat ca cac item:  dictionary_name.items()

Tinh so phan tu(item) trong dictionary
cau truc: len(dictionary_name)    

Mot kieu du lieu rat de nham voi list la tuple
Tuple co nhieu dac diem rat giong voi list tuy nhien day lai la hai kieu du lieu rat khac nhau 
Tuple la mot tap hojp cac phan tu co thu tu 
Diem giong nhau giua tuple va list: 
- co thu tu: Cac phan tu duoc danh so tu trai sang phai
- chi so: cac phan tu co the truy cap thong qua chi so
- phan tu:  Tuple co the chua bat ky loai du lieu gi

Tuy nhien hai kieu du lieu nay cung co su khac nhau
Tuple thi bat bien: khong the xoa, sua, them, bot cac phan tu ma tuple da dinh nghia ban dau con list thi co the ( list la kha bien )

khai bao tuple
khai bao tuple rong: data = ()
khai bao 1 tuple co gia tri nguyen : data = (1, 2, 3, 4)
khai bao 1 tuple co gia tri chuoi : data = ("Monday", "Tuesday")
khai bao 1 tuple co gia tri hon hop: data = (1, 2, 3, "Monday", "Sunday", [1, 2,3 ,4])
khai bao 1 tuple co gia tri giong nhau: data = (5)*6     => (5, 5, 5, 5, 5, 5)
bien doi 1 list thanh tuple: data = tuple([1, 2, 3]) => (1, 2, 3)
bien doi 1 chuoi thanh 1 tuple: data = tuple("abc") => ("a", "b", "c")
tuple long nhau (nested tuple): data = ((1, 2, 3), (4, 5, 6))

Tuple packing: dinh nghia tuple ma khong can su dung cap ngoac tron ma chi can ghi ra nhung phan tu la gi
tuple thong thuong : data = (1, 2, 3, 4, 5)
tuple packing: data = 1, 2, 3, 4, 5
ve co ban hai cach ghi nhu nay la nhu nhau tuy nhien voi cach ghi tuple thong thuong thi se co su tuong minh hon 

trai nguoc voi tuple packing la tuple unpacking : lay ra cac phan tu cua tuple
tuple thong thuong : (a, b, c, d) = data
tuple unpacking: a, b, c, d = data 

dieu kien tien quyet: khi tuple packing co bao nhieu gia tri thi khi unpacking cuxng phai co tung day gia tri
Tuple co the giup thay doi nhieu gia tri voi nhau ma khong can thong qua bien trung gian , ben canh do tuple co the ho tro nguoi dung khoi tao nhieu gia tri trong cung mot dong
truy cap phan tu trong tuple giong y het cach truy cap phan tu trong list
cat tuple 
cau lenh: tuple_name[begin:end:step]
dau [] co nghia la vi tri cua phan tu do trong list hoac tuple la gi chu khong phai la list

thay doi gia tri trong tuple 
tuple thi bat bien tuy nhien su bat bien nay danh cho ca tuple , con phan tu nam trong tuple do thi co the thay doi duoc
vd:
data = ("red", "green", "blue")
o day khong the thay doi gia tri, tuy nhien
data = ("red", "green", "blue", ["yellow", "pink"])
o day thi co the thay doi gia tri trong list, o day de hieu hon thi neu gia tri trong tuple la mot gia tri kha bien
thi hoan toan co the thay doi gia tri trong no

Xoa tuple
do tuple la bat bien nen khong the nao xoa 1 hoac 2 phan tu trong tuple duoc, tuy nhien co the xoa toan bo tuple duojc
cau lenh: del tuple_name
noi hai tuple: giong voi list, noi hai tuple can dung toan tu cong hai tuple
vd: data = (1, 2, 3, 4 ) + (5, 6, 7, 8)
Tinh so phan tu trong tuple: dung ham len()
kiem tra su ton tai cua phan tu trong tuple: lam y chang list: if item in tuple_name  
duyet qua cac  phan tu trong tuple: dung vong lap for
sap xep cac phan tu trong tuple: cau lenh: sorted(tuple_name) 
dem so lan 1 gia tri xuat hien trong tuple: tuple_name.count(value)

cac ham tich hop san voi tuple:
index(): tra ve vi tri cua phan tu dau tien voi gia tri cu the trong tuple
min(): tra ve phan tu co gia tri nho nhat trong tuple
max(): tra ve phan tu co gia tri lon nhat trong tuple
sum(): tra ve tong cac phan tu trong tuple 

kieu du lieu set: tap hop
set la mot tap hop cac phan tu khong trung nhau va khong co thu tu , set khac list va tuple
- Khong co thu tu:  cac phan tu trong set khong duoc luu tru theo mot thu tu cu the nao
- Khong trung lap: khong ton tai cac gia tri trung lap trong set
- khong co chi so: khong the truy cap vao cac phan tu cua set thong qua chi so
- kha bien: set sau khi duoc khoi tao co the duoc thay doi 
khoi tao set , cach khoi tao cua set va dictionary giong nhau la deu dung cap ngoac{}
cau lenh khoi tao mot set rong : data  ={} 
tuy nhien khac vvoi dictionary, ben trong value se co cac item, item se bao gom mot cap key va value con set con phan tu trong set thi giong nhu phan tu trong list
the loai phan tu trong set: co the la kieu so , kieu string, kieu boolean hoac kieu mix
tuple la bat bien nhung co the chua phan tu kha bien, set la kha bien nhung khong duoc phep chua cac phan tu kha bien ben trong

cach khoi tao set bang cau lenh set
cau lenh: data = set()
cau lenh tren co the giup convert tu list hoac tuple sang set, nhieu khi chung ta se dung set de loai bo di nhung phan  tu trung lap trong tuple va dictionary

cach them phan tu vao ham set
set_name.add(item)
neu item chua ton tai trong set thi no se duoc them moi vao con neu item da ton tai thi se khong co gi thay doi
cac phan tu trong set se khong co thu tu 
them nhieu phan tu vao set
cau lenh: set_name.update(set1, set2,....)
them cac phan tu khong trung lap trong set1, set2 vao set_name 

vi du
data = {1, 2, 3}
data.update({3, 4, 5, 6})

xoa phan tu kkhoi set
cau lenh: set_name.remove(item)
neu item co trong set thi se duoc xoa di con neu ko ton tai trong set no se bao loi 

cach khac de xoa phan tu khoi set
cau lenh: set_name.discard(item)
dung cau lenh nay thi neu co xoa phai phan tu khong co trong set thi khong bi hien thi loi
hai cach xoa tren la xoa chi dinh mot phan tu
con ham pop() se xoa ngau nhien mot phan tu trong set
cau lenh: set_name.pop()
ham clear(): xoa tat ca phan tu trong set
tinh so phan tu trong set: len(set_name)
kiem tra mot phan tu co ton tai trong set khong thi dung cau dieu kien if

duyet qua cac phan tu trong set thi dung vong lap for

cac phep toan tap hop
phep giao: intersection
phep hop: union
phep hieu: difference
phep hieu doi xung: symmetric difference

1. pheps hop(union)
co hai cach bieu thi phep hop
set1 = {1, 2, 3, 4, 5, 6}
set2 = {4, 5, 6, 7, 8, 9} 
cach 1
print(set1 | set2 )
cach 2
print(set1.union(set2))

phep giao( intersection)
co 2 cach bieu thi phep giao
cach 1:
print(set1 & set2)
cach 2:
print(set1.intersection(set2))

phep hieu( difference): o phuong thuc phep giao va phep hop thi khong quan trong vi tri cua set1 va set2 , tuy nhien o phep giao can ghi dung vi tri cua 
set1 va set2 
co 2 cach de bieu thi phep hieu
cach 1:
print(set1 - set2)
cach 2:
print(set1.difference(set2))

phep hieu doi xung(symmetric difference)
co 2 cach de bieu thi phep hieu doi xung
cach  1:
print(set1 ^ set2)
cach 2:
print(set1.symmetric_difference(set2))

"""
# BTVD: in ra man hinh tich cac so nguyen to cua n
"""
huong giai quyet van de
, chung ta se su dung bien dem i, i se duoc gan gia tri = 2, biet 2 vua la so chan nho nhat vua la so nguyen to
buoc dau se kiem tra gia tri dau vao co bang 1 hay khong neu bang 1 se ket thuc chuong trinh, neu  khong bang 1 se kiem tra xem n co chia het cho i khong
voi truong hop n % i == 0 , in ra i va se gan n moi  = n cu chia cho i, tiep do lai kiem tra n moi co bang 1 khong neu khong bang mot thi se thuc hien tiep vong lap do, con neu bang 1 se ket thuc chuong trinhg
con voi truong hop n % i != 0, gan i += 1 roi kiem tra xem n % i == 0 hay k, chuong trinh nay khong the in ra duoc hop so  
"""

# n = int(input("enter a number: "))
# i = 2
# if n == 1:
#     print("end checking")
# else:
#     while n > 1:
#         if n % i == 0:
#             print(i)
#             n = n // i
#             if n == 1:
#                 print("end checking")
#         else:
#             i += 1
#             if n % i == 0:
#                 print(i)
#                 n = n // i
#                 if n == 1:
#                     print("end checking")


# bt ve dictionary
"""
cho list bao gom cac so bat ki
dem xem so lan xuat hien cua moi so trong list do
"""
# numbers = [20, 10, -4, 5, 10, 36, -16, 3, 5, 10, 16, -5, 5]
# print(numbers.count(10))    cach 1 tuy nhien cach nay chi co the dem 1 gia tri nhat dinh
# for j in numbers:
#     print("number :", j, "count: " ,numbers.count(j))

# data = {}
# for number_count in numbers:
#     if number_count in data:
#         data[number_count] += 1
#     if number_count not in data:
#         data[number_count] = 1
# print(data)   cach a viet goi y
#
# cach cua minh
# def number_counting():
#     data = {}
#     for number_count in numbers:
#         if number_count in data:
#             data[number_count] += 1
#         if number_count not in data:
#             data[number_count] = 1
#     return data
#
#
#
# numbers = [20, 10, -4, 5, 10, 36, -16, 3, 5, 10, 16, -5, 5]
# result = number_counting()
# print(result)

# cach cua anh Viet
# numbers = [20, 10, -4, 5, 10, 36, -16, 3, 5, 10, 16, -5, 5]
# def count_frequentcy(numbers):
#     count = {}
#     for num in numbers:
#         if num in count.keys(): # phai co them .key() sau dictionary de the hien dung la cai key nay tung xuat hien trong dictionary hay chua
#             count[num] += 1
#         else:
#             count[num] = 1
#     for key, value in count.items:
#         print(key, "appears", value, "times")

# BT 2:
"""
Viet chuong trinh ket hop 2 dictionary vao lam 1.
Neu key xuat hien o ca 2 dictionary thi cong 2 value lai
"""
# cach 1
# dict1 = {'a': 100, 'b': 200, 'c': 300}
# dict2 = {'a': 300, 'b': 200, 'd': 400}
# dict3 = dict1 | dict2
# # print(new_dict)
# for key in dict1.keys():
#     if key in dict2:
#         dict3[key] = dict1[key] + dict2[key]
#
# print(dict3)

# cach 2
# dict1 = {'a': 100, 'b': 200, 'c': 300}
# dict2 = {'a': 300, 'b': 200, 'd': 400}
# result = dict1.copy()
# for key, value in dict2.items():
#     if key in result:
#         result[key] += value
#     else:
#         result[key] = value
#
# print("result = ", result)

# Bt 3:
text = ("I live in a house near the mountains. I have two brothers and one sister, and I was born last "
        "My father teaches mathematics, and my mother is a nurse at a big hospital. My brothers are very smart "
        "and work hard in school. My sister is a nervous girl, but she is very kind. My grandmother also lives with us. She came from Italy when I was two years old."
        "She has grown old, but she is still very strong. She cooks the best food!"
        ""
        "My Family is very important to me. We do lots of things together ."
        "My brothers and I like to go on long walks in the mountains. My sister likes to cook with my  grandmother. On the weekends we all play"
        "board games together. We laugh and always have a good time."
        "I love my family very much.")

# def counting_digit(text):
#         count={}
#         for digits in text:
#                 if digits in count.keys():
#                         count[digits] += 1
#                 if digits not in count.keys():
#                         count[digits] = 1
#         return count
#
# result = counting_digit(text)
# print(result)

# Chuoi ky tu( string )
"""
string la mot tap hop cac ky tu (characters) nam trong 1 nhay don, 1 nhay doi,3 nhay don va 3 nhay doi
truy cap ki tu trong string giong nhu truy cap ki tu trong  list
slice string cung giong slice list 
dao nguoc string giong voi dao nguoc cua list
thay doi phan tu trong string, o day se xay ra loi do string la gia tri bat bien nen khong the thay doi gia tri
cach thay the cho thay doi string, vi string la gia tri bat bien nen neu chung ta muon co bat ki su thay doi nhu the nao thi chung ta se xu  dung
tao string moi dua tren string cu ket hop voi slice
VD
string = "ABCDFEF"
new_string = "P"+ string[1:]
print(new_string)
gia tri tra ve se la PBCDFEF

Ket hop cac string
su dung toan tu "+" de ket hop cac string
giong nhu ket hop list

ngoai viec su dung toan tu "+", cac string canh nhau se tu doong duoc noi voi nhau 
VD:
string = "Hello","World", "Python"

nhan ban string , 1 string co the duoc nhan ban va ket noi voi nhau thong qua toan tu "*"
Tinh do dai cua string, dung "len"
Muon thay the text trong string dung ham replace
Cau lenh: string_name.replace(odd_text, new_text)
VD:
string = long, longer, longest 
string = sring.replace("long", "high")
ket qua : high, higher, highest
-> cu cho nao co tu "long" se duoc thay bang "high"
ham nay dung rat nhieu nhat la trong mang NLP( xu ly ngon ngu tu nhien ), tien xu ly du lieu
chuyen doi in hoa/thuong trong string:
lower(): viet tat ca ky tu thuong
upper(): viet tat ca in hoa
capitalize(): ki tu dau tien viet hoa con lai viet thuong
title(): ki tu dau cua moi tu viet hoa, con lai viet thuong
ham duoc dung nhieu nhat trong nhung ham tren la ham lower(), nhat la trong mang data machine learning

kiem tra sub_string co nam trong string
cau lenh: substring_name in string_name
tra ve gia tri True neu substring nam trong string_name
VD:
string = "Today is a beautiful day"
substring1 = "beautiful"
substring2 = "monday"
ket qua tra ve: substring1 : True , substring2: False

cac ki tu dac biet(Escape sequence)
\' : nhay don
\" : nhay kep
\\ : gach cheo nguoc
\n : xuong dong
\t : dau tab

tim vi tri cua substring trong string
cau lenh: string_name.find(substring_name)      
tra ve vi tri cua ky tu dau tien cua substring_name dau tien nam trong string_name 
neu substring khong nam trong string_name se tra ve ket qua -1, co nghia la substring khong nam trong string_name 

duyet qua cac phan tu cua string
dung vong lap for 

loai bo khoang trang du thua khoi string
cau lenh: string_name.strip()
loai bo toan bo cac khoang trang o dau va cuoi cua string_name
neu muon xoa khoang trang o dau (o ben trai) va giu nguyen khoang trang o cuoi
cau lenh: string_name.lstrip()

neu muon xoa khoang trang o ben phai 
cau lenh: string_name.rstrip()

Dinh dang string(1)
value = "book"
str = "i have a {}".format(value)
gia tri value se duoc truyen vao trong dau {}, neu muon truyen vao bao nhieu gia tri thi can co bay hieu {}, neu co bao nhieu {} can truyen du bay nhieu format

dinh dang string(2): dinh dang co nhieu bien, nhieu {}
so luong {} trong string phai bang so bien trong format truyen vao
thuong thu tu truyen vao cua cac bien se tu trai qua phai, tuy nhien neu co  nhieu gia tri va kho nho, co the su dung cach chi ra thu tu cua cac gia tri duoc dinh dang 
VD:
string = "{} is {} years old. He is from{}".format("Trung", 23, "VietNam")
day la cach pho bien hay dung thuogn su dung khi it gia tri can truyen vao 

string = "{1} is {2} years old. He is from{0}".format("VietNam", "Trung", 23)
day la cach cai dat thu tu ho gia tri 


dinh dang cua string: co the nhung, chen 1 gia tri vao string

tach string(split)

cau lenh: string_name.split(delimiter)
tach string_name boi delimiter va tra ve list cua cac substrings
mac dinh cua delimiter la khoang trang 

noi string
cau lenh: delimiter.join(iterable)
iterable la thu co the duyet qua duoc , co the la list, tuple
noi cac phan tu cua iterable bang delimiter va tra ve 1 string 
ben tren chung ta tach bang cai gi thi noi bang cai do 
VD
strings = ['blue', 'red', 'yellow', 'green']
result = ",".join(strings)
print(result) 




Bai moi: Lap trinh huong doi tuong ( OOP)
co 2 huong lap trinh la : lap trinh huong cau truc va lap trinh huong doi tuong
lap trinh huong cau truc la nhung gi lam tu dau den gio, dong nao viet tren thi chay truoc, dong nao viet duoi thi chay sau
lap trinh huong doi tuong (OOP: object oriented programming) : cac hanh vi va thuoc tinh cua 1 doi tuong se duoc dong goi lai thanh nhung nhung lop chuyen biet, chuyen nghiep 

Class & Onject:
class: la ban thiet ke hoac khuon mau cho doi tuong , 1 class se mo ta tat ca cac thuoc tinh cung nhu la hanh vi cua cac doi tuong thuoc class do 

Python khong phai la 1 ngon ngu lap trinh manh ve lap trinh huong doi tuong, no cung cap day du cac tinh nang cong cu cho OOP , tuy nhien neu de noi ve toi uu code  OOP thi nguoi ta se su dung java
, C++ . Python majnh ve data science va ML 


Dinh nghia lop: su dung tu khoa class va theo sau la ten cua class, neu ten class co nhieu tu, viet cac tu lien nhau va chu cai dau cua moi tu phai viet hoa
dinh nghia ham khoi tao: phuong thuc khoi tao
cau leenh : __init__(), tham so dau tien luon la self, viec luon dat tham so self se giup cho viec tham nhap sau vao cac thuoc tinh cua class
phuong thuc __init__ la 1 ham dac biet, phuong thuc nay se khoi tao 1 doi tuong cu the cua lop
phuong thuc __init__ se duoc tu dong goi moi khi 1 doi tuong cua lop duoc tao ra, phuong thuc duoc dung de lam 
cac cong viec can thiet khi 1 doi tuong moi cua lop duoc tao ra 
self se luon la tham so dau tien cua tat ca cac phuong thuc cua class

thuoc tinh ( Attribute )
cac thuoc tinh cua lop: thuoc tinh la nhung thu the hien cac tinh chat ma moi the hien cua lop co. Nhin chung, thuoc tinh la nhung thu duoc dung de phan biet 1 doi tuong nay voi 1 doi tuong khac cua class.
Cac thuoc tinh trong class duoc dinh nghia boi cac bien 

su khac nhau giua phuong thuc va ham 
Ham (Function): nam ben ngoai va khong lien quan den class, co the duoc goi 1 cach doc lap, khong phu thuoc vao lop hay doi tuong cu the nao 
Phuong thuc (Method): nam ben trong class, la 1 thanh phan cua doi tuong, chi co the duoc goi thong qua class hoac doi tuong 

thuoc tinh trong class chia lam 2 loai: 
Thuoc tinh the hien ( Instance Attribute ): day la thuoc tinh dac trung rieng cua moi doi tuong, bat ky thay doi nao den cac thuoc tinh the hien cua 1 doi tuong se khong anh huong den cac doi tuong khac 
Thuoc tinh lop ( class attribute ): day la thuoc tinh chung cho tat ca moi doi tuong cua class, bat ky 1 thay doi nao den thuoc tinh nay se co hieu luc doi voi tat ca cac doi tuong cua lop 
nho viec self la tham so dau tien cua tat ca cac phuong thuc cua class, ma ta co the truy cap hoac thay doi gia tri cac thuoc tinh 
Cac phuong thuc cua lop: cac phuong thuc duoc dung de xac dinh cac hanh vi, chuc nang ma cac doi tuong cua lop co

khoi tao doi tuong
tao doi tuong bang cach goi ten cua class va truyen vao cac doi so (tuong tu cach goi ham )
khong can truyen doi so self
Ap dung cong thuc de su dung phuong thuc 
instance_name.method(arguments)

Ap dung cong thuc de truy cap thuoc tinh(attribute)
instance_name.attribute

Ap dung cong thuc de thay doi gia tri cua thuoc tinh
instance_name.attribute = value

Xoa thuoc tinh cua doi tuong
xoa 1 thuoc tinh cua doi tuong
cau lenh: del instance_name.attribute
sau khi xoa thi doi tuong khong con thuoc tinh nay nua

cac dac diem chinh cua lap trinh huong doi tuong
- Tinh ke thua (Inheritance)
- Tinh dong goi (Encapsulation)
- Tinh da hinh (Polymorphism)
- Tinh truu tuong (Abstraction), trong Python thi tinh nay khong the hien ro lam , chi the hien ro rang trong Java va C++



1. Tinh ke thua:
tao ra 1 class moi ma van su dung duoc thuoc tinh cua class cha , class goc goi la lop cha ( Parent class), lop moi goi la lop con ( ChildClass)
cau lenh: Class childclass(parent class), khi su dung parent class, childclass se duoc su dung toan bo cac thuoc tinh, phuong thuc,  hanh dong cua lop cha 
cach truy cqp vao thuoc tinh cua lop con y het lop cha

Viet de phuong thuc (override a method)
neu o childclass khong them phuong thuc nao moi thi doi tuong khi duoc khoi tao se su dung  het thuoc tinh cua lop cha 
tuy nhien neu chi thay doi 1 chut ma o childclass phai viet lai toan bo thuoc tinh cua parent thi chua thuc su toi uu
ma thay vao do se su dung ham super()
ham super() se tra ve cac phuong thuc va thuoc tinh cua parent class 
VD: super().__init__(color, style)

"""

# class Car:
#         num_wheels = 4
#         def __init__(self, color, style):
#                 self.color = color
#                 self.style = style
#                 self.speed = 0
#         def change_speed(self, new_speed):
#                 self.speed = new_speed
#
#         def change_color(self, new_color):
#                 self.color = new_color
#
# class FuelCar(Car):
#         def __init__(self, color, style, fuel_type):
#                 super().__init__(color, style)
#                 self.fuel_type = fuel_type
#                 self.speed = 0
#         def change_speed(self, new_speed):
#                 self.speed = max(0, new_speed)
#
#         def stop(self):
#                 self.speed = 0
#
#
# if __name__ == '__main__':
#         my_car = Car(color= "blue", style="sport")
#         your_car = FuelCar(color= "red", style="suv", fuel_type="diesel")
#         print(your_car.speed)
#         your_car.change_speed(50)
#         print(your_car.speed)


"""
thuong trong lap trinh nguoi ta k khuyen khich thay doi gia tri truc tiep gias tri cua thuoc tinh o ben ngoai VD: your_car.color = "white"
ma nguoi ta khuyen khich thay doi o ben trong cua lop
num.wheel la thuoc tinh cua lop, muon thay doi gia tri cua thuoc tinh cua lop class_name.num_wheel = new_value 
tinh ke thua duoc su dung rat nhieu trong cong viec 
lop con co the su dung cac phuong thuc , thuoc tinh cua lop cha tuy nhien nguoc lai thi k

Viet de phuogn thuc ( Override a method) 
viet de phuong thuc la 1 phuong thuc da co o parent class ma o childclass cung co 1 phuong thuc y chang nhu the thi goi la ghi de phuong thuc 
neu phuong thuc chua co o child class thi co the ssu dung phuong thuc cua parent class, con neu o lop con co dinh nghia phuong thuc roi thi se uu tien su dung phuong thuc cua lop con 


2. Tinh dong goi (Encapsulation)
tinh dong goi la : han che quyen truy quyen truy cap tu ben ngoai vao cac thuoc tinh , phuong thuc cua class 
de han che thi nguoi ta da dat ra cac muc truy cap , muc truy cap nay se duoc ap dung cho ca phuong thuc va thuoc tinh 
co 3 muc ruy cap chinh:
- Muc do long nhat la Public: cac hang muc nay thi tat ca cac phuong thuc, thuoc tinh co the duoc truy cap o bat ki dau, truy cap o day bao gom la doc va thay doi gia tri 
- Muc do chat che hon 1 chut la Protected: o muc do nay se k the truy cap tu ben ngoai class nhung co the duoc truy cap tu ben trong lop hoa cac lop con cua lop do 
- Muc do chat che nhat la Private: o muc do nay chi co the cho pheps truy cap o class ben trong ccon class ben ngoai k the truy cap vao duoc , ke ca la lop con 

Trong python khong co muc do Protected va private ( hai muc do nay chi co o Java va C++) tat ca deu la public  , tuy nhien trong python lai co 2 muc do tua tua nhu 2 muc do kia    
do la 1 rong cac ly do ma OOP khong manh trong python vi muc do cua python la gan nhu k co , ai cung co the truy cap va thay doi gia tri cua thuoc tinh va phuong thuc 

trong python khong co cai nao ve protected va private tuy nhien lai co nhung quy uoc la cac thuoc tinh bat dau cua no la 1 dau underscore  '_' thi coi la thuoc tinh protected 
VD  trong python : phuong thuc, thuoc tinh the hien tinh protected ( khuyen khich k nen lam ntn)
         def __init__(self, color, style):
                self._color = color
con trong java va C++ se su dung ham set va get
def set_color(self, color):
        self._color = color
def get_color(self):
        return self._color


thay vao do nen truy cap thuoc tinh thong qua phuong thuc cua lop
VD:
#         def __init__(self, color, style):
#                 self.color = color
#                 self.style = style
#                 self.speed = 0
#         def change_speed(self, new_speed):
#                 self.speed = new_speed
# 
#         def print_color(self):
#                 print("This is an {} car".format(self._color))
          def print_style(self):
                     print("This is an {} car".format(self._style))  
car = Car("black", "sedan")
car.print_color()
car.print_style()

3. Tinh da hinh ( Polymorphism )
tinh da hinh giup cho chung ta co ther su dung cung 1 giao dien chung cho nh kieu du lieu khac nhau 
1 vi du co ban ve tinh da hinh ma da su dung rat nhieu do la ham len(), ham len() co the duoc su dung o nhieu kieu du lieu: list, set, dictionary


Doc va xuat du lieu
neu muon tro thanh data scientist chu yeu lam viec voi du lieu dang bang , du lieu bang co nhieu dang file ke den nhu file txt - luu tru du lieu dang text, csv (comma seperated value): cac gia tri ngan cach nhau boi dau phay - luu tru du lieu dang table

cach mo file txt
cau lenh : f = open(file, mode)
f: file object
file: duong dan tuong doi/ tuyet doi den file
duong dan tuong doi den file: di tu vi tri hien tai dang ddung den dich VD: relative_path = "./src/dataset.py"
duong dan tuyet doi den file: di tu goc den dia diem ban muon tim : VD: absolute_path = "
mode: duoc mo ra de lam gi 




mode se co nhung dang nhu sau
- "r": read - mo file chi de doc( day la mode mac dinh 0
- "w": write - mo file de ghi ( ghi de len noi dung cu neu co)
- "a" : mo file de gan them noi dung moi vao cuoi file
- "r+": mo file vua de doc vua de ghi( ghi de nd cu neu co)
- "x" : tao file moi 


doc file
cau lenh: print(f.read())

doc 1 dong
cau lenh: print(f.readline())

doc nh dong  
cau lenh: print(f.readlines())

cach khac cua doc nh dong la ep file thành list
print(list(f))

ghi file(ghi de)
cach 1:
cau leh: f.write(text) 
ghi de toan bo nd vao file 
text: phan nd moi de ghi de vao file

cach 2:
cau lenh: f.writelines(lines)
ghi de nhieu dong vao file
lines: so dong 
VD:
f.writelines (["aa\n", "bb\n"])

cach 3: mode = a
cau lenh: f.write(text)
ghi them nd moi vao cuoi file


dong file:
cau lenh: f.close() day la dong file thu cong va rat de quen
dong file sau khi xong viec 

khi mo file da ton luong tai nguyen cua may tinh 

dong file (tu dong )
dung kem voi tu khoa "with" : khuyen dung
VD: with open(absolute_path, mode="r") as f:
        print(f.readline)

print("finish")
sau khi ra ngoai khu vujc with thi file se tu dong dong va k dung mode nao dc nua

Xu ly ngoai le: day la phan vo cung quan trong, la phan se day cho may biet dang loi o dau va baos voi ai chu kp la dung code

loi (error) trong python
loi cu phap ( Syntax error): xay ra khi cu phap duoc quy dinh cua python k  duoc tuan thu , chuong trinh se khong the chay neu co loi nay
loi logic( logical error): loi xay ra sau khi cac cu phap deu da thoa man quy dinh cua python, VD: phep chia so cho 0, thuc hien phpe cong giua so va str, import 1 thu vien k ton tai 
loi logic con duoc goi la ngoai le ( exception) 

Base exception la lop cha cua excevption va keyboard interrupt( can thiep tu nguoi dung )
1 vai ngoai le pho bien( exception) : 
- Index error: xay ra khi chi so cua list(tupple) nam ngoai khoang cho phep
- attribute error: xay ra khi truy cap den 1 thuoc tinh khong ton tai cua lop
- import error: xay ra khi import 1 thu vien/module khong ton tai
- keyerror: xay ra khi key khong ton tai
- nameerror: xay ra khi truy cap 1 bien k ton tai
- typeerror: xay ra khi ham hoac phep toan duoc ap dung cho doi tuong co kieu du lieu k phu hop

import error xay ra khi import 1 module trgon 1 thu vien khong ton tai 
module not found error: xay ra khi import 1 thu vien k ton tai

tren la cac khoi lenh loi, can phai di giai quyet ntn
khoi lenh chuyen xu ly ngoai lej : khoi lenh try va except
trong code neu doan nao cam thay co the xay ra ngoai le thi se dat chung vao ben trong khoi lenh tryva except
o khoi lenh try se la chay thu doan code do va neu xay ra ngoai le thi se chuyen sang khoi lenh except
o khoi lenh except se la chung ta se giai quyet khoi lenh loi ntn
cau truc:
try:
        statements -> try ( run this as a normal part of program)
except:
        statement - > except( executive this when there is an exception)

neu muon except o tung ngoai le chu the thi ghi la except KeyError,...
con neu chi ghi la except khong thi no se mac dinh cho tat ca cac ngoai le 
khi ngoai le xay ra thi tat ca cac cau lenh sau no deu khong run duoc , con truoc no van chay bthg 
VD:
try:
        a = 5
        a = a / 0 -> dong nay la exception vi vi pham loi ZeroDivision
        a = a + 4
except:
        print("Something wrong here") 

o vi du tren trong khoi lenh try, cac dong lenh tren dong bi exception van chay bthg con cac dong lenh sau exception se khong chay duoc , con cac cau lenh sau except van chay bthg 

menh de else:
menh de try... except co the su dung cung menh de else
menh de else k bat buoc phai co 
menh de else duoc su dung khi k co bat ki ngoai le nao xay ra 
menh de else se nam duoi menh de except

menh de try...except cung di cung menh de finally
khoi lenh finally se duoc thuc hien trong moi tinnh huong, bat ke co loi trong khoi lenh try co xay ra hay khong 



bai moi
Data Science machine learning 
python course

muc luc
1. Machine learning : tong quan ve machine learning 
2. Supervised learning : cac mo hinh co ban 
3. Unsupervised learning : cac mo hinh co ban 
4. Data visualization: truc quan hoa du lieu
5. Model evaluation: huan luyen va danh gia mo hinh 
6. Project: xay dung mo hinh voi datasets


1. Tong quan ve machine learning va data science
ben nuoc ngoai: computer science la lon nhat va trong computer science se co information technology
tuy nhien o viet nam lai dinh nghia nguoc lai  
AI dang duoc hieu la cai phan con cua computer scienece (theo ben nuoc ngoai)
con o viet nam thi AI la phan con cua information technology

AI: tap trung vao viec giup cho may tinh co tri thong minh rieng co kha nang hoat dong, phan ung va lam viec giong nhu con nguoi va tu do giup cho may tinh co kha nang thucj hien cac cong viec khac nhau
(truoc day duoc thuc hien boi con nguoi) voi do chinh xac cao hon dang tin cay hon va hieu qua hon 
ung dung cua AI: co the ung dung va su dung cho hau het cac nganh nghe 

Machine learning la linh vuc con cua AI : ML su dung cac thuat toan cho phep may tinh co the hoc hoi tu du lieu cach de thuc hien cac cong viec khac nhau ma khong can phai duoc lap trinh 1 cach tuong minh 
neu bat ky 1 thuat toan nao la thuat toan cua ML thi no cung la thuat toan cua AI , nhung nguoc lai thi chua chac dung 

lap trinh tuong minh (rule based AI): chi co if... else , mo hinh k can suy luan hay phan tich gi ca, chung ta chi can cai dat cac rule cho no, sau do khi chay no se can cu theo cac rule do de lam neu thoa man 1 trong cac rule se co kq nhu nay con k thoa man se co kq khac 
-> hinh thuc tren van duoc goi la AI nhung kp machine learning

machine learning la giup cho mo hinh co kha nang hoc hoi ma khong can lap trinh 1 cach tuong minh 

lap trinh khong tuong minh (model based AI) : ta k chi ro cho mo hinh la lam ntn , ma cho mo hinh hoc, lam quen voi nhung truong hop trong qua khu de tu do mo hinh se rut ra 1 quy luat , 1 quan he giua input va output label 
-> day la yeu to de danh gia 1 mo hinh co phai mo hinh machine learning hay k 
=> Ket luan: da la machine learning thi chac chan la AI, con neu la AI thi chua chac la machine learning  
AI se co nhieu dang, co mo hinh AI rat co ban va co mo hinh AI rat phuc tap 

Vi sao nguoi ta phai tiep can den machine learning 
neu tiep can theo cach tuong minh thi no se co kha nhieu han che khi ma so luong to hop kha nang qua nhieu 
rule-based kho su dung khi mo hinh co qua nhieu truong hop , nhieu input dau vao, nhieu cach ket hop khac nhau 
machine learning duoc xay dung dua tren human learning 

ben trong machine learning la deep learning , deep learning la mo hinh con cua machine learning 
deep learning la 1 loai machine learning dac biet duoc lay cam hung tu chuc nang te bao nao cua con nguoi , hay con goi la mang than kinh ( hay la neual network)
deep learning doi hoi nhieu thu hon machine learning: doi hoi nhieu du lieu hon, du lieu phuc tap hon, phan cung khoe moi training duoc deep learning 
deep learning la mang con vo cung hap dan cua machine learning va hau het cac AI hien nay hau het deu la ket qua cua deep learning 
hoc machine learning la co hoc ve cach danh gia mo hinh

chatgpt,... la ung dung cua deeplearning , tuy nhien machine learning lai duoc dung rat nhieu

data science: la su giao thao giua nhieu mang khac nhau : computer science (theo cach goi cua the gioi va information technology theo cach goi cua viet nam ), mathematics,, domain expertise (kien thuc chuyen mon)
muon lam ve data scienctist phai hoc gioi data science, tuy nhien mang quyet dinh 1 nguoi gioi hay khong khon gphu thuoc qua nhieu vao computer science hay mathematics ma la domain exepertise
neu lam o cac mang khac nhau se can kien thuc chuyeen mon(domain exertise) o cac mang do de phu tro cho cong viec
domain expertise la mang kho nhat vi khong duoc trang bi truoc, mang nay chi co khi bat dau di lam, no se la kinh nghiem tich luy va kien thuc khi duoc cac senior chi day 
domain khong ai giong cua ai 
data science kp mang con cua AI, kp mang con cua machine learning , cung kp mang con cua deep learning 
tuy nhien khi lam data scientist thi se can dung kien thuc, ki nang cua AI, machine , deep learning , 1 trong so task chinh cuar data sciene la xay dung mo hinh phong doan cua 1 van de nao do 
khi lam ve data scientist con cac kien thuc ngoai machine-deep learning la data analysis, truc quan hoa du lieu 
se co 2 role co su tuong dong voi nhau, la machine learning engineer va data science, tuy nhien o cac cong ty be thi 2 role nay gan nhu rat mo nhat , khong co su khac biet ro raang 
role data scientist se la prototype,, xay dung mo hinh lam duoc dieu gi day 
machine learning thien huong ve trien khai nhieu hon , khi da co 1 mo hinh machine learning hoac 1 mo hinh du doan r , lam ntn de trien khai no , chay no trong thuc te
tuy nhien no chi ro rang khi lam o cty lon 
AI enginneer se thien huong ve deep learning nhieu hon 
khong co data engineer se k co data scienctis

tong quan khai niem:
AI: dua ra hanh dong tu du lieu
machine learning: mo hinh hoc hoi tu du lieu
deep learning: mo hinh hoc hoi rat nhieu tu du liue
data science: tao ra gia tri tu du lieu 
khac nhau giua data analysis va data scientist
ca 2 nguoi deu su dung du lieu
data analys: phan tich nhung thu da va dang xay ra
data science: du doan nhung thu se xay ra 

machine learning model (tong quan) co the ung dung cho deep learning:

input ( feature vetor- ma hoa dang vecto) -> model -> output(prediction)

may moc chi hieu duoc 2 thu 0 va 1
nhu binh thuong khi muon may hieu duoc dieu gi chung ta can ma hoa ve dang nhi phan la 0 va 1, tuy nhien khi dung python thi chung ta k nhat thiet phai dua ve 0 va 1 ma chung ta co the dua ve dang so, ve bieu do vecto( vecto hoa)
input dau vao nhin chung la feature vecto, tuy nhien se co nhung ngoai le 
sau khi dua input vao trong mo hinh, mo hinh se phai tuong tac voi input de tao ra output 
cac mo hinh chi khac nhau ve do phuc tap, lien quan den cac thuat toan 
luon phai hieu con nugoi hoc nhu nao thi may cx se hoc nhu the
dataset: dang hay gap nhat la dang bang (tabular data) 
2 dinh dang co ban : file excel (xls) , csv
deep learning lai co 2 nhanh : nlp, computer vision 

feature (thuoc tinh) no se la gia tri trong cac cot o tabular data
trong 1 tabular data co rat nhieu dang thuoc tinh tuy nhien co 2 dang co ban :
thuoc tinh dang so (numerical): integer, float
thuoc tinh dang phan loai (categorical): nominal (dinh danh VD: VN, US, red , green,...), ordinal(thu bac VD: happy, normal, sad), boolean(logic)
khong phai tai lieu nao cung goi la numerical va categorical 
cac dang goi khac (han lam) cua 2 thuoc tinh tren 
numeric(al) feature: quantitative feature ( thuoc tinh dinh luong )
categorical feature: qualitative feature ( thuoc tinh dinh tinh )

trong bang du lieu neu thay du lieu la so thi co the la numeric feature tuy nhien se co 1 vai truong hop ngoai le nhu : so dien thoai, ma vung ,...
lap trinh nhieu khi k giup chung ta phan loai duoc kieu du lieu, chung ta phai dua vao y nghia cua no
VD: nhu so dien thoai, neu ta dung lap trinh no se in ra kieu du lieu la numeric feature tuy nhien thuoc tinh chinh xac cua no lai kp nhu vayy

numeric feature se co vo so gia tri khac nhau 
categorical feature se co huu han gia tri khac nhau 

nominal feature : giua nhung gia tri khac nhau, chung binh dang ve quan he, k co thu bac giua cac gia tri VD REd, blue, yellow , hoac la quoc tich giua cac quoc gia, cac gia tri nay binh dang voi nhau va k co thu bac
ordinal feature: no cung la categorical feature tuy nhien giua nhung gia tri no lai co su phan cap thu bac 
nominal va ordinal nhieu nguoi hay nham voi nhau tuy nhien nominal thi k co thu bac con ordinal lai co thu bac

ngoai numeric va catogirical: con cac loai khac nhu timestamp( nhan thoi gian : gio , phut , giay), interval (tu A-B)

khi hoc ve AI noi chung , data science noi rieng phai quan tam 2 thu: du lieu va mo hinh 
VN co du lieu nhung k co ki thuat
data: ton tai xung quanh khap chung ta,tuy nhien no moi chi la raw data( du lieu tho) hoac unlabel data(du lieu chua danhnhan)
viec ngoi gan tag cho du lieu duoc goi la danh nhan du lieu (data labelling hoac data annotation) giup bien doi tu du lieu chua danh nhan thanh du lieu duoc danh nhan 
dang sau tat ca cac mo hinh AI hien nay nhu chatgpt, gemini,... co duoc coi la phat trien thi 1 du lieu duoc coi la labelled data khi co su nhung tay cua con nguoi vao/ su can thiep cua con nguoi thi luc do moi goi la labeled data
cac phuong thuc hoc trong machine learning
trong machine learning se co khoang vai chuc thuat toan khac nhau va se co rat nhieu cach khac nhau de phan loai thuat toan nay , tuy nhien cach pho bien nhat la nguoi ta phan loai theo cac phuong thuc hoc 
cac thuat toan trong machine learning se duoc phan ra lam 3 nhom chinh 
Supervised learning(hoc co giam sat) : day la ho cua cac thuat toan pho bien nhat trong machine learning va nhieu ung dung nhat, danh nhieu thoi gian nhat de hoc
supervised learning la nhung thuat toan co su dung du lieu co danh nhan (labelled data) de huan luyen mo hinh , voi moi input se co output tuong ung 
trong supervised learning duoc chia lam 2 loai: classification va regression 
classification (phan loai): label cua data , label cua input duoc chia thanh 1 so cac huu han nhom gia tri khac nhau  VD: de xac dinh cuoc goi co phai lua dao hay khong se co 2 label la : Lua dao hoac Khong lua dao   
        1. Fraud detection
        2. Email spam detection
        3. Diagnostics
        4. Image classification 


regression (hoi quy) output la vo han va su dung labeled data de huan luyen VD nhu dinh gia nha, output se co rat nhieu gia tri  :  
        1. Risk assessment
        2. Score prediction 

output cua supervised learning rat tuong minh => rat de giai thsich ket qua

Unsupervised learning ( hoc k co giam sat): la huan luyen mo hinh nhung k cho no biet label, huan luyen bang nhung du lieu k co label  , con cac bai toan ve he thong goi y (k can du lieu co nhan ma model se dua vao su tuong dong giua cac sp )
=> it pho bien hon tuy nhien cung co nhung ung dung nhat dinh 
Clustering ( phan cum): dung trong bai toan truc quan hoa du lieu thanh nhung nhom khac nhau 
        1. Customer clustering
        2. Data visualization 

Association ( ket hop):
        1. Recommendation System 





Reinforcement learning ( hoc tang cuong): nhieu khi k hoc , mang rat kho "kho tim viec vi rat it cong ty tuyen"
        1. Game theory
        2. Autonomous cars



trong deep learning cung co 1 tu duoc goi la hoi quy la: recurrent
tuy nhien tu hoi quy deu khong the hien ro ban chat cua regression hay recurrent  
de quy la recursion: vi du nhu bai toan fibonacy

nhieu nguoi de bi nham giua classification ( phan loai) va clustering (phan cum):
classification: su dung labelled data de huan luyen, output du doan co the dung hoa sai tuy nhien labelled data phai dung 
clustering: su dung unlabelled data de huan luyen 

VD ve classification:
gia su chung ta dua cho 1 dua tre con 1 tui do choi va bao chung phan loai hinh tron ra hinh tron hinh vuong ra hinh vuong thi dua tre co the duoc hieu la model, cho do choi la data tuy nhien
khi chung ta ngoi do va dua tre bao gio len 1 mon do va bao do la hinh vuong , chung ta bao dung thi do la labelled data (du co the do kp la hinh vuong thi khi co chung ta giam sast thi du lieu do sau khi loc duoc goi la labelled data)
va sau su huong dan cua chung ta dua be da loc cho do choi dung voi cac hinh thi do goi la classification

VD ve clustering:
cung la chung ta dua cho dua tre con 1 tui do choi tuy nhien chung ta k phan biet giup chung la hinh gi (unlabelled data) va chung ta chi bao no phan chia ra 3 cum, roi chung ta di choi va de ke dua tre tu phan loai
khi chung ta ve dua tre da phan loai thanh 3 cum ( co the da phan loai hinh vuong vao hinh vuong cac hinh khac vao voi nhau ), co the y nghia ban dau chung ta muon dua tre phan chia do choi theo hinh dang nhung no lai phan chia theo chat lieu hoac mau sac, no van dam bao la do choi trong 1 cum la tuong dong nhau
nhung k dung voi y nghia cua minh 
1 VD de hieu hon
minh la nhan vien trong sieu thi va sieu thi yeu cau minh phan loai data khach hang thanh 2 nhom la khach hang thuong va khach hang VIP
neu nhu chung ta co tap du lieu mua ban tu (labelled data) truoc thi co the se de dang phan loai dau la khach hang VIP dau la khach hang thuong day goi la classification va output co the giai thich duoc ket qua 
tuy nhien neu chung ta khong co thi rat co kha nang mo hinh se phan loai ra 2 nhom co the la nam 1 ben nu 1 ben hoac la gia 1 ben tre 1 ben va dieu do khong dung voi muc tieu ban dau la phan loai khach VIP hay khong VIP ( clustering) va output khong the giai thich duoc ket qua 

supervised learning va unsupervised learning thi input la data, va mo hinh huan luyen cua hai mang tren duoc goi la model
tuy nhien khi den voi reinforcement learning thi  mo hinh huan luyen duoc goi la agent, reinforcement la noi ma cac agent tuong tac truc tiep voi moi truong xung quanh no, cac agent se lam ra cac hanh dong de tuong tac trong 1 moi truong nao do va moi hanh dong ma agent lam thi moi tuong se gui lai feedback cho agent ,
feedback nay co the la positive neu hanh dong cua agent la tot va negative neu hanh dong cua agent la xau , sau do agent dua vao feedback nay de cai thien hanh vi trong tuong lai de lam sao no nhan duoc cang nhieu positive feedback ( positive reward) , nhan cang it negative feedback (negative reward/ penalty)

1 mo hinh noi tieng ve AI trong cong dong la OpenAI 5 , o day sd 5 neural network de choi dota va hoan toan choi thang con nguoi
hai cong ty dong gop nhieu cho mang reinforcement learning la openai va deepmind ( deepmind sau duoc google mua lai )

mang lai giua supervised learning va unsupervised learning la semi supervised learning(hoc ban giam sat) , huan luyen model co su dung labelled data va unlabelled data , 

supervised learning
1. labeled data ( du lieu co danh nhan )
thoi gian danh cho data se nhieu hon danh cho nghien cuu mo hinh vi hien nay mo hinh gan nhu da duoc xay dung day du roi , minh chi can goi ra thoi 
su khac biet giua cac cong ty la data, ben nao nhieu data hon thi se vuot troi hon 
dau lieu dang bang(tabular data) se co nhieu dong nhieucot , moi hang duoc goi la sample/item/record, moi 1 sample la toan bo thong tin ve doi tuong 
moi hang duoc goi la feature(dac trung)/attribute , ngoai tru cot cuoi (co bang cot cuoi la ten la outcome thi cot do kp feature hay attribute) 
cot label (target) : cot duoc danh nhan ( bien unlabeled data thanh labeled data) , khi huan luyen model chung ta se cho no cot label(target) tuy nhien sau do model phai tu hoc duoc va du doan(predict) duoc khi su dung trong thuc te 

1 sample se duoc tach ra thanh 2 phan :input dau vao duoc goi la: feature vector va label la : corresponding label (target)

neu lay hieu sample thi phan feature vector doi thanh feature matrix (x) va phan corresponding label( target) doi thanh label/target vector(y)

model training( huan luyen mo hinh cho supervised learning ) 

feature vector   ->   model   -> prediction and label 

co the coi model la blackbox , khi co du lieu dau vao gia su la ho so hoc sinh ket qua tra ve du doan(prediction) hoc sinh co duoc hoc sinh gioi hay khong, va no co the check kq voi label (target) va duoc the hien boi gia tri loss value 
loss value the hien su sai lech giua thuc te va du an , neu loss cang be thi du an va thuc te cang sat nhau ( day la dieu tot) con loss cang lon thi du an va thuc te cang cach xa nhau ( dieu nay k tot) 
VD de hieu:
gia su co giao giao bai tap ve nha ( feature vector) , minh la nguoi lam bai (model) , ket qua cua bai tap minh lam ra (prediction) ,khi co giao cham diem co giao se so sanh ket qua cua minh voi ket qua cua co (label/target), neu ket qua cua minh cang it ket qua sai voi cua co (loss value be) thi chugn to minh hoc tot, con ket qua sai nhieu voi ket qua cua co (loss value lon) thi minh hoc chua tot

tuy nhien ben tren chi la mo hinh co input la 1 sample , tuy nhien trong thuc te khong ai huan luyen mo hinh ma chi dua vao 1 sample 

mo hinh huan luyen cho matrix

feature maxtrix(x)      ->       model     -> prediction and label 
                                     |           
                                     |            
                                   update          <-    loss value

khi co loss value se ngay lap tuc update cho model , de sau neu gap truong hop nhu the model se cho ra ket qua dung 

trong thuc te neu co 1000 sample , sau khi dua het vao trong model va update cho model xong , ta lai phai dua 1000 sample do vao model 1 lan nua de kiem tra xem output dung chua 
epoch : la 1 lan chung ta dua toan bo du lieu vao trong model 
cu 1 lan dua het du lieu vao mo hinh duoc goi la 1 epoch
huan luyen deeplearning se gom nhieu epoch

Loss function ( ham mat mat): la thanh phan quan trong trong machine learning va deep learning, la cong cu de danh gia xem du doan cua mo hinh voi thuc te la gan hay xa nhau , no duoc tinh toan dua tren prediction va actual label , loss function chi dung cho regression
loss function se co 2 dang la L1 loss va L2 loss , L1 va L2 the hien bac cua sai so 
L1 loss:
Loss= sigma | y prediction - y actual | / n(sample)
sigma : tong cua 1 day so VD: sigma cua i chay tu 1-5 = 15
cac ten goi:
- Least Absolute DEviatons (LAD)
- Absolute error
- Mean of these absolute errors

cach tinh L1 Loss: tinh tong sigma cua tri tuyet doi y prediction - y actual roi chia cho so sample 
VD : co 10 sample : L1 loss = tong sigma cua 10 y prediction - y actual roi chia cho 10
loss khong bao gio am , nen moi co dau tri tuyet doi 




L2 loss:
Loss = sigma(y prediction - y actual) **2 / n(sample) 
cac ten goi:
- Least square errors (LS)
- Squared error
- mean of these squared errors

L2 loss tap trung vao cac sai so lon , do L2 loss co binhh phuong, muc dich cua mo hinh la toi thieu hoa ham loss, vay nen L1, L2 cai nao lam cho loss tang nhanh nhat thi mo hinh se tap trung vao do 

VD: du doan gia nha 
o L1 loss du doan 11 ngoi nha, tuy nhien sai so o 10 ngoi nha dau la 1trieu/ ngoi nha , do nghiem trong se tuogn duong voi do sai so cua can nha so 11 la 10 trieu dong 

o L2 loss 1 du doan sai so 10 trieu dong se nghiem trong = 100 sai so 1 trieu , sai so o L2 loss se duoc binh phuong len , mo hinh dung L2 loss tap trung vao sai so lon
do la con dao 2 luoi, giup cho mo hinh tranh khoi sai so qua lon, giup cho mo hinh neu co sai thi sai so it, mo hinh focus vao sai so lon
tuy nhien nhung sai so lon nay con den tu outliers ( nhung du lieu khac biet lon so voi cac du lieu con lai )
noi chung L2 loss la con dao 2 luoi, mat tot la no se giup cho mo hinh giam thieu sai so lon, tuy nhien mat xau la no chi tap trung vao cac outliers ma bo qua cac sample quan trong -> performance giam , khong dam bao toan bo
Loss function khong dung de kiem chung ma dung de toi thieu hoa mo hinh, dung de update cho mo hinh
muon de moi sample deu duoc de y tuong duong nhau thi dung L1 loss, neu muon k co sai so lon thi dung L2 loss 
khi di lam thi thu ca 2 loss function
neu da loc va loai bo duoc outliers thi dung l2 loss toi uu hon 
loss = 0 la model du doan dung het 
nhin chung L2 se lon hon L1 nhung trong truong hop sai so lon, con neu sai so nho thi L1 lon hon L2
trong do thi : truc hoanh (ox ) = prediction - actual
                truc tung ( oy) = gia tri loss tuong ung 


phan chia dataset
khi co 1 bang du lieu , chung ta se khong bao gio dung tat ca du lieu do de huan luyen mo hinh 
ma khi huan luyen can chia nho data ra 
khi co 1 bo data, ta se chia bo data do ra thanh nhieu bo nho khac nhau,theo tieu chuan se chia 1 bo data thanh 3 bo nho khac nhau la: training set, validation set, test set
ly do tai sao k su dung het data de training model vi neu su dung het data va muon test lai model thi k co data de test
training set: set quan trong nhat vi day la bo huan luyen mo hinh , set nay la lon nhat, co khi lon hon 2 set kia cong lai , loss se duoc tinh dua vao cai prediction cua mo hinh tren training set so sanh voi actual va loss dung de update mo hinh
validation set: duoc dung trong qua trinh huan luyen trong 1 vai thoi diem co dinh ( VD la o cuoi 1 epoch) , qua trinh model tuong tac voi validation set tuong tu voi training set tuy nhien , loss value khong duoc dung de update model, validation giup ta kiem tra model co dang di dung huong hay khong, neu dang di dung huong thi loss value se co gia tri be con nguoc lai neu model chua di dung huong thi loss value se co gia tri lon, loss value o day duoc dung de theo doi tien do qua trinh hoc cua model, chu k dung de update model 
test set: duoc dung khi qua trinh huan luyen mo hinh ket thuc, la khi ta k con update mo hinh nưa , day se la data de chung ta danh gia performence cua mo hinh 
co the hieu training set, validation set, test set nhu sau 
training set : se la cac bai tap ma co giao giao cho hoc sinh tren lop, hoc sinh se lam bai so sanh ket qua voi co va cap nhat kien thuc moi cho ban than 
validation set: se la bai kiem tra 1 tiet hoac bai kiem tra giua ki, day se la bai de danh gia xem kien thuc hoc sinh dang hoc co di dung huong hay khong, va khong the update kine thuc ban than qua bai nay
test set: day se la bai thi THPTQG la 1 bai de kiem tra chung tat ca cac mo hinh xem da chay dung chua , danh gia performence sau khi huan luyen

khi chia ti le cua moi doi tuong trong cac set phai dung voi ti le tren tong data 
vi du : co 1 bo data ve cho va meo trong do ti le cho chiem 3 phan va meo chiem 1 phan , vay trong training set, validation set, test set ti le nay cung can duoc dam bao 

khi chia thanh 3 set tren nguoi ta can dam bao: nhung dac trung, dac diem tren 3 set tren phai tuong duong nhau, giong nhu bai hoc, luyen tap hang ngay phai phan anh duoc 1 phan nao do cua bai thi ( k the nao hoc 1 dang ma thi 1 kieu duoc) 
chinh vi vay khi chia thi distribution trong 3 set phai tuogn dong voi nhau , co nhung ty le chia pho bien 60% ( training set)-20%(validation set)-20%(test set), hoac co cach chia khac la 70-15-15 hoac 70-20-10 , thuong nguoi ta hay chia ti le data cua validation set = ti le cua test set
khi co cang it du lieu thi chia data cho training set cang nhieu , neu co nhieu data thi co the dung ti le 60-20-20 , co it data thi chia 80-10-10
the nao la it data va nhieu data: viec it hay nhieu con phu thuoc vao nhieu yeu to, se k co con so cu the, ma no phu thuoc vao tuong quan giua so hang va so cot gia su 1000 hang voi 2 cot la nhieu nhung 1000 hang voi 100 cot la it 
overfitting: la kieu mo hinh khi huan luyen rat tot nhung khi test lai rat toi 
de nhan ro duoc dieu nay trong qua trinh huan luyen thi trong qua trinh huan luyen performence cua model ngay cang phai tang len , loss value ngya cang phai be di , tuy nhien neu loss tren training set giam ma loss tren validation tang thi do la dau hieu cua overfitting
validation set co tac dung:
- kiem tra xem mo hinh co dang di dung huong hay khong
- kiem tra xem co bi overfitting hay khong
- ap dung ki thuat early stopping ( dung truoc thoi han toi muon ) : co the dung truoc so luong epoch ban dau dat ra. VD: toi dat muc tieu la 1 nam hoc de thi IELTS, tuy nhien khi hoc xong 6 thang , 3 thang lien tiep lam bai kiem tra va band diem khong tang len, toi quyet dinh dung hoc va di thi luon, do neu hoc nua thi band diem van se dung o muc do, cung nhu model neu performence cua model khong the tang len nua co nghia la cuoc huan luyen da cham dinh va co the di den buoc test 

co 1 phuong an khac duoc goi la k-fold cross validation: nhu binh thuong chung ta se co 3 set la training set, validation set, test set
tuy nhien chung ta co the lam nhu sau, bo test set la bo bat buoc phai co de kiem tra performence cua mo hinh vay nen co the loai bo nay ra va chung ta con 2 bo la training set va validation set
o bo validation set se la bo kiem tra xem mo hinh co di dung huong hay k va khong co tac dung update cho mo hinh vay chung ta co the su dung k-fold cross validation 
Gia su chung ta co so k bang 4, chung ta chia training set + validation set thanh 4 phan va chia thanh 4 lan 
chia :
traininig       training      training      validation

sau khi chia thanh 4 lan thi chung ta se lam nhu sau 
lan 1: training     trainning     training    validation 
lan 2: training     training      validation  training
lan 3: training     validation    training     training
lan 4: validation   training     training    training

sau khi chia thanh 4 lan nhu tren chung ta se co cac loss khac nhau va chi can cong tong chia trung binh la duoc 
cach tren giup chung ta khong can chia cung bo training va bo validation ma chung ta co the linh hoat bo validation -> lam cach nay thi se toi da hoa data cho training set do moi sample deu duoc tham gia vao qua trinh training -> cach nay dung khi it data qua va can toi da hoa data de training

cac bai toan trong supervised learning

1, classification (phan loai) ( gia tri huu han )
- Binary classification 
  + Fraud detection

  + Email spam detection
  + Dianostics

- Multiclass classification
  + Animals
  + Fruits
  + Flowers

o hai muc tren thi moi sample chi co 1 label thoi 
dang nang cao trong classification
1 sample co the co nhieu label 
- Multilabel classification 


cach danh gia 1 mo hinh (machine learning) cho bai toan classification
accuracy: ti le du doan dung / tong so du doan 
accuracy de tinh tuy nhien no kp luc nao cung mang lai nhieu thong tin 
trong thuc te , co luat bat thanh van , neu data mat can bang (gia su la binary , se co data la da so va co data la thieu so , thi thuong nguoi ta se quan tam den thieu so hon ), neu data can bang thi khong sao con neu data mat can bang thi nguoi ta se quan tam den thieu so hon 
gia su neu co 1 mo hinh chuan doan xem nguoi ta co bi ung thu hay khong va ti le nguoi bi ung thu chiem ti le nho thi nguoi ta se quan tam den ti le do hon la ti le nugoi khoe manh, va luc do accuracy khong phan anh duoc dieu gi ca 
accuracy khong tinh rieng cho tung class ma tinh chung 

metrics thay the cho accuracy  va dnah cho du lieu mat can bang : 
classification metrics : chung ta se chon ra class minh quan tam va de no la class positive va class con lai la negative
sau do se ve confussion metrics : no se co dang 2 hang 2 cot, hang la actual label va cot la predict label , du doan cua mo hinh (predict) se roi vao 1 trong 4 loai
t1: neu du doan cua predict label la positive va du doan cua actual la positive thi no se thuoc loai true positive 
t2: neu du doan dua ra la positive ma thuc te la negative thi se la False Positive (Type I error)
t3: du doan cua predict label la negative nhung actual la positive thi se la False Negative ( Type II error)
t4: du doan cua predict label la negative va actual cung la negative thi se la True Negative

confussion metrics chi co 2 class la predict class va actual class 


Phan tich gia tri trong tung loai : VD ve True Positive , o ve tren se bao gom 2 chu la True      va       Positive    , xet o ve Positive, de xac dinh no la positive hay negative no phu thuoc vao du doan cua mo hinh , neu mo hinh du doan la ve positive thi dang huong den class positive neu du doan ve negative thi se huong ve class negative
con ve ve True , de xac dinh no la true hay false , neu du doan va thuc te giong nhau no se la true con neu no khac nhau se la false 


        metrics                      Cong thuc                               Y nghia                                    De hieu

1       accuracy                    (TP + TN)/ALL                            Do chinh xac tong quat                     tong so luong du doan dung / tong so luong du doan ( no k phan chia negative hay positive) 
2       precision                   TP/(TP+FP)                               do chinh xac doi voi class positive        chi quan tam den class positive va trong nhieu truong hop class positive la class thieu so 
3       recall                      TP/(TP+FN)                               do bao phu doi voi cac du doan ve class    so luong sample dung ma model tim duoc ra trong du lieu thuc te 
                                                                             positive
4       F1 score                    (2*precision*recall)/(precision+recall)  trung binh dieu hoa giua precision va recall


gia tri cua accuracy, precision, recall, F1 score deu la tu 0->1, cang to thi cang tot
precision va recall la 2 gia tri nguoc nhau , neu tang precision thi recall giam va nguoc lai => khong bao gio tang dong thoi duoc ca precision va recall 

cach lam viec , nen xac dinh bai toan can dung precision hay recall de dieu chinh predict cua model dung voi huong do, neu khong the nao xac dinh dudoc 1 trong 2 cach tren thi su dung F1 score, khong bao gio duoc su dung F1 score lam phuong an dau tien 


Hieu ro hon ve precision 
gia su positive la con cho (a dog), TP + FP co nghia la tong so lan model dua ra du doan ve con cho

hieu ro hon ve recall 
gia su positive la con cho (a dog), TP + FN co nghia la thuc su co bao nhieu con cho (actual)


Gia su : minh moi crush di an va muon toi uu quan an ngon thi nen chon precision hay recall
Dap an: nen chon precision ( toi uu do chinh xac )
tai sao lai chon precision ma k chon recall, boi vi muon recall cao thi tren dia ban ha noi co bao nhieu quan an phai cho vao het ( ke ca quan ngon va khong ngon ), vay thi neu chia ti le ra de lay thi co xac suat lay phai quan khong ngon , vay nen recall la khong hop ly
con chon precision thi no se chon ti le chinh xac voi class positive la quan an ngon , tu do se cho ra ket qua co quan an ngon cao hon 

khi lam thong ke thi F1 score rat dep tuy nhien trong thuc te khong su dung duoc may ma chu yeu dung recall va precision 

se co cac muc do trong data: can bang , mat can bang, rat mat can bang 
mat can bang : ti le class da so voi thieu so duoi 10 lan 
rat mat can bang :  ti le class da so voi thieu so hon 10 lan

muon tang precision , chi can tang vong kiem tra va co su chat che hon 
muon tang recall, noi long dieu kien kiem tra ra 
trong linh vuc y te , nguoi ta uu tien recall, 
khi di lam can uu tien den tam ly khach hang 
trong linh vuc luat phap se uu tien precision


neu co nhieu hon 2 class , gia su co 3 hoac 4 hoac nhieu hon ve so class
thi chung ta se cai nao quan tam hon la positive con nhung cai con lai la negative 

4 cach: accuracy , precision, recall, F1 score chi dung o 1 muc nao do , vi input va sample va output la muc diem, muc diem se chay tu 0 -> 1, 0 la negative, 1 la positive , 0.5 la muc o giua neu tren 0.5 thi la positive, duoi 0.5 la nrgative tuy nhien neu thay doi nguoong moi 
F1 score la ti le 1:1 giua precision va recall 
no co ca F2 score va F0.5 score

neu class quan tam la da so thi dung accuracy con neu la thieu so moi lam nhung dang khac 

trong khoang gia tri tu 0->1 nhu ben tren co the dat 1 nguong la 0.5 lam moc, neu tren 0.5 thi gan positive va duoi 0.5 thi gan negative 
tuy nhien neu muon dat nhieu moc hon nhu 0.1, 0.3, 0.6,... thi nen dung metrics nao


(phan nay can xem lai )
metric nang cao                                                 Cong thuc 
1, True positive rate (= recall)                                TP/(TP+FN)
2, False Positive Rate                                          FP/(FP+TN) 

Theo tinh thuc te: VD nguoi bi ung thu la positive va nguoi khoe manh la negative 
thi False positive rate la ti le (tong so lan) du doan nguoi khoe manh bi du doan ung thu 
True positive rate va False positive rate ti le thuan voi nhau, tang cung tang giam cung giam 
ve 2 metric tren he truc toa do xOy, hoanh do la False positive rate, tung do la True positive rate 
dau tien se dat moc nho nhat la 0.0 , di chuyen dan cac moc len la 0.01, 0.02,....., 0.99, 1.0 o moi moc do se tinh gia tri cua True positive rate la bao nhieu va False positive rat la bao nhieu 
moi khi cham duoc mot diem thi se dich len nguong moi, sau khi cham het thi se noi tat ca cac diem lai voi nhau va duong thang do duoc goi la Receiver Operating Characteristics curve (ROC curve)

khi model co gia tri = 0 thi diem do se nam o goc tren cung ben phai 
gia su neu model = 0 thi co nghia model du doan ai cung bi ung thu, va true positive rate = 1 ( recall la tim ra nguoi ung thu ma ai cung ung thu thhi gia tri = 1), false positive rate = 1 ( tat ca nguoi khoe bi chuan doan ung thu ) 
khi tang nguong len thi true positive rate va false positive rate se giam , vi neu theo vi du tren neu tang nguong len thi se bi lot mat may nguoi co dau hieu nhe cua ung thu nen recall bi giam, va dong thoi so luong nguoi khoe cung se giam nen false positive rate cung giam 
ROC curve se cho goc nhin tong quat ve performance cua model tren nhieu nguong khac nhau 
ROC curve se bat dau o goc tren cung ben phai va ket thuc o goc duoi cung ben trai 
diem hoan hao cho mo hinh ( mo hinh du doan khong bao gio sai ) la true positive = 1 va false positive = 0 , khong bao gio dat duoc mo hinh nay 
diem perfect classifier la true positive rate= 1 va false positive rate = 0 , va di tim diem nao cang gan diem perfect classifier thi model se co xacs suat prediction lon 
lam cach nao de xac dinh diem do, chugn ta se ve cac hinh tron dong tam , voi tam la perfect classifier va khi xuat hien diem tiep xuc giua duong tron va ROC curve thi diem do la diem can tim , sau do giong diem do xem gia tri true positive bang bao nhieu va false positive bang bao nhieu, tu do di tim nguong co gia tri tren 
gia su neu co 2 mo hinh va co 2 ROC thi se xem ROC cua mo hinh nao nam tren ROC cua mo hinh kia trong phan lon thoi gian thi day la mo hinh tot hon 
duong random classifier,    duogn ROC cang nam tren duong random classifier thi cang tot 
trong thuc te duogn ROC se zic zac rang cua  chu khong muot ma 

neu co nhieu mo hinh va co nhieu duong ROC thi ta se lay tam la goc tren cung ben trai sau do se duong tron dong tam diem tiep xuc giua duong tron va ROC cua mo hinh nao xuat hien dau tien thi mo hinh do se tot hon 

nhuoc diem cua ROC:
neu nhu Recall, accuracy, precision , f1 score la cac con so thi se de dang so sanh voi nhau , tuy nhien ROC lai la cac duong ve nen se kho so sanh voi nhau 

cach so sanh giua cac ROC: so sanh dien tich duoc tao ra boi ROC va truc hoanh (AUC : Area under the ROC curve )  , AUC cang cao -> duong ROC cang gan voi diem perfect classifier
AUC cua random classifier la 0.5 




2, REgression (hoi quy) (gia tri vo han) 
- House price estimation
- Stock prediction 
- Temperature forecast 


cac danh gia mo hinh trong supervised learning 
regression : 

dung 2 phuong phap
mean absolute error = 1/N x sigma chay tu 1 -> N x | y prediction - y actual |

Root mena squared error ( RMSE) =   sqrt(1/N x sigma chay tu 1 -> N x ( y prediction - y actual ) **2 

ca hai cai tren deu la danh gia truc quan sai so giua thuc te va du doan 

machine learning pipeline (cac buoc xay dung mo hinh machine learning ) bao gom 7 step
step 1: Data collection : thu thap du lieu 
step 2: statistics : hieu du lieu thong qua thong ke 
step 3: Data preprocessing : Tien xu ly du lieu
step 4: Data visualization : Truc quan hoa du lieu
step 5: Model building : Xay dung va huan luyen mo hinh
step 6: Model evaluation : danh gia mo hinh
step 7: Model deployment : Trien khai mo hinh 

phan tich tung buoc 
I.  step 1: Data collection 
day se la phan khong duoc dong vao neu van con dang di hoc, tuy nhien khi di lam day se la 1 trong nhung phan can xu ly nhiue nhat, voi moi yeu cau cua cap tren hoac cua khach hang la muon xay dung 1 mo hinh du doan gia nha, hoac du doan benh nhan co bi benh hay khong 
neu cong ty co mot doi ngu ve data engineer roi thi chung ta co the su dung data tren cloud va may man hon neu no la labeled data thi cang tot con neu ma no kong phai labeled data va toi te hon la chung ta phai tu di tim kiem data 
chung ta se can danh nhan cho du lieu de chuyen tu unsupervised learning sang supervised learning, co the di hoi nhung nguoi trong linh vuc do ( nhu du doan benh nhan co ung thu khong thi cam data den hoi bac si ), hoac thue 1 ben cong ty thu 3 de hoc xu ly 

trong thuc te khong phai model chi can train 1 lan ma mang di deploy duoc mai ma can train lai sau 1 khoang thoi gian ( vi du 1 model ve linh vuc bong da, khi trien khai mo hinh vao mua he no se co nhung dac diem thoi tiet khac, tuy nhien khi den mua dong dac diem thoi tiet se khac vi vay chung ta can train lai mo hinh de no phu hop voi dieu kien thoi tiet do )
trong thuc te khoang 1 quy hoac nua nam se can train lai mo hinh 1 lan de model update voi du lieu moi



II.  step 2: Statistics
Sau khi co du lieu can ngoi lam thong ke , de co goc nhin ve du lieu do , muon mo hinh hieu du lieu minh can hieu ve du lieu truoc , xem dang du lieu la gi, xem du lieu co bao nhieu hang nhieu cot 

III.  step 3: data preprocessing 
dua du lieu tu dang may moc khong hieu thanh dang may moc co the hieu duoc 
















"""