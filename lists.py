# lists

lists = [ "momina" , "ammara" ,"jannat", "umer"]

lists.append("ahmad")
print("new list appended" , lists)

#sort
numbers = [2,6,4,8,9]
numbers.sort()
print("Sorted numbers" , numbers)

#pop
list = ["momina" , "jannat" , "ali"]
list.pop()
print("popped list", list)

#remove
list.remove("momina")
print("removed list" , list)

#index and slicing

print("Sliced list", list[0:1])
print("length", list[0])

symbols = {
    "name": "momina",
    "id": 5,
    "age": 18,
}

list1 = [ 3,4,5,6,7]
list2 = [ 2,6,8,9,4]
list3 = list1 + list2
print("list 3 is ", list3)

print("dictionary", dict(zip(list1,list2))) 
#pop and get

symbols.pop("age")
print("popped symbol", symbols)

symbols.get("id")
print("id is" , symbols)