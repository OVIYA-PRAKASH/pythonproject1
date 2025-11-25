# nums=[1,2,3,4,5,6]
# squared_nums=[x**2 for x in nums]
# print(squared_nums)  
def fibonacci(n):
  first=0
  second=1
  while n>0:
    third=first+second
    first=second
    second=third
    n=n-1
  print(third)
n=int(input("Enter n:"))
fibonacci(n)