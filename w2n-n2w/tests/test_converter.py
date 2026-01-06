# src/w2n_n2w/test.py

from w2n_n2w import Convert

# create an instance of Convert
converter = Convert()

# test converting words to number
print(converter.convert("two hundred"))  # should print [200]

# test converting number to words
print(converter.convert(200))            # should print ["two hundred"]

# test multiple inputs at once
print(converter.convert("two hundred", 345))  # should print [200, "three hundred forty five"]


