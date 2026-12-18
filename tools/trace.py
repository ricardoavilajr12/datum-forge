import csv
from pathlib import Path
seen = set()
for file in ('docs/trace.csv', 'docs/security.csv'):
    with open(file) as stream:
        rows = list(csv.DictReader(stream))
    if not rows:
        raise ValueError(file)
    for row in rows:
        key = row['id']
        if not all(row.values()) or key in seen:
            raise ValueError(row)
        seen.add(key)
        for col in ('implementation','evidence'):
            p = Path(row[col])
            if not p.is_file() or not p.resolve().is_relative_to(Path.cwd()):
                raise ValueError((key,p))
print(len(seen), 'trace records resolve')
