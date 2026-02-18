# Урок  8 
########################### Задание 1#####################
#Напишите функцию, которая будет открывать заранее созданный тхт файл и выводить содержимое на экран (тхт файл необходимо создать и наполнить самостоятельно).
import os 
def Open_file():
    os.chdir("C:/Users/1/Desktop/Python_Lesson/9/")
    with open('test.txt') as File:
        read_File = File.read()
        print(read_File)

Open_file()
print('\n\n')


########################### Задание 2#####################
#Напишите функцию, которая будет выводить информацию о всех файлах и подкаталогах в произвольной папке на вашем ПК.

def all_catalog():   
    print(os.listdir())
all_catalog()
print('\n\n')


########################### Задание 2#####################
#Написать функцию, которая будет открывать файл №1 находить в нем целые числа и записывать их в файл №2 (файл №1 создать самостоятельно).

def read_all(): 
    rez = '' 
    with open('test.txt') as File:  
        read_File = File.read() 
        massiv = read_File.splitlines()
        # print(massiv)
        for i in massiv:
            try:
                if float(i)%2 == 0 :
                    print('Целое число : ' + str(i)) 
                    rez+=i+ '\n'
                else:
                    print('Не целое число : ' + str(i))
            except:
                    print('Это не числа '+ str(i))
            finally:
                File.close()
    
    os.chdir("C:/Users/1/Desktop/Python_Lesson/9/")
    with open('done.txt', 'w') as File_2:
        print(str(rez))
        File_2.write(str(rez))
    File_2.close()
read_all()


