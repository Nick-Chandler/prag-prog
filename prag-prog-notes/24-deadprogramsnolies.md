## Topic 24 - Dead Programs Tell No Lies

Other people can often tell when something's wrong with you first
- Same with other people's code catching your mistakes

Every switch statement should have a default case
- Just in case - You never know what could happen

Don't fall into the "this can't happen" trap
- Probably won't and can't are two different things
- If by some chance it does, you want to know about it ASAP
- This is defensive programming
- Wearing your seatbelt is always useless, until it saves your life

Crash Early
- If you crash close to where the mistake occurs, you can find it easier
- Avoids continuing with bad data
	- Writing bad data to DB
	- calling functions with bad data
	- etc

"Supervisors" are software processes that monitor other software processes
- Think of something like Kubernetes
- When their "subordinates" fail, they can restart and clean up resources
	- A useful example would be if a bank transaction fails halfway through, you need to make sure everything is tidied up
- Can have supervisors of supervisors
- Very effective for fault tolerant systems

Dead programs usually do less damage than crippled ones