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

If you aren't going to handle an exception, then often there is no point catching it yourself
- Often you can let it propogate up, then handle it there
- If no one can handle it, maybe it should crash the program (see "Crash Early")

```
def add_score_to_board(score):
  if score < 0:
    raise InvalidScore("Score cannot be negative")

  board.append(score)


def submit_score(score):
  add_score_to_board(score)
  save_board()


def handle_user_input():
  while True:
    score = int(input("Enter score: "))

    try:
      submit_score(score)
      break
    except InvalidScore as e:
      print(e)
```

Look at the code above:
- Invalid score is not handled in add_score_to_board() because it wouldn't really have a good way to do so
- Is it going to guess what score to add? Of course not! Is it just going to print out the exception? What good would that do?
- Letting it propogate back up to handle_user_input() let's a more qualified function handle it fully (by adding retry logic in this case)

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