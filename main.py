# DATA

#list; storing multiple pieces of info
health_data = [
  #dictionary; storing information in key-value pairs
    {
        "day": "Monday",
        "steps": 7500,
        "sleep": 7.5,
        "heart_rate": 68,
        "water": 2.0
    },
    {
        "day": "Tuesday",
        "steps": 9200,
        "sleep": 8.0,
        "heart_rate": 65,
        "water": 2.5
    },
    {
        "day": "Wednesday",
        "steps": 6100,
        "sleep": 6.5,
        "heart_rate": 72,
        "water": 1.8
    },
    {
        "day": "Thursday",
        "steps": 10500,
        "sleep": 7.0,
        "heart_rate": 66,
        "water": 2.2
    },
    {
        "day": "Friday",
        "steps": 8300,
        "sleep": 8.5,
        "heart_rate": 64,
        "water": 2.7
    }
]

# MAIN FUNCTIONS

# greets the user
def greet():
  print("Welcome to your Health Tracker!")

# calculates average steps
def calculate_average_steps():
  total_steps = 0

  for day in health_data:
    total_steps += day["steps"]
  # collects step count from days across the week

  average = total_steps / len(health_data)
  # divide the total amount by the number of days (not the indices!)
  
  return average

# calculates the average sleep length DEFAULT
def calculate_average_sleep():
  total_sleep = 0
  
  for day in health_data:
    total_sleep += day["sleep"]

  average = total_sleep / len(health_data)
  return average

# calculates average sleep GIVEN DATA
def calculate_average_sleep(data):  # data = parameter
    total_sleep = 0

    for day in data:
        total_sleep += day["sleep"]

    return total_sleep / len(data)
