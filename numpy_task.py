import numpy as np

marks = np.array([78, 65, 89, 45, 92, 56, 73, 88, 61, 95])
ages = np.array([20, 21, 19, 22, 20, 23, 21, 19, 22, 20])
sales = np.array([12000, 15000, 8000, 22000, 18000, 9500, 14000, 25000, 11000, 20000])

arr1 = np.arange(10,31)

arr2 = np.zeros(10)

arr3 = np.ones(8)

arr4 = np.arange(2,21,2)

print("Elements",marks.size)
print("Dimentions",marks.ndim)
print("Shape",marks.shape)
print("Datatype",marks.dtype)

print(marks[0],marks[-1],marks[2],marks[4])

print(marks[:5])

print(marks[-4:])

print(marks[::2])

print(marks[::-1])

print(marks + 5)

print(sales * 1.10)

print(sales.sum())

print(marks.mean())

print(marks.max(),marks.min(),marks.max() - marks.min())

print(marks[marks > 75])

print(marks[marks < 60])

print(marks[(marks >= 60) & (marks <= 90)])

print(sales[sales > 15000]) 

print(np.sum(marks > 80))

marks_updated = np.where(marks < 50, 50 , marks)
print(marks_updated)

numbers = np.arange(1, 13).reshape(3, 4)

print(numbers[0])       # First row
print(numbers[-1])      # Last row
print(numbers[:,0])     # First column
print(numbers[:,-1])    # Last column

print(numbers[0,1:3], numbers[1,1:3])

print(numbers.sum(axis=1))  # Row-wise
print(numbers.sum(axis=0))  # Column-wise

print(np.sort(marks))

print(np.sort(sales)[::-1])

print(np.argmax(marks))

print(np.argmin(marks))

print(marks - marks.mean())

arr = np.array([10,20,10,30,20,40,10,50,30])
print(np.unique(arr))

nums = np.arange(1, 51)
print(nums[nums % 2 == 0])   # Even
print(nums[nums % 2 != 0])   # Odd
print(nums[nums % 5 == 0])   # Divisible by 5

matrix = np.arange(1, 17).reshape(4,4)
print(matrix.max(), matrix.min())
print(matrix.sum(axis=1))  # Row sums
print(matrix.sum(axis=0))  # Column sums

a = np.array([10,20,30,40,50])
b = np.array([5,15,25,35,45])
print(a+b, a-b, a*b, a/b)

categories = np.where(marks >= 90, "Excellent",
             np.where(marks >= 75, "Good",
             np.where(marks >= 50, "Average", "Needs Improvement")))
print(categories)
