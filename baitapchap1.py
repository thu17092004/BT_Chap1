"""
#bai1
print("Bài 1")
x = 1
y = 2.37 
z = "Đã xong bài 1"
print (x)
print (y)
print (z)
#bai2
print("Bài 2")
ten = input('Vui lòng nhập tên của bạn:')
print (f'Xin chào, {ten}')
 
#bai3
print("Bài 3")
x = 3.14
print(f'Kiểu dữ liệu của x là: {type(x)}')

#bai4
print("Bài 4")
PI = 3.14
r = 5
chuvi = 2*PI*5
print(f'Chu vi hình tròn có bán khính bằng 5 là: {chuvi}')

#bai5
print("Bài 5")
a = int(input('Nhập số thứ nhất: '))
b = int(input('Nhập số thứ 2: '))
tong = a+b
hieu = a-b
tich = a*b
thuong = a/b
print(f'Tổng 2 số là: {tong}')
print(f'Hiệu hai số là: {hieu}')
print(f'Tích hai số là: {tich}')
print(f'Thương hai số là: {thuong}')

#bai6
print("Bài 6")
def sum_two_numbers(a,b):
    return a+b
sum = sum_two_numbers(3,4)
print(f'Tổng hai số là: {sum}')

#bai7
print("Bài 7")
name = "Thu"
age = 21
average_score = 7
print(f'Kiểu dữ liệu của {name} là: {type(name)}')
print(f'Kiểu dữ liệu của {age} là: {type(age)}')
print(f'Kiểu dữ liệu của {average_score} là: {type(average_score)}')
age_next_year = age + 1
doubled_score = average_score*2
print(f'Kết quả là {age_next_year}, có kiểu dữ liệu {type(age_next_year)} ')
print(f'Kết quả là {doubled_score}, có kiểu dữ liệu {type(doubled_score)} ')

#bai8
print('Bài 8')
def is_even(n):
    return bool(n%2 == 0)
number = int(input('Nhập số: '))
print(is_even(number))

#bai9
print("Bài 9")
so_a = int(input('Nhập số thứ nhất: '))
so_b = int(input('Nhập số thứ hai: '))
so_c = int(input('Nhập số thứ 3: '))
print(f'Số lớn nhất là {max(so_a,so_b,so_c)}')

#Bài 10
print('Bài 10')
def greet(texts, mes="Student"):
    print(f'{texts}, {mes}!')
greet("Xin chào")

#bai11
print("Bài 11")
myage = int(input('Vui lòng nhập tuổi của bạn: '))
if myage>=1 and myage<=120:
    print('Người dùng nằm trong độ tuổi từ 1 đến 120')
else:
    print('Người dùng không nằm trong độ tuổi từ 1 đến 120')

#bai 12
print('Bài 12')
dem_a = input('Nhập chuỗi: ')
count_a = dem_a.count('a')
print(f'số lần xuất hiện của kí tự a là: {count_a}')

#bai13
print("Bài 13")
chuoi = "123"
chuyen = int(chuoi)
tichchuyen = chuyen*2
print(f'kết quả chuyển đổi là: {tichchuyen}')

#bai 14
print('Bài 14')
c = float(input('Vui lòng nhập độ C: '))
f= ((c*9)/5)+32
print(f'Kết quả chuyển sang độ F là: {f}')

#Bài 15
print('Bài 15')
def chisoBMI(m,h):
    #m=float(input('Vui lòng nhập cân nặng của bạn: '))
    #h=float(input('Vui lòng nhập chiều cao của bạn: '))
    BMI = m/(h*h)
    print(f'Chỉ số BMI của bạn là: {BMI:.2f}')
chisoBMI(60,1.65)

#bài 16
print('Bài 16')
try:
    a = int(input('Số nguyên thứ nhất: '))
    b = int(input('Số nguyên thứ hai: '))
    if b == 0:
        print(' Vui lòng nhập thông tin hợp lệ')
    else:
        thuong = a/b
        print(f'Thương hai số nguyên là: {thuong:.2f}')
except ValueError:
    print(' Vui lòng nhập thông tin hợp lệ')

# bài 17
print('Bài 17')
import math
try:
    a = int(input('Nhập số: '))
    if a >= 0 :
        canbachai=math.sqrt(a)
        print(f'Căn bậc hai của {a} là: {canbachai:.2f}')
    else:
        print('Vui lòng nhập số nguyên lớn hơn hoặc bằng 0')
except:
    print("Vui lòng nhập thông tin hợp lệ!")
    
# bài 18
print("Bài 18")
try: 
    a = float(input('Nhập số thứ nhất: '))
    b = float(input('Nhập số thứ hai: '))
    if a >= 0 :
        tong = a+b
        print(f'Tổng hai số là: {tong}')
except:
    print("Vui lòng nhập thông tin hợp lệ!")

#bài 19
print("Bài 19")
import math
try:
    a = int(input('Nhập số: '))
    if a >= 0 :
        giaithua=math.factorial(a)
        print(f'Giai thừa của {a} là: {giaithua}')
    else:
        print('Vui lòng nhập số nguyên lớn hơn hoặc bằng 0')
except:
    print("Vui lòng nhập thông tin hợp lệ!")
"""
#bài 20
print("Bài 20")
try:
    a = input('Nhập chuỗi: ')
    if a=="":
        print(' Vui lòng nhập nhập chuỗi')
    else:
        dem = len(a)
        print(f'Độ dài của chuỗi là: {dem}')
except ValueError:
    print(' Vui lòng nhập thông tin hợp lệ')