#Дана строка, содержащая цифры и строчные латинские буквы. Если буквы в строке упорядочены по алфавиту, то вывести 0; 
#в противном случае вывести номер первого символа строки, нарушающего алфавитный порядок.

s = input("Введите строку: ")

prev_letter = ""
result = 0

for i in range(len(s)):
    char = s[i]
    
    if char.isalpha():
        if char < prev_letter:
            result = i
            break
        
        prev_letter = char

print(result)
