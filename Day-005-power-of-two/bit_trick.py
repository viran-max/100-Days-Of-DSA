def is_power_of_two(n:int) -> bool:
    return n > 0 and (n & (n-1) == 0)

print(is_power_of_two(1)) 
print(is_power_of_two(16))
print(is_power_of_two(3))    
print(is_power_of_two(0))    
print(is_power_of_two(-8))   
print(is_power_of_two(1024)) 