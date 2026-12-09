\## Topic 21 Text Manipulation


Text Manipulation Languages can be brutish but powerful
- They have the potential to speed up edits/config/whatever you want many times over if used right
- They could also break things if you arent careful

Scripting languages like Python or Ruby are very good at this
- Can do in a few lines what a lower level language might need many times more

The build system for "The Pragmatic Bookshelf" (publishing company) is built in Ruby
- Probably handles things like "compiling" text, images, a cover, etc. and finishing touches like syntax highlighting and code snippets into a finished pdf/ebook ready to publish
- They also have a script that does a partial book build, extracts the table of contents, and uploads the TOC to the books page on the website
- They have a script that extracts samples of a book to upload for free
- Latex Rendering script