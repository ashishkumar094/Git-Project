def sum(n):
    su = 0
    for i in range(0,n+1):
        su += i
    return su


n = int(input('Enter number : '))
print(sum(n))


# def sum(n):
#     su = 0
#     for i in n:
#         su += i
#     return su
#
#
# n = [1,2,3,4,5,9]
# print(sum(n))
