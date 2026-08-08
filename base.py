# # 这是变量
# name = 'testname'
# age = 20
# height = 90
# is_student = False
# 
# print(name)
# print(age)
# print(height)
# print(is_student)
# 
# # 列表就是一组数据，用方括号包起来
# number = [0, 1, 2]
# 
# # 就是取下标
# # 这是获取第一个数字
# print(number[0])
# # 这是获取第三个数字
# print(number[2])
# # 这是获取列表长度
# print(len(number))
# 
# # 列表就是一组数据，用方括号包起来
# 
# def add_two_numbers(a, b):
#     result = a + b
#     return result
# 
# x = add_two_numbers(5, 3)
# print(x)
# y = add_two_numbers(10, 20)
# print(y)



def add_numbers(a, b):
    return a+b

# 这是一组测试数据，测试输入1，测试输入2 ，预期结果
test_dataA = [(1,2,3),(4,5,9),(3,5,100)]

for data in test_dataA:
    print(data)
    x, y, excepted = data

    re = add_numbers(x, y)
    print(re)
    if re == excepted:
        print (f"{x}+{y}=={excepted} 对")
    else :
        print(f"{x} + {y} == {re} x 期望是 {excepted}")