# Topic 26 - How to Balance Resources

Lots of resources to manage when programming
- memory
- transactions
- threads
- network connections
- files
- timers

Pattern for management of resources:
- Allocate -> Use -> deallocate

The function or object that allocates a resource should be responsible for deallocating it


The following code is bad
-
- read_customer and write_customer are tightly coupled
- write_customer needs to run for the file to be closed

```
def read_customer
	@customer_file = File.open(@name + ".rec", "r+")
	@balance = BigDecimal(@customer_file.gets)
end

def write_customer
	@customer_file.rewind
	@customer_file.puts @balance.to_s
	@customer_file.close
end

def update_customer(transaction_amount)
	read_customer
	@balance = @balance.add(transaction_amount,2)
	write_customer
end
```
The following code is much better
-
- read_customer and write_customer no longer tightly coutpled
- update_customer handles allocation and deallocation (opening and closing  of files)
- could also use a context manager/resource scoping system (eg. "with" in Python)

```
def read_customer(file)
	@balance=BigDecimal(file.gets)
end

def write_customer(file)
	file.rewind
	file.puts @balance.to_s
end

def update_customer(transaction_amount)
	file=File.open(@name + ".rec", "r+") # >--
	read_customer(file) # |
	@balance = @balance.add(transaction_amount,2) # |
	file.close
end
```

Ephemeral Resources
-
- How are your log files handled
- Is there a system to rotate them?
- Could they be eating up storage space?
- Anything other leftovers from running processes?

Allocation & Deallocation ordering (multiple resources needed at a time)
-
Deallocate reources in opposite order that you allocated (if more than one allocation at a time)

Example of what could go wrong
--
- We allocated file first (by opening) then allocate bufferedWriter
- We deallocated file first then bufferedWriter as well
- When writer.close() is called (deallocation) it attempts to flush its data to the file which was already closed
- Shouldve closed writer first
```
import io

file = open("output.txt", "wb")
writer = io.BufferedWriter(file)

writer.write(b"Hello, world!")

file.close()
writer.close()
```
Correct
-
- writer.close() flushes to file (which is still open at the time)
```
import io

file = open("output.txt", "wb")
writer = io.BufferedWriter(file)

writer.write(b"Hello, world!")

writer.close()
file.close()
```

Always allocate in the same order to prevent deadlocks
-
- Same idea
- Imagine thread/process A aquires a lock on resource 1
- Then thread/process B aquires a lock on resource 2
- Now A needs access to resource 2 before it can give up 1, and B needs access to 1 before it can give up 2
- Deadlock - both waiting on the other

Remember 
-
These allocation tips work well for any resource type
- memory
- transactions
- threads
- network connections
- files
- timers

Can use scoping to help with clean allocation/deallocation
- "with" context manager in python
- "defer" in go
	- defer file.Close()
	- defer wg.Done() - function scoped

Try, Catch, Finally for Allocation/Deallocation
-
- can use finally to clean up resources

- However, this could be a problem

- Resource allocation could fail, then we try to deallocate a resource that was never allocated
- Example below

Bad
-
```
try:
  thing = allocate_resource()
  process(thing)
finally:
  deallocate(thing)
```
Corrected
-
```
thing = allocate_resource()

try:
  process(thing)
finally:
  deallocate(thing)
```

Dynamic Data Structures
-
- Resource allocation on dynamic data structures could be unique
- Probably just have top level structure responsible for recursively deallocating its members (substructures)
	- Example In Go:
	- Multiple goroutines, each responsible for processing its own given directory
	- All goroutines should be responsible for closing each file it opened to process

For a long running service, it might be a good sanity check to track overall resource allocation statistics at the entry point
- Ideas: Open Files, Running Goroutines, and things like that
- Could Log them at given time intervals or on task completion