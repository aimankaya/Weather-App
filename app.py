import os
import module as md

isTrue = True

while isTrue:
    print("=====================")
    print("Welcome to WeatherApp")
    print("=====================")
    print("1.Choose your cities")
    print("2.Your current location")
    print("3.Exit")
    print(" ")
    
    try:
        option = int(input("What you want bro?: "))
    except ValueError:
        print("Invalid input.It must be a number")
    os.system('cls')
        
    if option == 1:
        md.chooseCities()
    elif option == 2:
        md.CurrentLocation()
    else:
        md.exit()
    
    os.system('cls')

