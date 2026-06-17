
temperatures = [32,32.5,60,45.5,70.5,70.88,65.5]

total = 0
for i in temperatures:
    total = total+i
    i =i+1
print(total) 

aveg = total/len(temperatures)
print(aveg)