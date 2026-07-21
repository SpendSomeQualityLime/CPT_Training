# Handle index error while acessing list elements if it isout of range handle it

l = [1,2,3,4,5,6,7,8,9,10]
try:
    print(l[10])
except IndexError as e:
    print(e)