This is my first attemot at Conway's Game of Life,

alongside the 4 main rules I added a new one that whenever a square has 8 neighbors the square is permanantly disabled because of overuse, you can reset this via the clear button.

I added in 6 Buttons and 1 typing field, 

with the show table button you get a popup table with the values of every square,
with the export button you can exxport the current square values as a csv file,
the start/stop button is a switch to turn on the simulation and then turn back off,
via the randomize button you can get a random amount of squares marked as alive,
by pressing the clear button all squares get reset to 0 (dead state) including overused land (squares with an x),
to change the tick rate of the simulation you can enter the ms amount between each tick into the entry box and then click the set tick rate button.

by default the tick rate is 1000ms and the simulation area is a 20 by 20 square of buttons, 
each button can be press to switch its state, from white to black and the opposite, note that grey square cannot be pressed and cannot be achived by pressing the button.
white = dead
black = alive
grey = overused
