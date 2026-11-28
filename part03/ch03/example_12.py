from langchain_core.load import dumps, loads

# 저장 (JSON)
with open("my_template.json", "w", encoding="utf-8") as f:
    f.write(dumps(template))

# 불러오기
with open("my_template.json", encoding="utf-8") as f:
    loaded_template = loads(f.read(), allowed_objects="core")

print(loaded_template.input_variables)  # ['question', 'role']
