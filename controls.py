import tkinter as tk

def create_sliders(slider_frame, slider_style):
    """Creates slides to control the values of the parameters"""

    kp_slider = tk.Scale(slider_frame, from_=0, to=10, resolution=0.1, label="Kp", **slider_style)
    kp_slider.set(4.0)

    ki_slider = tk.Scale(slider_frame, from_=0, to=1, resolution=0.01, label="Ki", **slider_style)
    ki_slider.set(0.1)

    kd_slider = tk.Scale(slider_frame, from_=0, to=1, resolution=0.01, label="Kd", **slider_style)
    kd_slider.set(0.3)

    mass_slider = tk.Scale(slider_frame, from_=0.5, to=3.0, resolution=0.1, label="Mass (kg)", **slider_style)
    mass_slider.set(1.5)

    max_torque_slider = tk.Scale(slider_frame, from_=0.1, to=2.0, resolution=0.1, label="Max torque (Nm)", **slider_style)
    max_torque_slider.set(0.5)

    length_slider = tk.Scale(slider_frame, from_=0.10, to=0.3, resolution=0.01, label="COM height (m)", **slider_style)
    length_slider.set(0.15)

    setpoint_slider = tk.Scale(slider_frame, from_=-10, to=10, resolution=0.5, label="Setpoint (°)", **slider_style)
    setpoint_slider.set(0)

    # put sliders on window
    kp_slider.grid(row=0, column=0, padx=20, pady=8)
    ki_slider.grid(row=0, column=1, padx=20, pady=8)
    kd_slider.grid(row=0, column=2, padx=20, pady=8)

    mass_slider.grid(row=1, column=0, padx=20, pady=8)
    max_torque_slider.grid(row=1, column=1, padx=20, pady=8)
    length_slider.grid(row=1, column=2, padx=20, pady=8)
    setpoint_slider.grid(row=2, column=1, padx=20, pady=8)

    return kp_slider, ki_slider, kd_slider, mass_slider, max_torque_slider, length_slider, setpoint_slider

def create_buttons(button_frame, apply_pid, reset_simulation, apply_disturbance):
    """Creates buttons to control the simulation"""
    apply_button = tk.Label(button_frame, text="⟳ Restart Simulation", bg="#2563EB", fg="white", font=("Helvetica", 11, "bold"), padx=18, pady=10, cursor="hand2")
    apply_button.pack(side=tk.LEFT, padx=8)
    apply_button.bind("<Button-1>", lambda event: apply_pid())

    reset_button = tk.Label(button_frame, text="↺ Reset", bg="#E5E7EB", fg="#1F2937", font=("Helvetica", 11, "bold"), padx=18, pady=10, cursor="hand2")
    reset_button.pack(side=tk.LEFT, padx=8)
    reset_button.bind("<Button-1>", lambda event: reset_simulation())

    disturbance_button = tk.Label(button_frame, text="⚡ Apply Disturbance", bg="#DC6B25", fg="white", font=("Helvetica", 11, "bold"), padx=18, pady=10, cursor="hand2")
    disturbance_button.pack(side=tk.LEFT, padx=8)
    disturbance_button.bind("<Button-1>", lambda event: apply_disturbance())

    return apply_button, reset_button, disturbance_button

def get_slider_values(kp_slider, ki_slider, kd_slider, mass_slider, max_torque_slider, length_slider, setpoint_slider):
    """Gets values of each slider"""
    kp = kp_slider.get()
    ki = ki_slider.get()
    kd = kd_slider.get()
    mass = mass_slider.get()
    max_torque = max_torque_slider.get()
    length = length_slider.get()
    setpoint_deg = setpoint_slider.get()

    return kp, ki, kd, mass, max_torque, length, setpoint_deg
