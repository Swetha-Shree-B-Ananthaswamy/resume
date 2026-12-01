#Solution: Valid Palindrome II
#Statement
#Write a function that takes a string as input and checks whether it can be a valid palindrome by removing at most one character from it.




def is_substring_palindrome (string ,left ,right):

    while left < right:
        if string[left] != string[right]:
            return False
        left += 1
        right -= 1
    return True
    

def is_palindrome(string):
    leftIdx =0
    rightIdx = len(string) - 1

    while leftIdx < rightIdx:
        if string[leftIdx] != string[rightIdx]:
            return (is_substring_palindrome(string ,leftIdx +1 , rightIdx) or 
            is_substring_palindrome(string , leftIdx , rightIdx -1))
        leftIdx += 1
        rightIdx -= 1
    
    return True

print(is_palindrome("ABCCBXA"));