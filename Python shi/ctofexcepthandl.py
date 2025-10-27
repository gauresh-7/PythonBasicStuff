celcius = float(input("Give me a temperature: "))

try:
    if celcius < -273.15:
        raise ValueError("Temperature below absolute zero!")
    far = (celcius * 9 / 5) + 32
except ValueError as e:
    print("Value error:", e)
    far = None  
finally:
    print("Temperature successfully converted:", far)