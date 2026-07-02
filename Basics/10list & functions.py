import copy

lucky_numbers = [1,2,3,4,5,6,7,8,9]
friends=["syed", "ameen", "pasha", "azam", "ajju"]
# print(lucky_numbers)
friends.extend(lucky_numbers)#adds other elements in the list
friends.append("Arshu")#adds a specific elements in the list
friends.insert(2,"ansar")
friends.remove("syed")#removes only specific element in the list
friends.clear()#clears all elements in the list
friends1=["hi","a", "hello", "hey", "los siento"]
print(friends1.pop())#gives the last element in the list
# print(friends.index("ameen"))#gives the index of element
print(friends1.count("hi"))
friends1.sort()#arranges the order of elements
print(friends1)
friends1.reverse()
print(friends1)
friends1 = friends.copy()
print(friends1)
