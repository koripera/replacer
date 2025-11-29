# replacer

Replace text with rules specified in JSON

## Installation

```
pip install git+https://github.com/koripera/replacer.git
```

## Usage

```python
from replacer import replace_by_json,replace_by_path

json_path = "replace.json"

json_txt=(
"""
{
"after" : "before",
"xxx"   : ["aaa","bbb","ccc"]
}
"""
)


txt = replace_by_path("before,after,aaa,bbb,ccc",json_path)
txt = replace_by_json("before,after,aaa,bbb,ccc",json_txt)

print(txt) #→ after,after,xxx,xxx,xxx
```

## CLI Usage

After installing, you can run the following commands from your terminal

Equivalent to calling `replace_by_path("before,after,aaa,bbb,ccc", json_path)` in Python

```
echo "before,after,aaa,bbb,ccc" > replacer json_path
echo "before,after,aaa,bbb,ccc" | replacer json_path
```

## Requirements

Pure Python

## License

This project is licensed under the **MIT License**.  
See the `LICENSE` file for details.
