from setuptools import setup, find_packages

setup(
	name	  = "replacer",
	version   = "0.0.1",
	license   = "MIT",

	description      = "Replace text with rules specified in json",
	long_description = open('README.md',encoding="utf-8").read(),

	author	     = "koripera",
	author_email = "guruguruhero@gmail.com",

	packages         = find_packages(where="src"),
	package_dir      = {"": "src"},

	install_requires = [
	],

	entry_points = {
		"console_scripts": ["replacer = replacer.main:main"],
	},
)



