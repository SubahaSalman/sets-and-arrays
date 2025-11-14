import array as arr

array_num = arr.array('i', [1,2,3,4,3,5,3])

print("Original array = ", array_num)

print("Number of times '3' has ocurred in the array: ", str(array_num.count(3)))

array_num.reverse()
print("Reversed array:", str(array_num))
