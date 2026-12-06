"""Level 3 idea: same libraries everywhere.

Writes requirements.txt with the exact versions on YOUR laptop, so the
cloud installs the same ones your model was trained with.

Run:  python make_requirements.py
"""
from importlib.metadata import version

# The libraries the app and the tests need
packages = ["streamlit", "scikit-learn", "pandas", "numpy", "scipy", "joblib"]

# Build one line per library, e.g. "pandas==2.3.3"
lines = []
for name in packages:
    line = name + "==" + version(name)
    lines.append(line)
    print(line)

# Write the file
with open("requirements.txt", "w") as file:
    file.write("\n".join(lines) + "\n")
print("Saved requirements.txt")
