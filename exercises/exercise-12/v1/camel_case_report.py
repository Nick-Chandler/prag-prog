from pathlib import Path
from pprint import pprint

src_path = Path("src")

def readlines(filename:str) -> list:
	with open(f"src/{filename}", "r") as f:
		return f.readlines()

def get_variables(lines:list) -> set:
	variables = set()
	for line in lines:
		if "=" in line and line[line.index("=") - 1] not in ("+-/*%"):
			variables.add(line.split("=")[0].strip())
	return variables

def count_camel_case(filename:str):
	# read in text
	lines = readlines(filename)
	# strip out variables
	variables = get_variables(lines)
	# count camelCase variables
	camel_count = 0
	non_camel_count = 0
	for var in variables:
		if "_" not in var and var[0].islower() and not var[1:].islower():
			camel_count += 1
		else:
			non_camel_count += 1

	return (camel_count, non_camel_count,variables)

def print_camel_case_report(camel_count:int,non_camel_count:int,variables:set) -> None:
	print(f"Variables: {variables}")
	print(f"Total Camel Case Variables: {camel_count}")
	print(f"Total Non Camel Case Variables: {non_camel_count}")
	print(f"Total Variables: {len(variables)}\n")
	
if __name__ == "__main__":

	for f in src_path.iterdir():
		print(f"Filename: {f.name}")
		camel_count, non_camel_count, variables = count_camel_case(f.name)
		print_camel_case_report(camel_count, non_camel_count, variables)
		
