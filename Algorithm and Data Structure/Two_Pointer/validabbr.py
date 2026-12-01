#Solution: Valid Word Abbreviation
#Statement
#A string can be abbreviated by replacing any number of non-adjacent, non-empty substrings with their respective lengths. 
#The numeric replacements must not contain leading zeros.

#Given a string word and an abbreviation abbr, determine whether abbr is a valid abbreviation of word.

def valid_word_abbreviation(word, abbr):

    i = 0
    j = 0

    while i < len(word) and j <len(abbr):

        if abbr[j].isdigit():
            if abbr[j] == '0':
                return False
            
            num =0
            while j <len(abbr) and abbr[j].isdigit():
                num = num * 10 + int(abbr[j])
                j += 1
            i += num 
        else:
            if abbr[j] != word[i]:
                return False
            i += 1
            j  += 1

    return i == len(word) and  j == len(abbr)


print(valid_word_abbreviation("kubernetes", "k8s"))
print(valid_word_abbreviation("substitution", "s10n"))
print(valid_word_abbreviation("word", "4"))