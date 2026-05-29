import os
import sys
sys.stdout = open(sys.stdout.fileno(), mode='w', encoding='utf-8', buffering=1)

files = os.listdir(r'c:\Users\2025\Desktop\JOLEREJE')
mp4s = [f for f in files if f.endswith('.mp4')]
for f in mp4s:
    print(repr(f))
    print(f)
