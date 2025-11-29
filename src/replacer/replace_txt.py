import os
import sys
import json
import re

def replace_by_json(txt,*rule):
	for ruletxt in rule:
		try:
			replacements = json.loads(ruletxt)
		except json.decoder.JSONDecodeError:
			print(f"JSONDecodeError",file=sys.stderr)
			continue			

		for after,befores in replacements.items():
			try:
				if isinstance(befores, str):
					txt = txt.replace(befores,after)

				if isinstance(befores, list):					
					b = [re.escape(b) for b in befores if isinstance(b, str)]
					txt = re.sub("|".join(b),after,txt)

			except Exception as e:
				pass
	
	return txt

def replace_by_path(txt,*rule_path):

	for path in rule_path:
		if not os.path.exists(path):
			print(f"Not Found : {path}",file=sys.stderr)
			continue	

		if path.endswith(".json"):
			with open(path, 'r', encoding='utf-8') as f:
				rule = f.read()

			txt = replace_by_json(txt,rule)

	return txt





