# Self-Balancing Robot PID Simulator

**Author:** Thor Härm

## 1. Project Overview

Self-Balancing Robot PID Simulator is an interactive Python application that demonstrates how a PID (Proportional–Integral–Derivative) controller can stabilize a robot represented by a simplified inverted pendulum.

Users can adjust PID gains, physical parameters, and the target tilt angle while the simulation is running, apply disturbances, and observe the robot's motion and tilt angle on a live graph. The project is intended to illustrate PID control and the effects of controller tuning.

## 2. Features

- **Continuous simulation:** The robot's motion is calculated one time step at a time.
- **Real-time PID tuning:** Change Kp, Ki, and Kd without restarting.
- **Adjustable physical parameters:** Change mass, center-of-mass height, and maximum motor torque.
- **Adjustable setpoint:** Change the target tilt angle between −10° and +10° without restarting.
- **Immediate disturbance:** Apply an instantaneous increase in angular velocity.
- **Scrolling graph:** View approximately the last 10 seconds of simulated tilt-angle data. The blue curve shows the actual angle, while the red dashed line shows the target angle.
- **Automatic vertical scaling:** The graph adjusts to show the measured tilt angle and setpoint.
- **Fall detection:** The simulation stops when the magnitude of the tilt angle reaches approximately 90°.
- **Restart and reset:** Restart using the selected settings, or restore the defaults.

## 3. Technologies and Dependencies

The project is written in Python 3.

| Library | Purpose |
|---|---|
| Tkinter | Graphical interface, buttons, sliders, and robot animation |
| NumPy | Numerical and trigonometric calculations |
| Matplotlib | Live tilt-angle graph |
| `math` | Rotating the robot's drawing coordinates |

The external Python packages, **NumPy** and **Matplotlib**, are listed in `requirements.txt`. The `math` module is included in Python's standard library. Tkinter is also normally included, but some Python installations require separate Tk support.

## 4. Installation and Execution

### Requirements

- Python 3 with Tkinter support
- NumPy and Matplotlib

Open a terminal in the `homework` directory containing `main.py` and `requirements.txt`.

### Running without a virtual environment

If package installation is permitted in your Python installation, install dependencies using:

```bash
python3 -m pip install -r requirements.txt
```

Then start the application:

```bash
python3 main.py
```

If NumPy and Matplotlib are already installed for that Python interpreter, the installation command can be skipped.

### Python virtual environment (optional)

A **virtual environment** is an isolated Python environment that keeps a project's installed packages separate from other projects and the system-wide Python installation. It helps avoid version conflicts and makes dependencies easier to manage.

A virtual environment is **not required** for this application, but it can be used if the required packages are not installed or if the Python installation restricts system-wide package installation.

Create a virtual environment in the `homework` directory:

```bash
python3 -m venv .venv
```

Activate it on macOS or Linux:

```bash
source .venv/bin/activate
```

Install the dependencies and run the program:

```bash
python -m pip install -r requirements.txt
python main.py
```

To exit the environment, enter:

```bash
deactivate
```

On Windows, the activation command is typically `.venv\Scripts\activate` in Command Prompt or `.venv\Scripts\Activate.ps1` in PowerShell, and the launcher is usually `python` rather than `python3`.

The application runs locally and does not require an internet connection after installation.

## 5. User Guide

The interface contains a robot animation, a live tilt-angle graph, and a control panel.

### 5.1. Adjustable Parameters

| Parameter | Description | Default |
|---|---|---|
| Kp | Proportional gain | 4.0 |
| Ki | Integral gain | 0.1 |
| Kd | Derivative gain | 0.3 |
| Mass (kg) | Robot mass | 1.5 kg |
| Max motor torque (Nm) | Maximum motor torque | 0.5 Nm |
| Center of mass height (m) | Distance from the rotation axis to the center of mass | 0.15 m |
| Setpoint (°) | Target tilt angle, adjustable from −10° to +10° | 0° |

The simulation reads the sliders at each time step, so changes affect the next calculations without restarting the simulation. The robot starts at a tilt angle of 5°, even when the target angle is 0°.

### 5.2. Control Buttons

- **Restart Simulation:** Restart at an initial tilt angle of 5°, preserving current slider settings.
- **Reset:** Restore the default slider values and restart.
- **Apply disturbance:** Increase the current angular velocity by 1 rad/s without resetting the time or graph.

### 5.3. Live Graph

- **Blue curve:** The robot's actual tilt angle in degrees.
- **Red dashed line:** The target angle selected using the Setpoint slider.
- **Horizontal axis:** Simulation time in seconds; the display scrolls to show roughly the most recent 10 seconds.
- **Vertical axis:** Tilt angle in degrees; its limits adjust automatically.

### 5.4. Status

- **RUNNING:** The simulation is active.
- **FALLEN:** The tilt angle has reached the fall threshold and the simulation has stopped. Use Restart Simulation or Reset to continue.

### 5.5. Suggested Experiments

- Increase **Kp** to observe stronger corrections to tilt-angle error.
- Increase **Kd** to observe additional damping.
- Change **Ki** to investigate the influence of accumulated error.
- Set all PID gains to zero to observe the pendulum falling under gravity.
- Apply a disturbance while the robot is upright and compare its response under different settings.
- Move the **Setpoint** slider from 0° to +5° or −5° and compare the actual angle (blue) with the target (red dashed line).

## 6. Physical Model

The robot is represented by a simplified inverted pendulum rotating about a fixed axis. The model accounts for gravity, applied motor torque, angular acceleration, angular velocity, and tilt angle.

### 6.1. Moment of Inertia

The mass is approximated as a point mass at the center of mass:

$$
I = ml^2
$$

Where `I` is moment of inertia (kg·m²), `m` is mass (kg), and `l` is the distance from the rotation axis to the center of mass (m).

### 6.2. Gravitational Torque

$$
\tau_g = mgl\sin(\theta)
$$

Where `g = 9.81 m/s²` and `θ` is the tilt angle in radians. A positive angle produces a destabilizing torque in the same direction.

### 6.3. Total Torque and Angular Acceleration

$$
\tau_{\text{total}} = \tau_g + \tau_{\text{motor}}
$$

$$
\alpha = \frac{\tau_{\text{total}}}{I}
$$

### 6.4. Numerical Integration

The model uses semi-implicit Euler integration:

$$
\omega_{n+1} = \omega_n + \alpha_n \Delta t
$$

$$
\theta_{n+1} = \theta_n + \omega_{n+1}\Delta t
$$

The fixed time step is `Δt = 0.01 s`.

## 7. PID Controller

The target tilt angle (setpoint) can be changed in real time using the Setpoint slider; its default value is 0° (upright). The error is calculated as:

$$
e(t) = \theta_{\text{setpoint}} - \theta(t)
$$

### 7.1. Proportional Component

$$
P = K_p e
$$

The proportional term responds to the current tilt-angle error.

### 7.2. Integral Component

$$
I_{\text{PID}} = K_i \int e(t)\,dt
$$

The integral term accumulates error over time. In the program, the accumulated integral is clamped to a fixed range to limit windup.

### 7.3. Derivative Component

$$
D = -K_d \omega
$$

The derivative term uses the negative measured angular velocity rather than directly differentiating the setpoint error. It opposes rapid rotation and avoids a sudden derivative spike when the target angle is changed.

### 7.4. Motor Torque

$$
\tau_{\text{PID}} = P + I_{\text{PID}} + D
$$

$$
\tau_{\text{motor}} = \operatorname{clip}\left(\tau_{\text{PID}},-\tau_{\max},\tau_{\max}\right)
$$

The torque limit represents the maximum torque available from the simulated motor.

## 8. Model Limitations

This application is an educational control-system simulation, **not** a complete model of a moving two-wheeled robot.

- The rotation axis is fixed; horizontal wheel movement is not modeled.
- The robot is approximated as a point mass at its center of mass.
- The motor output is treated directly as applied torque.
- Sensor noise, friction, motor delays, and other mechanical losses are omitted.
- Simulation time advances in fixed steps, so it may not exactly match wall-clock time.

These simplifications make the effects of PID parameters easier to study.

## 9. Project Structure

```text
homework/
├── main.py
├── interface.py
├── controls.py
├── physics.py
├── pid.py
├── visualization.py
├── requirements.txt
├── README.md
└── LICENSE
```

- `main.py` – Application entry point.
- `interface.py` – Tkinter application setup, simulation loop, robot animation, graph, and control callbacks.
- `controls.py` – Creates and arranges the sliders and control buttons.
- `physics.py` – Pendulum dynamics and one-step updates.
- `pid.py` – PID components and motor torque calculation.
- `visualization.py` – Rotation of the robot's drawing coordinates and slider style settings.
- `requirements.txt` – External Python packages.
- `README.md` – Project documentation.
- `LICENSE` – Full text of the software license.

## 10. License

This project is licensed under the **GNU General Public License version 3 (GPL-3.0-only)**. See the `LICENSE` file for the complete license text.

### 10.1. What the License Means

GPLv3 permits users to run, study, modify, and redistribute the program, including for commercial purposes. Distribution must comply with the license conditions, which include preserving applicable notices and providing access to corresponding source code when required. Distributed derivative versions must be licensed under GPLv3-compatible terms as required by the license.

### 10.2. Reason for Choosing GPLv3

I chose GPLv3 because this project was developed for educational purposes and I want others to be able to study, use, and improve the source code. Its copyleft provisions also help keep distributed improvements accessible to future developers. This supports open learning and collaboration.

## 11. Possible Future Improvements

- Simulate wheel movement and more realistic robot dynamics.
- Add sensor noise and measurement inaccuracies.
- Model motor deadband, friction, and response delays.
- Compare multiple PID parameter sets automatically.
- Record and export simulation data.
- Show quantitative indicators such as settling time and overshoot.
