"""
Filename: <Data_Cleaner>
Author: <Melendez,Jacob>
Created: <12/7/2026>
Instructor: Burgess
"""
raw_data = [42, "3.14", True, "error", 100, False, "25", 9.81, "N/A", 0]
list_booleans = []
list_numbers = []
list_strings = []
for i in range(len(raw_data)):
   if type(raw_data[i]) == bool:
      list_booleans.append(raw_data[i])
   elif type(raw_data[i]) == int:
      list_numbers.append(float(raw_data[i]))
   elif type(raw_data[i]) == str:
      list_strings.append(raw_data[i])
   elif type(raw_data[i]) == float:
      list_numbers.append(raw_data[i])
print("these are booleans:",list_booleans)
print("\nthese are numbers:" ,list_numbers)
print("\nthese are strings:" ,list_strings)