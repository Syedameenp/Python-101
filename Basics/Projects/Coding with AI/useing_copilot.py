# Calculating area of a rectangle

user_input = input("Enter the length of the rectangle: ")
length = float(user_input)

user_input_ = input("Enter the width of the rectangle: ")
width = float(user_input_)

def calculate_area(length, width):
    return length * width

calculate = calculate_area(length, width)
print(f"The area of the rectangle is: {calculate}")

# function to fetch API data from a URL
import requests

def fetch_api_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        return None