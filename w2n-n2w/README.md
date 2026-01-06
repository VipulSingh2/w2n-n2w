# n2w-w2n

A lightweight Python package for converting **numbers to words** and **words to numbers**, with support for large numeric scales and extensible utilities.

---

## ✨ Features

- 🔁 **Bidirectional conversion**
  - Number → Words (`123 → "one hundred twenty three"`)
  - Words → Number (`"four hundred fifty six" → 456`)
- 📈 Supports large numbers (thousands, millions, billions, etc.)
- 🧩 Modular design (`units`, `decorators`, `main`)
- 🐍 Clean, Pythonic API
- 📦 Fully package-ready and PyPI compliant

---

## 📦 Installation

Install from PyPI:

```bash
pip install n2w-w2n


from n2w_w2n import Convert

c = Convert()

print(c.convert("two hundred"))
# 200

print(c.convert("twenty two", "three hundred"))
# [22, 300]

print(c.convert(222))
# two hundred twenty two

print(c.convert(22, 3, 356))
# ['twenty two', 'three', 'three hundred fifty six']

print(c.convert("two hundred", 45, "ninety"))
# [200, 'forty five', 90]