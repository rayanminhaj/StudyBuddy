'''
FINAL PROJECT: StudyBuddy
Author(s): Sherry Zheng, Ilene Pham, Salah Chlaida, Rayan Minhaj

Description:-
This project builds an interactive Study Planner that helps students organize and schedule
their tasks based on deadlines and personal availabilities.The program collects tasks,
estimates required time, gathers the user's availability hours, and matches the two to create
a personalized study plan. It outputs the final schedule both in a readable format and
visualizes it as a bar chart to help manage their workload effectively.
'''

'''
1. FINAL PROJECT: Task Class
Author: Sherry Zheng

Description: This class will store the name, deadline, and duration of the tasks the
             user inputs and will also calculate the urgency of the task based on
             the deadline/due date.
'''

# Initializes each list
task_list = []
due_list = []
months = []
days = []
time_list = []

class Task:
    '''
    Description: This method initializes objects for the class, but pass is used because
    all of the lists are initialized outside of the class. Since nothing is initialized,
    'pass' is used to prevent an error. w3schools was referenced for this.

    Link: https://www.w3schools.com/python/ref_keyword_pass.asp#:~:text=Python%20pass%20Statement&text=The%20pass%20statement%20is%20used,empty%20code%20is%20not%20allowed.
    '''
    def __init__(self):
        pass

    '''
    Description: This method asks the user to input their task(s), the due date(s), and
    the estimated time the task(s) will take to complete and stores each variable in
    their designated list.
    '''

    def addTask():
        print('Note: If multiple tasks are due in the same month, enter from earliest due date to latest.')
        print()

        # Asks the user for the name of the task and appends it to task_list
        taskName = input('What task do you need to perform? ')
        task_list.append(taskName)

        # Asks the user for the due date of the task and appends it to due_list
        # Loops through until user input is valid
        while True:
            try:
                taskDeadline = input('When is this task due (MM/DD)? ')
                month = int(taskDeadline.split('/')[0])
                day = int(taskDeadline.split('/')[1])

                # Adds the due date to the months, days, and due_list lists if
                # it's valid
                if month in range(1, 13) and day in range(1, 32):
                    months.append(month)
                    days.append(day)
                    due_list.append(taskDeadline)
                    # Exits the loop if the input is valid
                    break
                # Will tell the user to enter a valid date if an invalid one is entered
                else:
                    print('Please enter a valid date.')
            # Invalid dates will not display an error. Instead, the user is prompted to
            # re-enter a valid date.
            except:
                print('Please enter a valid date.')

        # Appends the task duration to the time list
        # Loops through until user input is valid
        while True:
            try:
                taskDuration = int(input('How long will this task take (hours)? '))
                if type(taskDuration) == int:
                    time_list.append(taskDuration)
                    # Exits the loop if the input is valid
                    break

                # Will tell the user to enter a valid number if an invalid one is entered
                else:
                    print('Please enter a valid number.')

            # Invalid numbers will not display an error. Instead, the user is prompted to
            # re-enter a valid number.
            except:
                print('Please enter a valid number.')
        # Gets rid of 'None' being printed
        return ''

    '''
        Description: This method compares months and days for each task entered and prioritizes
        the task that is due earliest and will take longer to complete (if any tasks are due
        on the same day).

        For this method, I referenced some code from geeksforgeeks and the min, max, and index
        explanations from w3schools to figure out the most time-consuming task if all tasks
        entered were due on the same month and day. 

        Links to websites referenced:
        https://www.geeksforgeeks.org/python-check-if-all-elements-in-a-list-are-identical/
        https://www.w3schools.com/python/ref_func_min.asp
        https://www.w3schools.com/python/ref_func_max.asp
        https://www.w3schools.com/python/ref_list_index.asp
        '''

    def urgency():
            # Initializes priority variable
            priority = 0

            # Loops through each element in the months list
            for i in months:

                # If all months are the same, moves on to checking the days
                if i == months[0]:

                    # Loops through each element in the days list
                    for d in days:

                        # If all days are the same, moves on to checking the estimated time
                        # to complete the task
                        if d == days[0]:

                            # Loops through each element in the time_list list
                            for t in time_list:

                                # If any duration is greater than the first one entered,
                                # the max duration is found from the second input onwards
                                # and the index of that max is also found. The index will
                                # then be set as the priority so that if any tasks occur
                                # on the same month and day, the longest duration will
                                # be prioritized.
                                if t > time_list[0]:
                                    max_time = max(time_list[1:])
                                    index_time = time_list.index(max_time)
                                    priority = index_time

                        # Otherwise, the smallest day in the list is found alongside
                        # the index of where it is in the list and that index is then
                        # prioritized
                        else:
                            min_day = min(days)
                            index_day = days.index(min_day)
                            priority = index_day

                # Otherwise, the smallest month in the list is found alongside the index
                # of where it is in the list and that index is then prioritized
                else:
                    min_month = min(months)
                    index_month = months.index(min_month)
                    priority = index_month

            return task_list[priority], due_list[priority]


'''
2. FINAL PROJECT: TimeSlot
Author: Ilene Pham

Description: A class that gives the available times a task can be scheduled.
'''

# Input is task object(s)
class TimeSlot:
    def __init__(self):
        self.tasks = task_list[:]

    def availability(self):
        # Intialize schedule to add time slots to later
        schedule = {}
        # Time is dictionary of days in each month and hours in each day
        time = {}
        # Dictionary only has 31 days
        D = {}
        # Dictionary only has 30 days
        D2 = {}
        # List of month dates that only have 30 days
        less = [4,6,9,11]
        #
        hours = [str(x*100) for x in range(10,18)]  # 10AM to 5PM

        # Add days and their hours to dictionary
        for d in range(1,32):
            D[d] = hours.copy()
            D2[d] = hours.copy()

        # Adds the day dictionaries to month
        for m in range(1,13):
            if m in less:
                time[m] = D2.copy()
            else:
                time[m] = D.copy()

        # Iterates over each task
        for i in range(len(self.tasks)):
            # Due month
            m = months[i]
            # Due day
            d = days[i]

            # How many hours needed
            task_name = self.tasks[i]
            duration = time_list[i]

            assigned = 0
            assigned_slots = []

            # Try to assign the required number of hours
            while assigned < duration:
                try:
                    available_hours = time[m][d]
                except KeyError:
                    # Invalid month or day - break
                    break

                if not available_hours:
                    # No hours left, move to next day
                    d += 1
                    if (m in less and d > 30) or (m not in less and d > 31):
                        # No more days in month
                        break
                    continue

                # Assign the first available hour
                slot = available_hours.pop(0)
                assigned_slots.append(slot)
                assigned += 1

            # Save the assigned slots
            schedule[task_name] = [f"{m:02d}/{d:02d}"] + assigned_slots

        return schedule

'''
3. FINAL PROJECT: UserProfile
Author: Salah Chlaida

Description: 
A class that stores the user's personal information and their available times 
for studying each day. It manages and retrieves the user's weekly availability.
'''

class UserProfile:
    def __init__(self, username, email):
        """
        Initialize the user profile with a username, email,
        and an empty dictionary to store availability.
        """
        self.username = username
        self.email = email
        self.availability = {}  # {date_string: [hours]}

    def add_availability(self, date, hours):
        """
        Add available study hours for a specific date.

        Parameters:
        - date (str): Date in 'MM/DD' format (e.g., '04/25')
        - hours (list): List of available hours in 24-hour format (e.g., [10, 11, 12])
        """
        if date not in self.availability:
            self.availability[date] = []
        self.availability[date].extend(hours)

    def get_availability(self):
        """
        Retrieve the user's full availability schedule.

        Returns:
        - Dictionary where key = date (str), value = list of available hours
        """
        return self.availability

'''
4. FINAL PROJECT: Scheduler
Author: Rayan Minhaj

Description:
A class that matches the user's availability with the system's available time slots,
and assigns tasks dynamically based on deadlines and available time.
'''

class Scheduler:
    def __init__(self, system_schedule, user_availability):
        """
                Initialize the scheduler with system-wide available slots
                and the user's own available timings.

                Parameters:
                - system_schedule (dict): System's auto-generated available hours
                - user_availability (dict): User-input available hours
        """
        self.system_schedule = system_schedule
        self.user_availability = user_availability
        self.final_schedule = {}

    def assign_tasks(self):
        """
                Assigns tasks by matching the user's available time slots
                with the system's available hours, ensuring tasks are completed
                before or on their respective deadlines.
        """
        for i in range(len(task_list)):
            task = task_list[i]
            duration = time_list[i] # How many hours are needed
            month = int(due_list[i].split('/')[0])
            day = int(due_list[i].split('/')[1])
            deadline = f"{month:02d}/{day:02d}"

            assigned_hours = 0 # Counter to track how many hours assigned

            # Go through the dates chronologically
            for date in sorted(self.user_availability.keys()):
                month_now = int(date.split('/')[0])
                day_now = int(date.split('/')[1])

                # Skip dates after the task's deadline
                if (month_now > month) or (month_now == month and day_now > day):
                    continue

                # Get available slots
                system_slots = self.system_schedule.get(task, [])[1:]  # ignore the first date entry
                user_slots = self.user_availability.get(date, [])

                # Tries matching system and user slots
                for hour in user_slots:
                    hour_str = str(hour * 100) # Convert hour to '1000', '1100', etc.

                    if hour_str in system_slots:
                        if date not in self.final_schedule:
                            self.final_schedule[date] = {}
                        if hour not in self.final_schedule[date]:
                            self.final_schedule[date][hour] = task
                            assigned_hours += 1

                    if assigned_hours >= duration:
                        break # Task fully scheduled
                if assigned_hours >= duration:
                    break

            # Warning if task could not be fully scheduled
            if assigned_hours < duration:
                print(f"⚠️ Could not fully schedule '{task}' (assigned {assigned_hours}/{duration} hours).")

        return self.final_schedule

'''
5. FINAL PROJECT: Main Function
Author(s): Rayan Minhaj and Salah Chlaida

Description:
This program collects user tasks, matches them with available study times, 
and generates a study schedule. It also visualizes the schedule using a horizontal bar graph.
'''

import matplotlib.pyplot as plt
import datetime

# --- 1. Welcome Section ---
print("Welcome to Study Buddy Scheduler!\n")

# Collect user's name and email for profile
name=input("Please enter your name:")
email=input("Please enter your email address:")

# Inform the user and start task input
print("Please input 3 tasks:")

# --- 2. Collecting the tasks (Task Class) ---
for _ in range(3):
    Task.addTask()

print("\nTasks collected successfully!")

print(task_list, due_list, months, days, time_list)
print()
print('Most urgent task is:', Task.urgency())

# --- 3. System Availability (TimeSlot Class) ---
# Generate default system availability (10 AM to 5 PM slots)
time_slot_obj = TimeSlot()
system_schedule = time_slot_obj.availability()

# Display generated system's availability
print("\nNote: Hours are shown in 24hr format (e.g., 1300 for 1PM).")
print("Current system availability (default slots):")
print(system_schedule)

# --- 4. User Availability (UserProfile Class) ---
# Create a user profile and collect their available hours
user = UserProfile(name, email)
print("\nPlease input your available timings:")
print("(Format: MM/DD and space-separated hours in 24-hr format, like 10 11 12 for 10AM-12PM)")

for _ in range(5):
    date = input("Enter date (MM/DD): ")
    hours = list(map(int, input(f"Enter available hours for {date}: ").split()))
    print("Note: Enter the time from 10-17 only (i.e. 10 AM-5 PM)")
    # Filter: Only between 10AM to 5PM
    hours = [h for h in hours if 10 <= h <= 17]
    user.add_availability(date, hours)

# Retrieve user's availability
user_availability = user.get_availability()

# --- 5. Scheduling the Tasks (Scheduler Class) ---
scheduler_obj = Scheduler(system_schedule, user_availability)
final_schedule = scheduler_obj.assign_tasks()

# --- 6. Display Final Schedule ---
print("\n✅ Final Schedule Generated:\n")
print(f"User Profile: {user.username} ({user.email})")
print()

# Print all tasks and their assigned times
for date, tasks in final_schedule.items():
    print(f"{date}:")
    for hour, task in tasks.items():
        print(f"  {hour}:00 → {task}")
print("\n")

# --- 7. Visualization ---

# Plotting the planner
y_labels = []     # Task Names
x_starts = []     # Start times (datetime format)
x_durations = []  # Duration (always 1 hour blocks)
colors = []       # Bar colors

# Setup color mapping per task
color_map = {}
next_color = 0
color_list = ['blue', 'green', 'red', 'purple', 'orange', 'cyan']

# Populate plotting data
for date, tasks in final_schedule.items():
    for hour, task in tasks.items():
        y_labels.append(task)
        start_time = datetime.datetime.strptime(f"2025/{date} {hour}:00", "%Y/%m/%d %H:%M")
        x_starts.append(start_time)
        x_durations.append(1) # 1-hour for each task block
        if task not in color_map:
            color_map[task] = color_list[next_color % len(color_list)]
            next_color += 1
        colors.append(color_map[task])

# Sorts the tasks chronologically
sorted_indices = sorted(range(len(x_starts)), key=lambda i: x_starts[i])
y_labels = [y_labels[i] for i in sorted_indices]
x_starts = [x_starts[i] for i in sorted_indices]
x_durations = [x_durations[i] for i in sorted_indices]
colors = [colors[i] for i in sorted_indices]

# --- 8. Generate the Matplotlib Graph ---
fig, ax = plt.subplots(figsize=(10, 5))

# Draw each task as a horizontal bar
for i in range(len(y_labels)):
    ax.barh(y_labels[i], x_durations[i], left=x_starts[i], color=colors[i])

ax.set_xlabel('Time')
ax.set_ylabel('Tasks')
ax.set_title('Study Schedule Overview')
plt.tight_layout() # Adjust layout to fit everything nicely
plt.show() # Displays the plot

# --- 9. Final Message ---
print("Here's your study plan! Let's get to study now.")