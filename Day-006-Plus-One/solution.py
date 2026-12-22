def plus_one(digits: list[int]) -> list[int]:
    
    n = len(digits) 
    for i in range(n-1,-1,-1):
        if digits[i] < 9:
            digits[i] += 1
            return digits

        elif digits[i] == 9:
            digits[i] = 0

    digits.insert(0,1)

    return digits
        

print(plus_one([1, 2, 3])) 
print(plus_one([4, 3, 2, 9])) 
print(plus_one([9]))  
print(plus_one([9, 9, 9]))     
print(plus_one([0]))      