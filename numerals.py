
import codecs
from fractions import Fraction
import re
import sys

import ucd

sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())

BASIC_FRACTIONS = {
  "1/2": ['𒈦'],
  "1/3": ['𒑚'],
  "2/3": ['𒑛'],
  "5/6": ['𒑜'],
  # OA 1/4 and 1/6 are just 1/4(disz) and 1/6(disz) in CDLI, so since we use
  # dišless transliterations we make those 1/4 and 1/6.
  "1/4": ['𒑢'],
  "1/6": ['𒑡'],
}

CURVED_BASIC_FRACTIONS = {
  "1/2": ['𒖓'],
  "1/3": ['𒑝', '𒖘'],
  "2/3": ['𒑞', '𒖙'],
}

# For these we provide both the 3-row and the 2-row variants, the first one
# being the 3-row one, described as the normal Babylonian form in Friberg
# (2007), 0.4 f.  See also Friberg p. 50-52.
# Note that this is reversed from
# http://oracc.museum.upenn.edu/doc/help/editinginatf/maths/index.html,
# but same as
# http://oracc.museum.upenn.edu/doc/help/editinginatf/metrology/metrologicaltables/index.html.
DIŠ_NUMERALS = [
  [],
  ['𒁹'],
  ['𒈫'],
  ['𒐈'],
  ['𒐉', '𒐼'],
  ['𒐊'],
  ['𒐋'],
  ['𒐌', '𒑂'],
  ['𒐍', '𒑄'],
  ['𒐎', '𒑆'],
]

CURVED_DIŠ_NUMERALS = [
  [],
  ['𒕙'],
  ['𒕚'],
  ['𒕛'],
  ['𒕜'],
  ['𒕝'],
  ['𒕞'],
  ['𒕟'],
  ['𒕠'],
  ['𒕡'],
]

# Only the first five are used as part of the counting number systems, the rest
# appear as BÙR.  We still put them in this list so that the signs may be
# referred to by name as a ligature of multiple U signs.
# P.-S.: Also, Assyria exists.
U_NUMERALS = [
  [],
  ['𒌋'],
  ['𒎙'],
  ['𒌍'],
  ['𒐏', '𒑩'],
  ['𒐐', '𒑪'],
  ['𒐑', '𒑫'],
  ['𒐒', '𒑬'],
  ['𒐓', '𒑭'],
  ['𒐔', '𒑮'],
]

CURVED_U_NUMERALS = [
  [],
  ['𒕢'],
  ['𒕣'],
  ['𒕤'],
  ['𒕥'],
  ['𒕦'],
  ['𒕧'],
  ['𒕨'],
  ['𒕩'],
  ['𒕪'],
]

GÉŠ_NUMERALS = [
  [],
  ['𒐕'],
  ['𒐖'],
  ['𒐗'],
  ['𒐘'],
  ['𒐙'],
  ['𒐚'],
  ['𒐛'],
  ['𒐜'],
  ['𒐝'],
]

CURVED_GÉŠ_NUMERALS = [
  [],
  ['𒕫'],
  ['𒕬'],
  ['𒕭'],
  ['𒕮'],
  ['𒕯'],
  ['𒕰'],
  ['𒕱'],
  ['𒕲'],
  ['𒕳'],
]

GEŠʾU_NUMERALS = [
  [],
  ['𒐞'],
  ['𒐟'],
  ['𒐠'],
  ['𒐡'],
  ['𒐢'],
]

CURVED_GEŠʾU_NUMERALS = [
  [],
  ['𒕴'],
  ['𒕵'],
  ['𒕶'],
  ['𒕷'],
  ['𒕸'],
]

ŠÁR_NUMERALS = [
  [],
  ['𒊹'],
  ['𒐣'],
  ['𒐤', '𒐥'],
  ['𒐦'],
  ['𒐧'],
  ['𒐨'],
  ['𒐩'],
  ['𒐪'],
  ['𒐫'],
]

CURVED_ŠÁR_NUMERALS = [
  [],
  ['𒕹'],
  ['𒕺'],
  ['𒕻'],
  ['𒕼'],
  ['𒕽'],
  ['𒕾'],
  ['𒕿'],
  ['𒖀'],
  ['𒖁'],
]

ŠARʾU_NUMERALS = [
  [],
  ['𒐬'],
  ['𒐭'],
  ['𒐮', '𒐯'],
  ['𒐰'],
  ['𒐱'],
]

CURVED_ŠARʾU_NUMERALS = [
  [],
  ['𒖂'],
  ['𒖃'],
  ['𒖄'],
  ['𒖅'],
  ['𒖆'],
]

ŠARGAL_NUMERALS = [
  ([sign + '𒃲' for sign in signs] or ['𒃲']) for signs in ŠÁR_NUMERALS
]
ŠARGAL_NUMERALS[1] += '𒐲'
ŠARGAL_NUMERALS[2] += '𒐳'

ŠARʾUGAL_NUMERALS = [
  [sign + '𒃲' for sign in signs] for signs in ŠARʾU_NUMERALS
]

ŠARKID_NUMERALS = [
  [sign + '𒆤' for sign in signs] for signs in ŠÁR_NUMERALS
]

AŠ_NUMERALS = [
  [],
  ['𒀸'],
  ['𒐀'],
  ['𒐁', '𒐻'],
  ['𒐂'],
  ['𒐃'],
  ['𒐄'],
  ['𒐅'],
  ['𒐆'],
  ['𒐇'],
]

CURVED_AŠ_NUMERALS = [
  [],
  ['𒕐'],
  ['𒕑'],
  ['𒕒'],
  ['𒕓'],
  ['𒕔'],
  ['𒕕'],
  ['𒕖'],
  ['𒕗'],
  ['𒕘'],
]

# Measures of area.

IKU_FRACTIONS = {
  "1/2": ['𒀹'],
  "1/4": ['𒑠'],
  "1/8": ['𒑟'],
}

CURVED_IKU_FRACTIONS = {
  "1/2": ['𒕙', '𒖋'],
  "1/4": ['𒖉', '𒖊'],
  "1/8": ['𒖇', '𒖈'],
}

IKU_NUMERALS = AŠ_NUMERALS[:6]

CURVED_IKU_NUMERALS = CURVED_AŠ_NUMERALS[:6]

ÈŠE_NUMERALS = [
  [],
  ['𒑘'],
  ['𒑙'],
]

CURVED_ÈŠE_NUMERALS = [
  [],
  ['𒖌'],
  ['𒖍'],
]

BÙR_NUMERALS = U_NUMERALS

CURVED_BÙR_NUMERALS = CURVED_U_NUMERALS

BURʾU_NUMERALS = [
  [],
  ['𒐴'],
  ['𒐵'],
  ['𒐶', '𒐷'],
  ['𒐸'],
  ['𒐹'],
]

CURVED_BURʾU_NUMERALS = [
  [],
  ['𒖎'],
  ['𒖏'],
  ['𒖐'],
  ['𒖑'],
  ['𒖒'],
]

# Measures of capacity.

BARIG_NUMERALS = [
  [],
  ['𒁹', '𒑣'],
  ['𒑖', '𒑤'],
  ['𒑗', '𒑤𒑣'],
  ['𒐉'],
]

# With the 𒄥𒊕𒅅, the highest we would expect is the 3(barig@c), but
# 4(barig@c) is somewhat common.  There are transliterations with 7(barig@c),
# but those  are the Ebla texts mentioned by Gori where (diš@c) seems like a
# better transliteration.  Nevertheless, we just let barig@c be a synonym of
# diš@c, so users can type what they might want.
CURVED_BARIG_NUMERALS = CURVED_DIŠ_NUMERALS

GUR_FRACTIONS = {
  "1/4": ['𒑣'],
  "1/2": ['𒑤'],
  "3/4": ['𒑤𒑣'],
}

BÁN_NUMERALS = [
  [],
  ['𒑏'],
  ['𒑐'],
  ['𒑑'],
  ['𒑒', '𒑓'],
  ['𒑔', '𒑕'],
]

CURVED_BÁN_NUMERALS = [
  [],
  ['𒖓'],
  ['𒖔'],
  ['𒖕'],
  ['𒖖'],
  ['𒖗'],
]

TENÛ_NUMERALS = [
  [],
  ['𒀹'],
  ['𒑊'],
  ['𒑋'],
  ['𒑌'],
  ['𒑍'],
  ['𒑎'],
  ['𒑽'],
  ['𒑾'],
  ['𒑿'],
]

AŠ_TIMES_DIŠ_TENÛ_NUMERALS = [
  [],
  ['𒑷'],
  ['𒑸'],
  ['𒑹'],
  ['𒑺'],
  ['𒑻'],
  ['𒑼'],
  ['𒑽'],
  ['𒑾'],
  ['𒑿'],
]

def numeric_value(c):
  if len(c) > 1:
    return None
  try:
    return ucd.nv(c)
  except ValueError:
    return None


# Sanity check.
for name, sequence in dict(globals()).items():
  if name.startswith('__'):
    continue
  if isinstance(sequence, list):
    for i in range(len(sequence)):
      for variant in sequence[i]:
        value = numeric_value(variant)
        if name == 'BARIG_NUMERALS' and value is not None and ucd.name(variant).endswith(" GUR"):
          value *= 4  # Fractions of the gur of 4 barig, expressed in barig.
        expected_value = 60 ** 3 * i if name == 'ŠARGAL_NUMERALS' else i
        if value is not None and value != expected_value:
          raise ValueError(
              '%s has numeric value %s but is at position %s in %s' % (
                  variant, value, i, name))
  elif isinstance(sequence, dict):
    for sequence_value, variants in sequence.items():
      for variant in variants:
        value = numeric_value(variant)
        if value is not None and value != Fraction(sequence_value):
          # 1(aš@t) unified with 1/2(iku).
          if variant == "𒀹" and value == 1 and sequence_value == "1/2" and name == "IKU_FRACTIONS":
            continue
          # 1(ban₂@c) unified with 1/2(aš@c).
          if variant == chr(0x12593) and value == 1 and sequence_value == "1/2" and name == "CURVED_BASIC_FRACTIONS":
            continue
          # 1(diš@c) unified with 1/2(iku@c).
          if variant == chr(0x12559) and value == 1 and sequence_value == "1/2" and name == "CURVED_IKU_FRACTIONS":
            continue
          raise ValueError(
              '%s has numeric value %s but is at %s in %s' % (
                  variant, value, sequence_value, name))

compositions = {}

def add_simple_compositions(unit_name, unit_sequence):
  for n, variants in (
      unit_sequence.items() if isinstance(unit_sequence, dict) else
      enumerate(unit_sequence)):
    variant = 0
    for sign in variants:
      composition = str(n) + unit_name
      if variant:
        composition += 'v%s' % variant
      if composition in compositions and compositions[composition] != sign:
        raise ValueError('Inconsistent signs for %s: %s, %s' % (
            composition, sign, compositions[composition]))
      compositions[composition] = sign
      variant += 1

def add_sexagesimal_compositions(unit, units_sequence, tens_sequence):
  for n in range(1, 60):
    tens = n // 10
    units = n % 10
    variant = 0
    for tens_sign in tens_sequence[tens] or ['']:
      for units_sign in units_sequence[units] or ['']:
        if isinstance(unit, str):
          composition = str(n) + unit
        else:
          if not unit in (60 ** n for n in range(4)):
            raise ValueError('Unexpected unit value %r' % unit)
          composition = str(n * unit)
        if variant:
          composition += 'v%s' % variant
        sign = tens_sign + units_sign
        if composition in compositions and compositions[composition] != sign:
          raise ValueError('Inconsistent signs for %s: %s, %s' % (
              composition, sign, compositions[composition]))
        compositions[composition] = sign
        variant += 1

add_simple_compositions('', BASIC_FRACTIONS),
add_simple_compositions('ašš', CURVED_BASIC_FRACTIONS),
add_simple_compositions('dišš', CURVED_BASIC_FRACTIONS),

# These form beginning of the Sumerian counting number system, as well as the
# digits of the sexagesimal positional number system.
add_sexagesimal_compositions(1, DIŠ_NUMERALS, U_NUMERALS),
# Neo-Sumerian / Old Babylonian counting number system.
add_sexagesimal_compositions(60, GÉŠ_NUMERALS, GEŠʾU_NUMERALS)
add_sexagesimal_compositions(60 ** 2, ŠÁR_NUMERALS, ŠARʾU_NUMERALS)
add_sexagesimal_compositions(60 ** 3, ŠARGAL_NUMERALS, ŠARʾU_NUMERALS)

# Neo-Sumerian / Old Babylonian capacity system.
add_simple_compositions('ban2', BÁN_NUMERALS)
add_simple_compositions('barig', BARIG_NUMERALS)
add_simple_compositions('gur', GUR_FRACTIONS)

add_simple_compositions('ban2š', CURVED_BÁN_NUMERALS)
add_simple_compositions('barigš', CURVED_BARIG_NUMERALS)

# Ur III dates, various ED III metrological systems
add_simple_compositions('ašt', TENÛ_NUMERALS)
add_simple_compositions('dišt', TENÛ_NUMERALS)

# Regnal years of rulers of 𒉢𒁓𒆷𒆠 up to and including 𒌷𒅗𒄀𒈾.
add_simple_compositions('ašdišt', AŠ_TIMES_DIŠ_TENÛ_NUMERALS)

# Area system.
add_simple_compositions('iku', IKU_FRACTIONS)
add_simple_compositions('iku', IKU_NUMERALS)
add_simple_compositions('eše3', ÈŠE_NUMERALS)
add_sexagesimal_compositions('bur3', BÙR_NUMERALS, BURʾU_NUMERALS)
add_sexagesimal_compositions('šar2', ŠÁR_NUMERALS, ŠARʾU_NUMERALS)
add_sexagesimal_compositions('šargal', ŠARGAL_NUMERALS, ŠARʾU_NUMERALS)
add_simple_compositions('šarkid', ŠARKID_NUMERALS)

add_simple_compositions('ikuš', CURVED_IKU_FRACTIONS)
add_simple_compositions('ikuš', CURVED_IKU_NUMERALS)
add_simple_compositions('eše3š', CURVED_ÈŠE_NUMERALS)
add_sexagesimal_compositions('bur3š', CURVED_BÙR_NUMERALS, CURVED_BURʾU_NUMERALS)
add_simple_compositions('šar2š', CURVED_ŠÁR_NUMERALS)

# Referring to Neo-Sumerian / Old Babylonian sexagesimal positions by name.
add_sexagesimal_compositions('geš2', GÉŠ_NUMERALS, GEŠʾU_NUMERALS)
add_sexagesimal_compositions('ŋeš2', GÉŠ_NUMERALS, GEŠʾU_NUMERALS)
add_sexagesimal_compositions('šar2', ŠÁR_NUMERALS, ŠARʾU_NUMERALS)
add_sexagesimal_compositions('šargal', ŠARGAL_NUMERALS, ŠARʾU_NUMERALS)

add_sexagesimal_compositions('geš2š', CURVED_GÉŠ_NUMERALS, CURVED_GEŠʾU_NUMERALS)
add_sexagesimal_compositions('ŋeš2š', CURVED_GÉŠ_NUMERALS, CURVED_GEŠʾU_NUMERALS)
add_sexagesimal_compositions('šar2š', CURVED_ŠÁR_NUMERALS, CURVED_ŠARʾU_NUMERALS)


# Referring to signs by by name (except DIŠ since it is our default).
add_simple_compositions('aš', AŠ_NUMERALS)
add_simple_compositions('ašš', CURVED_AŠ_NUMERALS)
add_simple_compositions('u', U_NUMERALS)
add_simple_compositions('uš', CURVED_U_NUMERALS)
add_simple_compositions('burʾu', BURʾU_NUMERALS)
add_simple_compositions('burʾuš', CURVED_BURʾU_NUMERALS)
add_simple_compositions('gešʾu', GEŠʾU_NUMERALS)
add_simple_compositions('gešʾuš', CURVED_GEŠʾU_NUMERALS)
add_simple_compositions('ŋešʾu', GEŠʾU_NUMERALS)
add_simple_compositions('ŋešʾuš', CURVED_GEŠʾU_NUMERALS)
add_simple_compositions('šarʾu', ŠARʾU_NUMERALS)
add_simple_compositions('šarʾuš', CURVED_ŠARʾU_NUMERALS)
add_simple_compositions('šarʾugal', ŠARʾUGAL_NUMERALS)

compositions_by_sign = {}
for composition, sign in compositions.items():
  compositions_by_sign.setdefault(sign, []).append(composition)
