# Take input from yhe user
num = int(input("Enter a number: ")) 


# Initialize sum
sum = 0

# Find the sun of the cube of each digit
temp = sum 
while temp > 0:
    digit = temp % 10
    sum+= digit ** 3
    temp //= 10 


# Display the result
if num == sum:
    print(num, "is an armstrong number") 
else: 
    print (num, "is an not an armstrong number") 

