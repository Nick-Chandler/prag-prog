\## Topic 20 Debugging

Grace Hopper (the goat) is credited the observing the first computer bug
- A literal moth
- Not sure why I'm writing this down but I found it interesante

It's important to stay rational about debugging
- Stay calm
- Denial and excuses are usually not helpful
- It's a learning experience

Start bug searches by making sure code was build cleanly without warnings
- If the compiler already caught the bug for you that is best case scenario
- Maybe set compiler warning levels as high as possible to catch more potential issues

Get sufficient context on the bug
- Watch the person who reported it, try to reproduce it
- If you cant watch get a description


Test thoroughly and, more importantly, systematically to reproduce (and brutally)
- Think of it like driving a new car off road and through the mud to find issues



Think about making a button that should automatically reproduce the bug

- That way every attempted fix can be tested with a button


If possible get a copy of the input or data that was fed into the program when it crashed
- When you have an input set that causes the error, continuously remove/change potentially error causing values until you find the cause





For long stacktraces just binary search them
- Search the middle element (roughly), if the error hasn't showed yet you know its in the first half



Debuggers generally focus on the program now, loggers help track the program over time
- Log output should be standardized so they can be parsed programmatically

Tracing statements (like "Got here" or "set x to 4") are primative but useful

Rubber Duck debugging is of course great
- The rubber duck could be a person

If something's broken, Assume it's your code
- The mores stable the 3rd party software you are using, the less likely it is to be the culprit
- Interfaces/APIs for interaction with stable software can absolutely change though

Even if something worked before it can break
- Re-prove that it works with the same brutal testing from before
- However newer changes are more likely to be to blame
- If you trusted some software you wrote and it failed, figure out what assumption of yours was wrong

If something broke in production it should have been caught before
- Consider how to adjust your processes so something like this cant happen again
- Think about how pre deployment testing that could have caught this

Crashing early can be a good thing 
- dont want bad data bubbling up (ex. in an ecommerce app
- ex. Ecommerce app - An item is sold out. Its probably better if you cannot even add it to your cart than if you only find out when you try to click "checkout". Or worst case scenario, checkout seems to go through and you don't even check inventory
- ex. Drawing app - Let's say a specific brush has an issue. It's better to catch the issue when you first try to draw than when you try to save your work
- Check function parameters with things like:
	-  type safety, assertions, value validation
