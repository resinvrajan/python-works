def display_vowel_and_cosonant_count(word):
    vowel_count=0
    cosonat_count=0
    vowel="aeiou"
    for ch in word.casefold():
        if ch in vowel:
            vowel_count+=1
        elif ch.isalpha():
            cosonat_count+=1
    print("vowel count is ",vowel_count," cosonet count is ",cosonat_count)
display_vowel_and_cosonant_count("helooo123")