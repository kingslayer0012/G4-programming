list_name = []
list_name.append(10)
list_name.append("Hello")
list_name.append(15 - 5)
list_name.append("Item 4 at index 3")
list_name.append(5)
for item in list_name:
   if type(item) == str:
       print(item)
