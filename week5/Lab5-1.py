def sum_even_numbers(*line) :# *把元素蒐集成tuple
    sum = 0
    for i in line :
       if (i % 2 == 0):
           sum += i 
    print(sum)

while (1) :
    line = input()
    if (line == "END") : 
        break
    numbers = map(int, line.split())
    sum_even_numbers(*numbers)# *把串列拆開
