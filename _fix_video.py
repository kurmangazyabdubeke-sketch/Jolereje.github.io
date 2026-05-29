import os
import re
import sys

# Force UTF-8 output
os.environ['PYTHONIOENCODING'] = 'utf-8'

folder = r'c:\Users\2025\Desktop\JOLEREJE'

# Get exact filename from filesystem
mp4s = [f for f in os.listdir(folder) if f.endswith('.mp4')]
jolda_file = [f for f in mp4s if '\u043e\u043b\u0434\u0430' in f][0]  # contains 'олда'

html_path = os.path.join(folder, 'videos.html')
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Fix the source tag: find the second local-card block (Жолда card)
# and replace whatever is in <source src="..."> with exact filename
pattern = re.compile(
    r'(<!-- \u0416\u043e\u043b\u0434\u0430.*?<source src=")[^"]*(")',
    re.DOTALL
)
new_content = pattern.sub(lambda m: m.group(1) + jolda_file + m.group(2), content)

changed = new_content != content

# Remove leftover data-local-src attributes (JS reads from <source> element)
new_content = re.sub(r'\s*data-local-src="[^"]*"', '', new_content)

# Save
with open(html_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

# Verify
with open(html_path, 'r', encoding='utf-8') as f:
    verify = f.read()

ok = jolda_file in verify
sys.stdout.buffer.write(('OK' if ok else 'FAIL').encode('utf-8') + b'\n')
sys.stdout.buffer.flush()
