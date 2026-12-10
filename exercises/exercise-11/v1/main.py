import json
import yaml
from pathlib import Path

yaml_dir = Path("yaml")
json_dir = Path("json")

def yaml_to_json(yaml_filename:str) -> None:

	
	with open(f"yaml/{yaml_filename}") as yaml_file:
		yaml_data = yaml.safe_load(yaml_file) # yaml file -> dict

	json_outfile_name = yaml_filename.replace(".yaml",".json")
	
	with open(f"json/{json_outfile_name}","w") as json_file:
		json.dump(yaml_data,json_file,indent=2) # dict -> json file
		

if __name__ == "__main__":
	for f in yaml_dir.iterdir():
		yaml_to_json(f.name)

	