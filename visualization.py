import math
import tkinter as tk

def rotate_point(x, y, cx, cy, angle_rad):
    dx = x - cx
    dy = y - cy

    new_x = cx + (dx)*math.cos(angle_rad) - (dy)*math.sin(angle_rad)
    new_y = cy + (dx)*math.sin(angle_rad) + (dy)*math.cos(angle_rad)

    return new_x, new_y

def slider_style():
    """Style for the sliders"""

    slider_style = dict(orient=tk.HORIZONTAL, 
                        length=200, 
                        width=15,
                        sliderlength=22, 
                        bg="#EEF2F7", 
                        fg="#1F2937", 
                        troughcolor="#CBD5E1", 
                        font=("Helvetica", 11, "bold"), 
                        highlightthickness=0, 
                        bd=0)
    
    return slider_style