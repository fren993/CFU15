# Frenyeli Perdomo
#12/15/25
#No way, CFU16 HAI SMILEY FACE WITH CIRCLES

import simplegui

message = "HAI!"

# Handler to draw on canvas
def draw(canvas):
    canvas.draw_text(message, [20,30], 20, "White")
    #canvas.draw_circle(center_point, radius, line_width, line_color)
    canvas.draw_circle((100, 100), 60, 12, 'Pink', "pink")
    canvas.draw_circle((60, 80), 12, 2, 'Black', "Pink")
    canvas.draw_circle((130, 80), 12, 2, 'Black', "Pink")
    canvas.draw_circle((100, 140), 5, 8, 'Black', "Pink")
    canvas.draw_circle((90, 140), 5, 8, 'Black', "Pink")
    canvas.draw_circle((80, 135), 5, 8, 'Black', "Pink")
    canvas.draw_circle((110, 135), 5, 8, 'Black', "Pink")




# Create a frame and assign callbacks to event handlers
frame = simplegui.create_frame("FP, CFU16 Happy circle", 200, 200)
frame.set_draw_handler(draw)

# Start the frame animation
frame.start()
