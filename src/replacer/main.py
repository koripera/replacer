"""
CLIを経由して文字列の置き換えを行う
置き換えのルールは引数にjsonのpathを与えて指定する
"""

import sys

from .replace_txt import replace_by_path

def main():
	#リダイレクト,パイプで標準入力を受け取る 
	if not sys.stdin.isatty():

		if len(sys.argv) == 1:
			#変換ルールを指定していないならそのまま返す
			print(sys.stdin.read(),end="")
			return 

		input_text = sys.stdin.read()
		output = replace_by_path(input_text,*sys.argv[1:])
		print(output, end="")
		return

	# 入力なしの場合
	print("No input", file=sys.stderr)

if __name__ == "__main__":
	main()

