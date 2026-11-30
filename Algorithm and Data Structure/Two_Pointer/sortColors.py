#You are given an array nums of length n, where each element represents an object colored either red, white, or blue. 
#The integers 0, 1, and 2 are used to represent red, white, and blue, respectively.

#Sort the array in place so that all objects of the same color are grouped together, 
#arranged in the order: red (0), white (1), and blue (2).

#You must solve this problem without using any library sort function.

def sortColors(colors):
    left =0;
    mid =0 ;
    right = len(colors)-1;

    while mid <= right:

        if colors[mid] == 0:
            colors[left], colors[mid] = colors[mid],colors[left]
            left +=1;
            mid +=1;
        
        elif colors[mid]==1:
            mid +=1;
        
        else:
            colors[mid],colors[right]= colors[right],colors[mid]
            right -= 1;
    return colors;

print(sortColors([0,1,1,0,2,2,0,0]))
