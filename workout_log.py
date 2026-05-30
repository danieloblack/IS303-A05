"""
Danny Black
IS 303 - A05

Workout Log
This program models a fitness tracker that holds a collection of workouts.
Users can add workouts, see total calories, and view a weekly summary.

Inputs:
- Exercise name, minutes, calories, and day of the week

Processes:
- Workout class: stores exercise, minutes, calories, and day; checks if workout is long; displays info
- FitnessTracker class: stores workouts in a list; adds workouts; calculates total calories; displays all workouts

Outputs:
- Each workout's info, total workouts, total calories, and weekly summary
"""


class Workout:
    def __init__(self, exercise, minutes, calories, day):
        self.exercise = exercise
        self.minutes = minutes
        self.calories = calories
        self.day = day

    def is_long(self):
        return self.minutes >= 45

    def __str__(self):
        if self.is_long():
            length = "long workout"
        else:
            length = "short workout"

        return f"{self.day}: {self.exercise} for {self.minutes} minutes and {self.calories} calories burned ({length})"


class FitnessTracker:
    def __init__(self, name):
        self.name = name
        self.workouts = []

    def add_workout(self, workout):
        self.workouts.append(workout)

    def get_total_calories(self):
        total = 0

        for workout in self.workouts:
            total = total + workout.calories

        return total

    def get_weekly_summary(self):
        summary = ""

        for workout in self.workouts:
            summary = summary + f"\n- {workout}"

        return summary

    def __str__(self):
        return f"{self.name}'s Fitness Tracker has {len(self.workouts)} workouts."


# --- Main Flow ---

tracker = FitnessTracker("Danny")

workout1 = Workout("Bench Press", 45, 250, "Monday")
workout2 = Workout("Running", 30, 300, "Tuesday")
workout3 = Workout("Basketball", 60, 500, "Friday")

tracker.add_workout(workout1)
tracker.add_workout(workout2)
tracker.add_workout(workout3)

print(tracker)

print("\nWorkout Log:")
print(tracker.get_weekly_summary())

print(f"\nTotal calories burned: {tracker.get_total_calories()}")