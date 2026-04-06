import zipfile
import os

zip_path = "data/poem_texts_resiliparse.zip"
output_path = "data/corpus.txt"

def decode_bytes(data):
    encodings = ['utf-8', 'cp1252', 'latin-1']
    for enc in encodings:
        try:
            return data.decode(enc)
        except UnicodeDecodeError:
            continue

    return data.decode('utf-8', errors='ignore')

os.makedirs(os.path.dirname(output_path), exist_ok=True)

with zipfile.ZipFile(zip_path, 'r') as z:
    with open(output_path, 'w', encoding='utf-8') as f:
        for file_name in z.namelist():
            base_name = os.path.basename(file_name)
            if file_name.endswith('.txt') and not base_name.startswith('._'):
                raw_data = z.read(file_name)
                content = decode_bytes(raw_data).strip()
                if content:
                    f.write(content + "\n\n\n")

import re
with open(output_path, 'r', encoding='utf-8') as f:
    full_text = f.read()

full_text = full_text.replace('\u2028', '\n').replace('\u2029', '\n')
full_text = re.sub(r'(?m)^\s*\d+\s*\n?', '', full_text)
lines = full_text.splitlines(keepends=True)
full_text = re.sub(r'(?m)^\s*[IVXLCDM]+\.?\s*$', '', full_text)
final_text = re.sub(r'\n{4,}', '\n\n\n', full_text)

with open(output_path, 'w', encoding='utf-8') as f:
    f.write(final_text)