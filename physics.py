"""Simulates the motion of a simplified self-balancing robot."""

import numpy as np
from pid import calculate_motor_torque

def update_motion(total_torque, inertia, angular_velocity, angle_rad, dt):
   """Update angular velocity and angle using the net torque"""
   angular_acceleration = total_torque / inertia
   new_angular_velocity = angular_velocity + angular_acceleration * dt
   new_angle_rad = angle_rad + new_angular_velocity * dt

   return new_angular_velocity, new_angle_rad

def simulation_step(angle_rad, angular_velocity, integral, kp, ki, kd, mass, length, max_motor_torque, dt, setpoint_rad):
    """Calculate the robot's motion for one simulation time step."""
    gravity = 9.81 #m/s2
    integral_limit = 0.2

    motor_torque, integral = calculate_motor_torque(setpoint_rad, angle_rad, kp, ki, kd, dt, integral_limit, angular_velocity, max_motor_torque, integral)

    gravity_torque = mass * gravity * length * np.sin(angle_rad)
    total_torque = gravity_torque + motor_torque
    inertia = mass * length**2
    angular_velocity, angle_rad = update_motion(total_torque, inertia, angular_velocity, angle_rad, dt)

    return angle_rad, angular_velocity, integral