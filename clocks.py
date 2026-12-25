
#Digital clock
# import tkinter as tk     #Creates GUI windows. GUI is a graphical user interface that allows users to interact with electronic devices through graphical icons and visual indicators.
# from time import strftime      #Gets current time

# # Create window
# root = tk.Tk()    # Creates the main window
# root.title("Digital Clock")
# root.geometry("400x200")     #Sets the size of the window to 400 pixels wide and 200 pixels tall
# root.configure(bg="black")

# # Function to update time
# def time():
#     current_time = strftime("%H:%M:%S %p")
#     clock_label.config(text=current_time)     #Updates the text of the clock_label widget to display the current time
#     clock_label.after(1000, time)      #Updates after 1 second

# # Display clock
# clock_label = tk.Label(   #Creates a label widget to display the time
#     root,
#     font=("Arial", 40, "bold"),
#     background="black",
#     foreground="lime"
# )

# clock_label.pack(expand=True)

# time()

# # Run window
# root.mainloop()            #Keeps the window running
#-------------------------------------------------------------------------------------------------

#Analog Clock using Python with moving hour, minute, and second hands.

# import tkinter as tk
# import math
# from time import localtime

# root = tk.Tk()
# root.title("Analog Clock")
# root.geometry("450x450")
# root.configure(bg="black")

# canvas = tk.Canvas(              #Creates the drawing area
#     root, width=400, height=400,
#     bg="black", highlightthickness=0
# )
# canvas.pack(expand=True)

# def draw_clock():
#     canvas.delete("all")

#     cx, cy = 200, 200
#     radius = 160

#     # Clock circle
#     canvas.create_oval(
#         cx-radius, cy-radius,
#         cx+radius, cy+radius,
#         outline="lime", width=4
#     )

#     # Clock numbers
#     for i in range(1, 13):
#         angle = math.radians(i * 30 - 90)
#         x = cx + 135 * math.cos(angle)       #Calculate hand positions
#         y = cy + 135 * math.sin(angle)

#         canvas.create_text(
#             x, y, text=str(i),
#             fill="white", font=("Arial", 16, "bold")
#         )

#     # Get current time
#     t = localtime()
#     hour = t.tm_hour % 12
#     minute = t.tm_min
#     second = t.tm_sec

#     # Calculate hand angles
#     angles = [
#         (hour + minute/60) * 30 - 90,
#         minute * 6 + second * 0.1 - 90,
#         second * 6 - 90
#     ]

#     lengths = [80, 110, 130]
#     colors = ["white", "red", "blue"]
#     widths = [6, 4, 2]

#     # Draw clock hands
#     for angle, length, color, width in zip(
#         angles, lengths, colors, widths
#     ):
#         rad = math.radians(angle)

#         x = cx + length * math.cos(rad)
#         y = cy + length * math.sin(rad)

#         canvas.create_line(
#             cx, cy, x, y,
#             fill=color, width=width
#         )

#     # Center point
#     canvas.create_oval(
#         cx-6, cy-6, cx+6, cy+6,
#         fill="lime", outline="lime"
#     )

#     root.after(1000, draw_clock)    #Updates the clock every second

# draw_clock()
# root.mainloop()
