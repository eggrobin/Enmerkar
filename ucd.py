from fractions import Fraction

_GC : dict[int, str] = {}
_NAME : dict[int, str] = {}
_NV : dict[int, Fraction] = {}

with open("ucd/extracted/DerivedGeneralCategory.txt") as f:
  for line in f.readlines():
    data = line.split("#", 1)[0].strip()
    if not data:
      continue
    codepoints, gc = (field.strip() for field in data.split(";"))
    if ".." in codepoints:
      first, last = (int(cp, 16) for cp in codepoints.split(".."))
    else:
      first = last = int(codepoints, 16)
    for cp in range(first, last + 1):
      _GC[cp] = gc

with open("ucd/extracted/DerivedName.txt") as f:
  for line in f.readlines():
    data = line.split("#", 1)[0].strip()
    if not data:
      continue
    codepoints, name = (field.strip() for field in data.split(";"))
    if ".." in codepoints:
      first, last = (int(cp, 16) for cp in codepoints.split(".."))
    else:
      first = last = int(codepoints, 16)
    for cp in range(first, last + 1):
      _NAME[cp] = name

with open("ucd/extracted/DerivedNumericValues.txt") as f:
  for line in f.readlines():
    data = line.split("#", 1)[0].strip()
    if not data:
      continue
    codepoints, nvdec, empty, nv = (
      field.strip() for field in data.split(";"))
    if ".." in codepoints:
      first, last = (int(cp, 16) for cp in codepoints.split(".."))
    else:
      first = last = int(codepoints, 16)
    for cp in range(first, last + 1):
      _NV[cp] = Fraction(nv)

def gc(cp: str):
  return _GC[ord(cp)]

def name(s: str):
  cp = ord(s)
  name = _NAME.get(cp)
  if name and "#" in name:
    name = name.replace("#", "%04X" % cp)
  return name

def nv(s: str):
  cp = ord(s)
  return _NV.get(cp)