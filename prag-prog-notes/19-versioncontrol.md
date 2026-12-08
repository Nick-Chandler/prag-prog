\## Topic 19 - Version Control

Version control is one big "undo" button for a project

It also allows for collaboration, deployment pipelines, issue tracking and general team integration

VCS systems also let you tract changes such as who changed what, how many lines of code were changed in x period or release, which files get changed most often
- Great for audiing and performance

VCS lets you identify releases
- eg. if V2.6 is the live version you could still run V1.5

Should put everything in a VCS system
- Even non code stuff like phone numbers
- Process instructions
- Docs
- Even computer setup preferences
- and much more

VCS systems let you isolate developement into branches
- Can merge in main/master later
- Multiple devs can work on their own branches
- Almost like little clone projects

Everyone has their own opinions about Version control
- especially how to work with branches
- Need to iterate and find what works for you 

Many teams have VCS setup so that pushing to a certain branch does the following:
- Builds the system
- runs tests
- if both suceed, deploy new code to production

Think about rollbacks
- You know its possible in theory, but learn how to actually do it
