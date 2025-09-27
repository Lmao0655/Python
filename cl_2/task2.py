name = input("Enter your name: ").capitalize()

surname = input("Enter your last name: ").capitalize()

birth = int(input("When were you born (year)? "))

homeland = input("Where are you from? ")

age = int(2022 - birth)

if age < 100:   # не помню какой возраст считается неправдеподобным :/
    print("Hello,", name, surname + ". You are", age, "years old.",\
          "You are living in", homeland + ".")
else:
    print("Hello,", name, surname + ".", str(age) + "?", "You are the Ancient One, huh?", \
          "You are living in", homeland + ".")

input()