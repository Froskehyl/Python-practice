#warmup
#artist = "Namgar"
#song = "Camels toe"

#print("Now playing:", song, "by", artist)

#task2 - lage liste med tre venner på ulike rader
#friend1 = "Daniel"
#friend2 = "Darrow"
#friend3 = "Mirna"

#print("The guest is:")
#print("Nr1: ", friend1, "\nNr2: ", friend2, "\nNr3: ", friend3)

#task3
#item = "Monster"
#quantity = 6
#unit_price = 29
#pant = 2

#print("The cost of 6 monster drinks including pant is ", quantity*unit_price + pant*quantity, "kr")

#task4
#city = "Bergen" # viser byen
#temperature = 14.5 #temp i c
#print("Weather in", city) #printer en linje med byens værmelding
#print(temperature, "degrees") #viser temp på en annen linje

#task5
#item = "Monster" #viser produktet
#quantity = 6 #hvor mange monster
#unit_price = 29 #pris per boks
#pant = 2 #pant per boks

#neste her printer beregningen av den totale prisen for 6 bokser med monster
#print("The cost of 6 monster drinks including pant is ", quantity*unit_price + pant*quantity, "kr")

#task6
#city = "Oslo"
#temperature = 16.5
#humidity = 60
#is_raining = True

#print(city, type(city))
#print(temperature, type(temperature))
#print(humidity, type(humidity))
#print(is_raining, type(is_raining))

#task7 - debugging
#age = 20
# the problem was over here because it was written as a str, and the program could not calculate with text
#print("Next year you will be", age + 1)

#task8
#movie = input("What is your favorite movie? ")
#year = int(input("What year did it get released? "))
#print("Your movie is", movie, "and it got released in", year)

#task9 - personality quiz
#animal = input("What is your favorite animal? ")
#trait = input("What personality trait do you like the most about yourself? ")
#country = input("What is your favorite holiday destination? ")

#print("A", trait, animal, "living in", country + ",", "that sounds like you!")

#task9
#number1 = int(input("Enter a number "))
#number2 = int(input("Enter another number "))

#if number1 > number2:
    #print(number1, "is greater than", number2)
#else :
        #print(number2, "is greater than", number1)

#task10 - legge til skatt på pris
#price = input("What is the price? ")
#price = float(price)

#print("The total price is", price + price*0.25)


#task11 BMI-kalkulator
#weight = int(input("What is your weight? "))
#height = float(input("What is your height? "))

#print("Your BMI is", weight / height ** 2)


#task12
#SJEKK DENNE - SOL 14 I ARKET

#task13
#width = input("What is the width? ")
#height = input("What is the height? ")
#width = int(width)
#height = int(height)

#area = width * height
#perimeter = 2 * (width + height)

#print("The area is", area)
#print("The perimeter is", perimeter)


#task14
#SJEKK DENNE - SOL 16 PÅ ARKET


#Project A - Bill splitting calculator
#total_sum = input("What is the total sum of your bill? ")
#people = int(input("How many people to split the bill? ")) #int because there cant be any decimel person
#total = float(total_sum) #converting it to float so it can calculate the total perfectly

#each_person = int(total / people) #to make print easier for myself

#print("Each person should pay", each_person, "kr")


#Project B - average grade calculator
#grade1 = input("Enter a first grade ")
#grade2 = input("Enter a second grade ")
#grade3 = input("Enter a third grade ")

#grade1 = float(grade1)
#grade2 = float(grade2)
#grade3 = float(grade3)

#average = (grade1+grade2+grade3)/3

#print("The average is", average)


#Project C - currency converter
#amount = input("What is the amount in NOK? ")
#amount = float(amount)

#currency_eur = 10.85
#currency_usd = 9.32

#print("The amount in EURO is", amount/currency_eur)
#print("The amount in USD is", amount/currency_usd)


#EXTRA CHALLENGES

#2.1
#sentence = str(input("Please write a sentence "))
#length = len(sentence)
#print("The letter count is", length)

#2.2
#word = input("Please enter a word you like ")
#print(word, "backwards is", word[::-1])

#2.3
#word = input("Please enter a word ")
#slice(word)
#if slice(word) == word:
    #print("The word is palindrome")
#else:
    #print("The word is not palindrome")

print("Hey")


