number_input = int(input("Enter a number: "))

if number_input % 2 == 0:
    print('even number')
else:
    print('odd number')



input_text = input("Enter a string: ")

if input_text == input_text[::-1]:
    print("Yes, it's a palindrome")
else:
    print("No, it's a palindrome")
