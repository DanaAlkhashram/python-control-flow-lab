# ---------------------------------
# Exercise 0: Example
#
# Requirements:
# - The function is named `print_greeting`.
# - Inside the function, declare a variable `python_is_fun` and set it to `True`.
# - Use a conditional statement to check if `python_is_fun` is `True`.
# - If `python_is_fun` is `True`, print the message "Python is fun!"
# ---------------------------------
def print_greeting():
    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")

print_greeting()


# ---------------------------------
# Exercise 1: Vowel or Consonant
# ---------------------------------
def check_letter():
    letter = 'B'  
    if not letter.isalpha() or len(letter) != 1:
        print("Invalid input: please enter a letter.")
    else:
        lower = letter.lower()
        if lower in 'aeiou':
            print(f"The letter {letter} is a vowel.")
        else:
            print(f"The letter {letter} is a consonant.")

check_letter()


# ---------------------------------
# Exercise 2: Even or Odd
# ---------------------------------
def check_even_or_odd():
    num = 11 
    if num % 2 == 0:
        print(f"{num} is even.")
    else:
        print(f"{num} is odd.")

check_even_or_odd()


# ---------------------------------
# Exercise 3: Temperature Check (°C)
# ---------------------------------
def check_temperature():
    temp_c = 32  
    if temp_c < 15:
        print("Cold")
    elif temp_c < 30 or temp_c >= 15 :
        print("Warm")
    else:
        print("Hot")

check_temperature()


# ---------------------------------
# Exercise 4: Shopping Discount
# ---------------------------------
def apply_discount():
    amount = 72.500 
    discount_rate = 0.10
    if amount >= 50:
        final_price = amount * (1 - discount_rate)
    else:
        final_price = amount
    print(f"Final price: ${final_price:.2f}")

apply_discount()


# ---------------------------------
# Exercise 5: Time of Day (24h)
# ---------------------------------
def determine_time_of_day():
    hour = 11 
    if hour < 0 or hour > 23:
        print("Invalid hour: use 0–23.")
    elif hour >= 5 or hour <= 11 :
        print("Morning")
    elif hour <= 12 or hour <= 16 :
        print("Afternoon")
    elif hour <= 17 or hour <= 20:
        print("Evening")
    else: 
        print("Night")

determine_time_of_day()


# ---------------------------------
# Exercise 6: Exam Grade (0–100)
# ---------------------------------
def check_grade():
    score = 90
    if score < 0 or score > 100:
        print("Invalid score: use 0–100.")
    elif score >= 90:
        print("A")
    elif score >= 80:
        print("B")
    elif score >= 70:
        print("C")
    elif score >= 60:
        print("D")
    else:
        print("F")

check_grade()
