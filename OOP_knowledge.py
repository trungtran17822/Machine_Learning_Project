"""
Bai moi: Lap trinh huong doi tuong ( OOP)
co 2 huong lap trinh la : lap trinh huong cau truc va lap trinh huong doi tuong
lap trinh huong cau truc la nhung gi lam tu dau den gio, dong nao viet tren thi chay truoc, dong nao viet duoi thi chay sau
lap trinh huong doi tuong (OOP: object oriented programming) : cac hanh vi va thuoc tinh cua 1 doi tuong se duoc dong goi lai thanh nhung nhung lop chuyen biet, chuyen nghiep

Class & Object:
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


"""