# string indexing  start with []
# step is  [start : end: step  ]
# 
# learn flags  for fomate 

# price1 = 5.8534
# price2 = 3.740375
# price3 = 6.75095
# print(f'price: ${price1:.3f}')
# price1 = 3.4567

# print(f'price is: ${price1 :.10}') #this is for spce after the price is 

# learn while loop 

# age = int(input('type your age: '))
# while age < 0 :
#   print('you are  not adult ')
#   age = int(input('type your age: '))
# print('ok now you can enter ')

# food = input('type your food "q" for quit: ')
# while not food == 'q' :
#   print('type another food')
#   food = input('type your another  food "q" for quit: ')
# print('your order is placed')  
  
# num = int(input('enter your number 1-10: '))
# num = int(input('enter your number 1-10: '))
# while num <= 0 or num > 10 :
#   print('enter a valid  number')
#   num = int(input('enter your number 1-10: '))
# print(f'you num is {num}')    

princple = 0
rate= 0
time= 0
while princple <= 0:
  princple = float(input('enter your priceple amount: '))
  if princple <=0 :
    print('princeple cant be less then or equla 0 ')
while rate < 0:
  rate = float(input('enter the rate of interest: '))
  if rate < 0:
    print('interest rate cant be lestthan or equal 0')
while time <=0:
  time= float(input('type how many years: '))
  if time <=0:
    print('time cant be lestthan or equal 0')
          
result = princple * pow((1 + rate /100), time)

print(f'you amount is: {princple} & time is : {time} so you blance is : {result: .2f}')












