user_age = input ("Please Enter Your age :",)
age = int(user_age)
if age>= 18:
    print("You are an Adult.")
else:
    print("You are a Minor.")

print("\n--- Movie list ---")
favourite_movie = ['Cloudy with chance of meatball', ' John wick : franchise', 'nayak']
for movie in favourite_movie:
    print(favourite_movie)

print('\n --- multiplication function---')
def multiply (a,b):
    result = a*b
    return result
answer = multiply(5,6)
print(' product of 5 and 6 is :', answer)


print('\n--- member checker---')
user_input = input('Please enter a number: ')
try:
    number = int(user_input)
    print ('you have entered the number', number)
except ValueError:
    print(' Enter only digits!')