import os

sentence = "Keep every change reversible: if you cannot say how to undo it in one command, do not make it yet."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

with open(os.path.join(output_dir, "entry.txt"), "w") as f:
    f.write(sentence)
