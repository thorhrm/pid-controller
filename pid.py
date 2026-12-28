import numpy as np

def calculate_p(setpoint, angle, kp):
    """Calculates the proportional part of the controller"""
    error = setpoint - angle
    output_p = kp * error

    return output_p

def calculate_d(angular_velocity, kd):
    """Calulates the derivative part of the controller"""
    output_d = -kd * angular_velocity
    
    return output_d

def calculate_i(error, integral, ki, dt, integral_limit):
    """Calculates the integral part of the controller"""
    integral_new = integral + error*dt
    integral_new = np.clip(integral_new, -integral_limit, +integral_limit) 
    output_I = ki * integral_new

    return output_I, integral_new

def calculate_motor_torque(setpoint, angle_rad, kp, ki, kd, dt, integral_limit, angular_velocity, max_motor_torque, integral):
    """Calculates the motor torque and the new integral"""
    error = setpoint - angle_rad
    p_torque = calculate_p(setpoint, angle_rad, kp)
    i_torque, integral = calculate_i(error, integral, ki, dt, integral_limit)
    d_torque = calculate_d(angular_velocity, kd)

    motor_torque = p_torque + i_torque + d_torque
    motor_torque = np.clip(motor_torque, -max_motor_torque, +max_motor_torque)

    return motor_torque, integral