
def is_pangram(word):
   is_pan=True
   ALPHABETS="abcdefghijklmnopqrstuvwxyz"
   for al in ALPHABETS:
      if al not in word:
         is_pan=False
   return is_pan
print(is_pangram("the qucik brown fox jumps over lazy dog"))






