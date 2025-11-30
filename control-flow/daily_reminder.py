task = input("Enter your task ")
priority = input("Enter the task priority (high, medium, low): ")
time_bound = input("Is the task time_bound? (yes or no): ")
match priority:
    case "high":
        reminder = f"your task '{task}' is HIGH priority."
    case "medium":
        reminder = f"your task '{task}' is MEDIUM priority."
    case "low":
        reminder = f"your task '{task}' has LOW priority." 
    case _:
        reminder = f"your task '{task}' has an UNKNOWN priority"
if time_bound == "yes":
    reminder += "this task requires immediate attention today!"
print(reminder)