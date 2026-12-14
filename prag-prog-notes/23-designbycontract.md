## Topic 23 - Design by Contract

Humans have had longer to come up with strategies for dealing with people than computer systems

Some strategies can be applied to both

The Contract 
- Ensures "plain dealing" or straightforwardness
- Defines rights and responsibilites for all parties and repercussions

Bertrand Meyer developed the concept of Design by Contract (DBC) for the Eiffel language

DBC
- A simple but powerful technique
- Documenting and agreeing to the rights and responsibilities of software modules to ensure correctness
- Routines should do no more and no less than they claim to


A routine may have preconditions or postconditions

Preconditions
- What must be true in order for this routine to be called
- Caller's responsibility
- Caller must call the routine in the right circumstances and in the right way
- Domain in math terms


Postconditions
- What the routine is guaranteed to do
- The state of the world when it is complete
- Method's responsibility
- If the caller calls it correctly, the routine must produce the expected outcome or output
- Range in math terms

Class Invariant
- A class ensures this condition is always true from the perspective of a caller
- During a routine, it may temporarily not hold, but by the time the routine exits, it MUST
- Do not give outsiders unrestricted write access to anything that could mess up the invariant
- Class Invariants are really about STATE more so than classes per se

If either side fails to execute their side, there will be consequences
- Exception
- Program termination
- etc.

Notes to self
- It is ok to trust that the caller will call it correctly
- You don't need to pre-clean up their mess when they use your code wrong

Lazy code is good here
- be strict about what you will accept as input
- promise as little as possible in return

DBC & Testing
- Do we need DBC in a world of unit tests, TDD, defesnsive programming, and more: Yes
- DBC doesnt require boilerplate setup
- DBC defines parameters for sucess or failure in ALL cases, tests probably will not
- TDD is pre-deployment only, DBC keeps working after deployment

In a language with native DBC the language itself is responsible for checking the precondition

Crashing early
- Crashing immediately when something goes wrong is better than having issues compound
- If the issue is caught early:
	- 1. You know exactly where and why it failed
	- 2. A bigger issue doesn't occur later (imagine a banking system that doesn't catch insufficient balance and you let someone withdrawal money they don't have)

Semantic Invariants
- A sort of philosphical contract
- Example: a debit card processor should NEVER double-charge even in failure
- Another example: Steve Jobs Ipod - must hold 1000 songs, must be able to find a song in 4 seconds
- These are things that will always be true not just policies that could be adjusted later - guiding design principals
- Never forget these. Write it/them out clearly and concisely in a central location
- 