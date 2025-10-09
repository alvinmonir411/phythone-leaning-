# temp = -5
# is_raining = True

# if temp > 29 or temp < 0 or is_raining:
#   print('cancle outdoor plan')
# else : 
#   print('okay now i can go out door')
  
  
# # conditonal expression  
# x= 3
# y= 6

# maxNumber = x if x > y else y

# miniMum = x if x < y else y
# print(miniMum)


# string method

name = 'monirnobb'
 # check the char
# result = len(name)

# for find first things
# firstm = name.find('r')
# find the last one 
# lastW = name.rfind('o')
# capitalize = name.capitalize()
# allcapita = name.upper()
# alllower = name.lower()
#  -------------
# chekc only digit
# name = '123'
# result = name.isdigit()

# print(result)

# test
while True :
 userName = input('inter your Name: ')
 
 if len(userName) > 12 :
  print('you cant enter more than 12 chareacters')
 elif ' ' in userName:
  print('found space')
 elif userName.isdigit() :
   print('you cant use number')
 else:
   print(f'welcome mr {userName}')
   break
