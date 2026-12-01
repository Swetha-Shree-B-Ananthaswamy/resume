#Given a string num representing an integer, determine whether it is a strobogrammatic number. 
#Return TRUE if the number is strobogrammatic or FALSE if it is not.

def is_strobogrammatic(num):
    dictionary  ={
        '0':'0',
        '1':'1',
        '8':'8',
        '6':'9',
        '9':'6'
    }
    left = 0
    right = len(num) - 1

    while left <= right :
        if num[left] not in dictionary and dictionary[num[left]] != num[right]:
            return False 
        left +=1
        right -=1
    return True

print(is_strobogrammatic("9886"))
