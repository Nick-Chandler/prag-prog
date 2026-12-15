## Topic 25 - Assertive Programming

"This can't happen" can be a dangerous thought to have

Use assertions to prevent the impossible
- As in assert the obvious
- "Of course characterCount is an int" well then assert it. It won't break the code if you do so then, right?

Assertions are good for checking an algorithm's operation

Don't use assertions in place of real error handling
- Assertions are for things that should have never happened in the first place
- Be careful of assertions causing side effects
	- For example using Python's next() in an assert could 

Assertions are not just for pre-deployment
- They are important safeguards during production
- Weird things will most likely go wrong during production
- Assertions are sanity checks, they make sure that up stays up and down stays down

First line of defense is error checking/handling
Second is assertions for those you missed

Assertions could potentially hit performance
- For example, checking if an array is sorted could have an impact (its O(n) )
- If you have to disable assertions, disable as few as possible
- Maybe see if you can check the same conditions in a cheaper way