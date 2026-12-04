## Drawing App

## demo video
https://youtu.be/ci8HqVTRAbk

## Repository
https://github.com/Hotdiggitydog200/Hinojosa_Edward_FinalProject

## Description
My program is a drawing app which lets you draw in an adjustable window. This drawing app allows you to
change the color, size, spacing, and shape of your brush. There is also the ability to utilize 3 different
drawing layers which can all be individually hidden and cleared. There is also an eraser option.

The code is all in one class, with most of the self variables created in the init function, and the UI created in init as well.
The event loop is in its own events function, which tracks UI interactions. 
The drawing logic is in its own function. 
All of these work together in the final loop function.

The theme.json file is used to create the theme colors for the ui; Used with pygame.gui.
Drawing_App.py is the code for the app.

Future design choices would be adding a way to show what each layer has in it like a mini preview under each button to make the layers more intuitive. 
Also adding a way to change the hardness of the brush.
