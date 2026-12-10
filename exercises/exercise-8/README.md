# The Pragmatic Programmer - Exercise 8

## Problem

Implement the time parser using a scripting language and
regular expressions.

## Notes
- v1 was completed under my assumption that the assignment was to parse the times into a standardized format such as 12 hour time (eg. 4:13pm)
- v2 works perfectly fine and it does use regular expressions as required, but I think I did not exactly get the "spirit" of the exercise as a whole. Regular expressions should be the main part of the exercise instead of used for a bit of utility
- The vibe/AI version was generated after v2 was complete and before v3
- To create v3 I "stole" (I would called it learned) the idea of using re.fullmatch() to sort into 12-hour or 24-hour time straight away which made parsing a whole lot easier from there
- I only spend about one minute in total looking at the vibe version before writing v3