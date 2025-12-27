#Frenyeli Perdomo
#12/15/25
#CFU#13 I tried :<, happy face using points
import simplegui
message = "Hi bro!"

# Handler to draw on canvas
def draw(canvas):
    canvas.draw_text(message, [20,20], 14, "Red")
    x = 200/2
    y = 200/2
    def right_eye(x,y):
       canvas.draw_polygon([(x-60,y-30),(x-10,y-30)],15,"Pink","Pink")
    def left_eye(x,y):
       canvas.draw_polygon([(x+70,y-30),(x+20,y-30)],15,"Red","Pink") 
    def smile(x,y):
       canvas.draw_polygon([(x-20,y+20),(x,y+40)],14,"White","white") 
       canvas.draw_polygon([(x+20,y+20),(x,y+40)],14,"White","white") 


    right_eye(x,y)
    left_eye(x,y)
    smile(x,y)

# Create a frame and assign callbacks to event handlers
frame = simplegui.create_frame("FP CFU#13 POINTS", 200, 200)
frame.set_draw_handler(draw)

# Start the frame animation
frame.start()
