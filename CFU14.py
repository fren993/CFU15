#Frenyeli Perdomo
#12/15/25
#CFU#14 I tried :<, happy face using points
import simplegui
message = "Hi bro!"

#canvas.draw_line(point1, point2, line_width, line_color)
# Handler to draw on canvas
def draw(canvas):
    canvas.draw_text(message, [20,20], 14, "Red")
    x = 200/2
    y = 200/2
    def right_eye(x,y):
        canvas.draw_line((x-60,y-10), (x-10,y-10), 10, "White")
    def left_eye(x,y):
        canvas.draw_line((x+60,y-10), (x+10,y-10), 10, "White")
    def smile(x,y):
        canvas.draw_line((x-80,y+30), (x-5,y+80), 15, "White")
        canvas.draw_line((x+10,y+80), (x+80,y+30), 15, "White")
        canvas.draw_line((x+16,y+80), (x-10,y+80), 15, "White")
    right_eye(x,y)
    left_eye(x,y)
    smile(x,y)

# Create a frame and assign callbacks to event handlers
frame = simplegui.create_frame("FP CFU#14 LINES", 200, 200)
frame.set_draw_handler(draw)

# Start the frame animation
frame.start()
