# The Pragmatic Programmer - Exercise 16

## Problem 

A quick reality check. Which of these “impossible” things can
happen?

- A month with fewer than 28 days
- Error code from a system call: can’t access the current directory
- In C++: a = 2; b = 3; but (a + b) does not equal 5
- A triangle with an interior angle sum ≠ 180°
- A minute that doesn’t have 60 seconds
- (a + 1) <= a


## Answers from book

September, 1752 had only 19 days. This was done to synchronize
calendars as part of the Gregorian Reformation.

The directory could have been removed by another process, you
might not have permission to read it, the drive might not be
mounted, …; you get the picture.

We sneakily didn’t specify the types of a and b. Operator
overloading might have defined +, =, or != to have unexpected
behavior. Also, a and b may be aliases for the same variable, so the
second assignment will overwrite the value stored in the first. Also,
if the program is concurrent and badly written, a might have been
updated by the time the addition takes place.

In non-Euclidean geometry, the sum of the angles of a triangle will
not add up to 180°. Think of a triangle mapped on the surface of a
sphere.

Leap minutes may have 61 or 62 seconds.

Depending on the language, numeric overflow may leave the result
of a+1 negative.
