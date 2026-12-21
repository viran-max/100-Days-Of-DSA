def is_power_of_two(n: int) -> bool:
    if n <= 0:
        return False

    flag = True
    power = n

    while power > 1:
        if power % 2 != 0:
            flag = False
            break
        power = power // 2

    return flag
        

print(is_power_of_two(1)) 
print(is_power_of_two(16))
print(is_power_of_two(3))    
print(is_power_of_two(0))    
print(is_power_of_two(-8))   
print(is_power_of_two(1024)) 