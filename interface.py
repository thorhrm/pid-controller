"""Create and manage the robot simulatior's graphical interface"""

import tkinter as tk
import numpy as np
from visualization import rotate_point, slider_style
from physics import simulation_step
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from controls import create_sliders, create_buttons, get_slider_values

# Create the program window and frames for buttons and sliders
root = tk.Tk()
root.title("Self-Balancing Robot PID simulator")
root.geometry("1200x850")
root.minsize(1000, 750)

controls_frame = tk.Frame(root)
controls_frame.pack(side=tk.BOTTOM, fill=tk.X)
slider_frame = tk.Frame(controls_frame)
slider_frame.pack(side=tk.TOP)
button_frame = tk.Frame(controls_frame)
button_frame.pack(side=tk.TOP, pady=12)

canvas = tk.Canvas(root, width=500, height=500, bg="white")
canvas.create_line(50, 420, 450, 420, fill="black", width=3)

status_text = canvas.create_text(
    250,50,
    text="RUNNING",
    fill="orange",
    font=("Arial", 16, "bold")
)

animation_job = None
step_count = 0

points = [
    (220, 210),
    (280,210),
    (280,360),
    (220,360)
]

def update_robot(angle_deg):
    """Update the robots rotational position"""
    angle_rad = np.deg2rad(angle_deg)
    rotated_points = []
    for x, y in points:
        new_x, new_y = rotate_point(x, y, 250, 390, angle_rad)
        rotated_points.append((new_x, new_y))
    canvas.coords(robot_body, *rotated_points)

def update_graph():
    """Updates the graph, increases x and y axis if number exceed limits"""
    setpoint_deg = setpoint_slider.get()
    angle_line.set_data(time_values[-1000:], angle_values[-1000:])
    setpoint_line.set_ydata([setpoint_deg, setpoint_deg])

    ax.set_xlim(max(0, simulation_time - 10), max(10, simulation_time))
    max_angle = max(max(np.abs(angle_values[-1000:])), abs(setpoint_deg))
    y_limit = max(10, max_angle + 5)
    ax.set_ylim(-y_limit, y_limit)

    graph_canvas.draw_idle()

def animate_step():
    """Advance the simulation and update the robot's state and display"""
    global animation_job, simulation_time, step_count
    global angle_rad, angular_velocity, integral

    kp, ki, kd, mass, max_torque, length, setpoint_deg = get_slider_values(kp_slider, ki_slider, kd_slider, mass_slider, max_torque_slider, length_slider, setpoint_slider)
    setpoint_rad = np.deg2rad(setpoint_deg)

    angle_rad, angular_velocity, integral = simulation_step(angle_rad, angular_velocity, integral, kp, ki, kd, mass, length, max_torque, dt, setpoint_rad)
    step_count += 1
    simulation_time += dt

    time_values.append(simulation_time)
    angle_values.append(np.rad2deg(angle_rad))

    if len(time_values) > 1000:
        time_values.pop(0)
        angle_values.pop(0)

    update_robot(np.rad2deg(angle_rad))
    if step_count % 5 == 0:
        update_graph()

    if abs(angle_rad) >= np.pi / 2:
        canvas.itemconfig(status_text, text="FALLEN", fill="red")
        animation_job = None
        update_graph()
        return

    animation_job = root.after(10, animate_step)

def apply_pid():
    """Restart the simulation using the current slider settings."""
    global animation_job, simulation_time, step_count
    global angle_rad, angular_velocity, integral
    step_count = 0

    canvas.itemconfig(status_text, text="RUNNING", fill="orange")

    if animation_job is not None:
        root.after_cancel(animation_job)
        animation_job = None

    angle_rad = np.deg2rad(5)
    angular_velocity = 0.0
    integral = 0.0
    simulation_time = 0.0
    time_values.clear()
    angle_values.clear()
    angle_line.set_data([], [])

    ax.set_xlim(0, 10)
    ax.set_ylim(-10,10)

    graph_canvas.draw_idle()
    update_robot(5)

    animation_job = root.after(10, animate_step)

def reset_simulation():
    """Resets the simulation"""
    kp_slider.set(4.0)
    ki_slider.set(0.1)
    kd_slider.set(0.3)
    mass_slider.set(1.5)
    max_torque_slider.set(0.5)
    length_slider.set(0.15)
    setpoint_slider.set(0)
    apply_pid()

def apply_disturbance():
    """Apply sudden angular velocity disturbance to the robot"""
    global angular_velocity
    angular_velocity += 1.0


#graph
figure = Figure(figsize=(4.5,4), dpi = 100)
ax = figure.add_subplot()
ax.set_xlabel("Aeg (s)")
ax.set_ylabel("Kaldenurk (°)")
ax.set_xlim(0, 10)
ax.set_ylim(-10, 10)
setpoint_line = ax.axhline(y=0, color="red", linestyle="--")

angle_line, = ax.plot([],[], color="blue")
graph_canvas = FigureCanvasTkAgg(figure, master=root)
graph_canvas.draw()
graph_canvas.get_tk_widget().pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

# Create sliders and buttons
slider_style = slider_style()
kp_slider, ki_slider, kd_slider, mass_slider, max_torque_slider, length_slider, setpoint_slider = create_sliders(slider_frame, slider_style)

apply_button, reset_button, disturbance_button = create_buttons(button_frame, apply_pid, reset_simulation, apply_disturbance)

# robot's body
canvas.create_oval(220, 360, 280, 420, fill="black")
robot_body = canvas.create_polygon(*points, fill="blue")
update_robot(5)

# Default values
angle_rad = np.deg2rad(5)
angular_velocity = 0.0
integral = 0.0
dt = 0.01
simulation_time = 0.0

time_values = []
angle_values = []
apply_pid()
canvas.pack(side=tk.LEFT)

def start_app():
    root.mainloop()

if __name__ == "__main__":
    start_app()