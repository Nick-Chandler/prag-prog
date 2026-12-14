# The Pragmatic Programmer - Exercise 14

## Problem
Design an interface to a kitchen blender. It will eventually be a
web-based, IoT-enabled blender, but for now we just need the
interface to control it. It has ten speed settings (0 means off).
You can’t operate it empty, and you can change the speed only
one unit at a time (that is, from 0 to 1, and from 1 to 2, not from
0 to 2).
Here are the methods. Add appropriate pre- and postconditions
and an invariant.
```
int getSpeed()
void setSpeed(int x)
boolean isFull()
void fill()
void empty()
```

## Notes
- I've been learning Go so I'm using it for this one
- I listed the preconditions here and implemented them in Go in the code

Preconditions

- setSpeed(): 
	- blender must be full to set speed above 0,
	- given speed must be +-1 from current speed
	- 0 <= given speed <= 9

- empty()
	- current speed == 0

Postconditions
- setSpeed(x int)
	- blender's speed set to x
	
- fill()
	- blender.full is set to true
	
- empty() 
	- blender.full is set to false
	
- isFull()
	- blender.full is returned as true or false
- getSpeed()
	- Blender.speed is reported (0 <= speed <= 9)
	
Invariant
- 0 <= Current speed <= 9 
- Cannot be running while empty
