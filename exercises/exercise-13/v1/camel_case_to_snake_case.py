import re,sys
from pathlib import Path


src_path = Path("src")

def read_file(filename:str) -> str:
	
	file_path = Path(src_path / filename)
	text = file_path.read_text()
	return text

def camel_to_snake(text:str) -> str: 
	
	camel_vars = set(re.findall(r'[a-z]+[A-Z][a-z]*',text))
	print(f"Found Camel Case Variables: {camel_vars}")

	for camel in camel_vars:
		search = re.search(r'[A-Z]',camel)
		
		if search:
			idx = search.start()
			snake = f"{camel[:idx]}_{camel[idx:]}".lower()
			text = text.replace(camel,snake)
			
	return text
			
def convert_file(filename:str):
	print(f"Processing file: {filename}")
	raw_text = read_file(filename)
	updated_text = camel_to_snake(raw_text)
	Path(src_path / filename).write_text(updated_text)

def convert_all():
	for file in src_path.iterdir():
		convert_file(file.name)
	return
	
def main():

	# If no arg given or arg is not "all" or a filename
	if len(sys.argv) != 2:
		raise ValueError("invalid input - input must be a filename or '-a'")
		
	if sys.argv[1] == "-a":
		convert_all()

	else:
		try:
			convert_file(sys.argv[1])
		except FileNotFoundError:
			print("Error: File does not exist.")
	


if __name__ == "__main__":
	main()