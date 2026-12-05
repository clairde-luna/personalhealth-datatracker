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

# calculate the average of a specific metric
def calculate_average(data, metric):
  
  # check if the dataset is empty
  if not data:
    raise ValueError("Dataset cannot be empty")

  # check if the metric exists for every single day
  for day in data:
    if metric not in day:
      raise ValueError("Missing health metric: " + metric)

  total = 0
  
  for day in data:
    total += day[metric]
  
  return total / len(data)

def main():
  greet()
  metric = input("Which metric would you like to analyze? ")
  print(calculate_average(health_data, "metric"))
  
if __name__ == "__main__":
  main()
