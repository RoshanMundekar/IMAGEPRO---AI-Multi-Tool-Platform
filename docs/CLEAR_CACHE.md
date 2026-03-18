# Clear Python Cache and Restart

## The Issue
Python is caching the old code with utf8mb4 references even though we've removed them.

## Solution

**Step 1: Delete Python cache**
```bash
# In your ai-tools directory, run:
rd /s /q dbconfig1\__pycache__
```

**Step 2: Restart the app**
```bash
python app.py
```

## Alternative: Full Cache Clear
If the above doesn't work:
```bash
# Delete all __pycache__ folders
rd /s /q __pycache__
rd /s /q dbconfig1\__pycache__

# Then restart
python app.py
```

## Why This Happens
Python compiles `.py` files to `.pyc` bytecode files and stores them in `__pycache__` folders. When you edit the source code, sometimes the old bytecode is still used until you clear the cache.

After clearing the cache and restarting, the database initialization should work! ✅
