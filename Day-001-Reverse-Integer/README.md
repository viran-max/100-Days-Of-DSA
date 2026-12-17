# Question Day 001: Reverse Integer: 
Ek integer x diya hai , uske digits ulte karke return karo. Agar reversed number 32-bit range se bahar jaye , to 0 return karo.

Link : Link: https://leetcode.com/problems/reverse-integer/
Difficulty: Medium 

Rule : 
str() ya slicing [::-1] use nahi karni . Sirf maths se karo.


## Approach 
1.function create kia
2.rev name ka variable banaya assign inital 0
3.then sign name ka variable alag se banaya to store negative or positive sign agar negative hai toh -1 otherwise 1
4.user value ko positiive number me convert kia through abs function
5.loop lagaya while x > 0
6.digit name ka variable banaya jo last digit lega number ki through % 10
7.rev variable ko modify kiya through rev * 10 + digit will simply store the last digit into rev
8. then x ka last value ko remove krdiya through // 10.
9. rev ko sign ke sath multiply krdia which simply do ki user ki value ke according hojaye like negative tha toh negative positive hai toh postive hi rahega
10.question ke according 32 bit vali value hi rahe isliye condition laga di agar rev chota hua 2**31 or  rev > 2**31 -1 se toh return 0 kardo
11.return the reverse and check through print statement

# complexity 
- Time : O(log10 x) , yaani digits ki ginti 
- Space : O(1)

## Aaj kya sikha:
- '%'last digit nikalna aur '//' se last digit hatana 

- 32-bit overflow check

- abs function postiive number convert me 
- short-hand if else





