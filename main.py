import os
"""Write the transport review to the configured output directory."""

TEXT = "Local transport consists of metal boxes that crawl in formation, emitting fumes and honking; the lane markings are decorative and the parking ritual requires a geometry degree. One star for the commute, zero for the logic."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "entry.txt")

with open(output_path, "w", encoding="utf-8") as f:
    f.write(TEXT)
