#problem
amount = [100,200,300]
discount = 10 # 10 persent discount has been given
 
final_prices = []

for price in amount :
    after_discount = price-(price*discount/100)
    final_prices.append(after_discount)
print(final_prices)

#numpy solution broadcasting
import numpy as np


prices = np.array([100,200,300])
discount = 10
final_price = prices - (prices*discount/100)
print(final_price)

#add two matrix
arr1 = np.array([[10,20,30],[40,50,60]])
arr2 = np.array([60,70,80])
new = arr1+arr2
print(new)