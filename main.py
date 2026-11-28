import math
import numpy as np
import matplotlib.pyplot as plt

def get_valid_float(prompt, error_msg, min_val=None, max_val=None,
                    exclude_min=False, exclude_max=False):
    while True:
        try:
            value = float(input(prompt))
            if min_val is not None:
                if exclude_min and value <= min_val:
                    print(error_msg)
                    continue
                elif value < min_val:
                    print(error_msg)
                    continue
            if max_val is not None:
                if exclude_max and value >= max_val:
                    print(error_msg)
                    continue
                elif value > max_val:
                    print(error_msg)
                    continue
            return value
        except ValueError:
            print("Invalid input. Please enter a valid value.")

initial_velocity = get_valid_float(
    "Enter initial velocity (m/s): ",
    "Invalid input. Initial velocity cannot be negative.",
    min_val=0,
)

launch_angle = get_valid_float(
    "Enter launch angle (degrees): ",
    "Invalid input. Launch angle must be between 0 and 90.",
    min_val=0,
    max_val=90
)

gravitational_acceleration = get_valid_float(
    "Enter gravitational acceleration (m/s^2): ",
    "Invalid input. Gravitational acceleration must be greater than zero.",
    min_val=0,
    exclude_min=True
)

initial_height = get_valid_float(
    "Enter initial launch height (m): ",
    "Invalid input. Height cannot be negative.",
    min_val=0
)

initial_vertical_velocity = initial_velocity * math.sin(math.radians(launch_angle))
initial_horizontal_velocity = initial_velocity * math.cos(math.radians(launch_angle))

print(initial_vertical_velocity)
print(initial_horizontal_velocity)

flight_time = (initial_vertical_velocity + math.sqrt(initial_vertical_velocity**2 + 2 *gravitational_acceleration*initial_height)) / gravitational_acceleration
max_height = initial_height + (initial_vertical_velocity**2 / (2*gravitational_acceleration))
horizontal_range = initial_horizontal_velocity * flight_time

print(flight_time)
print(max_height)
print(horizontal_range)

time_values = np.linspace(0, flight_time, 500)
x_positions = initial_horizontal_velocity * time_values
y_positions = initial_height + initial_vertical_velocity*time_values - (gravitational_acceleration*(time_values**2))/2