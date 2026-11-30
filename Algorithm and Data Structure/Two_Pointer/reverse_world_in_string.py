#Solution: Reverse Words in a String
# Statement :-
# You are given a string sentence that may contain leading or trailing spaces, as well as multiple spaces between words. 
# Your task is to reverse the order of the words in the sentence without changing the order of characters within each word.
# Return the resulting modified sentence as a single string with words separated by a single space,
# and no leading or trailing spaces.


def reverse_words(sentence):

    result = sentence.split()
    left =0
    right = len(result) -1

    while left <= right:
        result[left] ,result[right] = result[right], result[left]
        left += 1
        right -= 1
    
    return " ".join(result)


print(reverse_words("Hello World"));
print(reverse_words("reverse word"));