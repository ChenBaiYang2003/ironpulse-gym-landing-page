import sys
from pathlib import Path

# Add the scripts directory to path
scripts_dir = r'C:\Users\Administrator\.gemini\antigravity\skills\ui-ux-pro-max\scripts'
sys.path.append(scripts_dir)

try:
    from search import search
    print("Import success")
    res = search("fitness", "product")
    print(res)
except Exception as e:
    import traceback
    traceback.print_exc()
