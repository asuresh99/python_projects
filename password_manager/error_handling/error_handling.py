#Errors

a_dictionary = {'key':'value'}
fruit_list = ['Apple', 'Banana', 'Pear']
text = 'abc'

# try:
#     file = open('a_file.txt') 
#     print(a_dictionary['key'])
#     fruit = fruit_list[2]
#     print(text + 'a')
# except FileNotFoundError:
#     file = open('a_file.txt', 'w')
#     print('File not found')
# except KeyError as error_message:
#     print(f'The key {error_message} does not exist.')
# except IndexError as error_message:
#     print(f'{error_message}')
# except TypeError as error_message:
#     print(f'{error_message}')
# else:
#     content = file.read()
#     print(content)
# finally:
#     raise KeyError('This is an error.')

while True:
    try:
        height = float(input('Height: '))
    except ValueError:
        print('Please input only integers.')
    else:
        if height > 8:
            print('Please in put a height that is in normal range.')
        else:
            break
            



weight = float(input('Weight: '))




bmi = height / weight ** 2
print(bmi)






    