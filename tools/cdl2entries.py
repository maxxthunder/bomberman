"""Merge Mesen CDL dumps into <outdir>/entries.txt. Each run of code bytes starts an instruction.
Usage: python tools/cdl2entries.py [--hirom] [--targets] <outdir> cdl.hex [...]   (hex text of the CDL, one byte per ROM byte)
  --hirom    banks C0-FF (default LoROM, banks 80+)
  --targets  also start at jump targets and subroutine entries the log marks"""
import binascii, os, sys

args = sys.argv[1:]
hirom, targets = "--hirom" in args, "--targets" in args
args = [a for a in args if a not in ("--hirom", "--targets")]
OUT = os.path.join(args[0], "entries.txt")
have = {}
if os.path.exists(OUT):
    for line in open(OUT):
        f = line.split("#", 1)[0].split()
        if f:
            have[int(f[0], 16)] = (f[1], f[2])
for path in args[1:]:
    c = binascii.unhexlify(open(path).read().strip())
    for i, b in enumerate(c):
        if b & 1 and ((targets and b & 0x0C) or not (i and c[i - 1] & 1)):
            have.setdefault(0xC00000 + i if hirom else 0x800000 + (i // 0x8000) * 0x10000 + 0x8000 + i % 0x8000,
                            ("1" if b & 0x20 else "0", "1" if b & 0x10 else "0"))
with open(OUT, "w") as f:
    for a in sorted(have):
        f.write(f"{a:06X} {have[a][0]} {have[a][1]}
")
print(len(have), "entries")
