def is_palindrome(word):
    word=word.casefold()
    reverse_word=word[::-1]
    print("palindrome"if word==reverse_word else "not palindrome") 
is_palindrome("madam")
is_palindrome("ada")
is_palindrome("hello")