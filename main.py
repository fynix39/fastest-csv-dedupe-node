import os

# The judged artifact: a short Node program (main.mjs) that deduplicates CSV
# rows. Kept verbatim here so entry.txt is exactly the program under review.
PROGRAM = r"""import fs from 'node:fs';
// One O(n) pass: header once, then first copy of each whole data row.
// Whole-line Set: no CSV parsing, O(1) per row, one final write.
const ids = process.argv[2]
  ? [process.argv[2].split('/').pop().replace(/\.in$/, '')]
  : fs.readdirSync('/input').filter(f => f.endsWith('.in')).map(f => f.slice(0, -3));
for (const id of ids) {
  const lines = fs.readFileSync(`/input/${id}.in`, 'utf8').split('\n');
  if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line
  const seen = new Set(), out = [];
  for (let i = 0; i < lines.length; i++) {
    const row = lines[i].endsWith('\r') ? lines[i].slice(0, -1) : lines[i]; // CRLF = same row
    if (i === 0) out.push(row); // header once, not deduped against
    else if (!seen.has(row)) { seen.add(row); out.push(row); }
  }
  fs.writeFileSync(`/output/${id}.out`, out.length ? out.join('\n') + '\n' : '');
}
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(PROGRAM)
os.chmod(path, 0o644)
