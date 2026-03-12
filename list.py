myList=["Sumit","Chaitainya","Shripad"]
# print(myList)
# print(type(myList))
# print(myList[0])
# print(myList[1])    
# print(myList[2])
# print(myList[-1])
# print(myList[2:5])
# print(myList[:5])
# print(myList[1:])
# print(myList[1:8:2])
# print(myList[::-1])

# myList.insert(1,"Raut")
# print(myList)

newList = myList.copy()
print(newList)
print(myList)

# 2D list
myList = [["Sumit","Raut"],["8459281934"],[123456789,"SSS"]]
print("Example of 2D list ")
print(myList[0][0])
print(myList[0][1])
# print(myList[1][1])
print(myList[1][0])
print(myList[2][0])
print(myList[2][1])

list1 =["Sumit","Raut"]
print(list1*2)

list2 = [50,25.50,'Sumit']
del list2[2]
#deleting full list del list2
# list2.clear() clears the list
print(list2)