import streamlit as st
from PIL import Image, ImageDraw
import math
import random
import time

st.set_page_config(page_title="Parametric Heart Art", page_icon="❤️")

st.title("❤️ Parametric Heart Generator")
st.write("Generates a heart pattern live on the screen.")

# Expanded speed range to allow much slower delays (0.01s to 0.5s per frame)
speed = st.slider(
    "Delay per frame (seconds)", 
    min_value=0.01, 
    max_value=0.50, 
    value=0.10,  # Slowed down default delay (100ms per frame)
    step=0.01
)
start_button = st.button("Re-draw Heart")

# Canvas configuration
width, height = 600, 600
image = Image.new("RGB", (width, height), "black")
draw = ImageDraw.Draw(image)

center_x = width // 2
center_y = height // 2 - 40  # Offset matching your initial (0, 40) shift

colours = [
    "red", "blue", "lime", "yellow", 
    "cyan", "magenta", "orange", "pink"
]

# Create an empty placeholder in Streamlit to update the frame live
placeholder = st.empty()

# Draw line by line to create the animation effect
for i in range(120):
    angle = i * (math.pi * 2) / 120
    
    # Calculate target x, y
    x = 16 * (math.sin(angle) ** 3) * 15
    y = (13 * math.cos(angle) - 5 * math.cos(2 * angle) - 2 * math.cos(3 * angle) - math.cos(4 * angle)) * 15
    
    # Invert Y coordinate for canvas placement
    target_x = center_x + x
    target_y = center_y - y
    
    c = random.choice(colours)
    
    # Draw line from center to destination
    draw.line((center_x, center_y, target_x, target_y), fill=c, width=1)
    
    # Draw tiny starburst at destination point
    for step in range(8):
        star_angle = step * (math.pi / 4)
        end_x = target_x + 6 * math.cos(star_angle)
        end_y = target_y + 6 * math.sin(star_angle)
        draw.line((target_x, target_y, end_x, end_y), fill=c, width=1)
    
    # Update the browser frame with the current state of the image
    placeholder.image(image, caption=f"Drawing frame {i + 1}/120...", use_container_width=True)
    
    # Pause briefly between frames to show drawing progression
    time.sleep(speed)