import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

#easy level
# password = " "
# import random
#
# for lt in range(0, nr_letters):
#     l = random.randint(0, 26)
#     password +=  letters[l]
# for sy in range(0, nr_symbols):
#     s = random.randint(0, 9)
#     password += symbols[s]
# for nu in range(0, nr_numbers):
#     n = random.randint(0, 9)
#     password += numbers[n]
#
# print(password)

password_list = []
for lt in range(0, nr_letters):
    password_list.append(random.choice(letters))
for sy in range(0, nr_symbols):
    password_list.append(random.choice(symbols))
for nu in range(0, nr_numbers):
    n = random.randint(0, 9)
    password_list.append(random.choice(numbers))

# print(password_list)
random.shuffle(password_list)
# print(password_list)
password = ""
for char in password_list:
    password += char
print(f"Your password is: {password}")
