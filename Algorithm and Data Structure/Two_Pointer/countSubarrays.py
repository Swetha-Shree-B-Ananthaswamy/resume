#Statement
#Given an integer array, nums, and two integers minK and maxK, return the number of fixed-bound subarrays.

#A subarray in nums is called a fixed-bound subarray if it satisfies the following conditions:

#The smallest value in the subarray equals minK.

#The largest value in the subarray equals maxK.

#Note: A subarray is a contiguous sequence of elements within an array.


def countSubarrays(nums ,mink ,maxk):

    invalidIdx = -1
    minkIdx = -1
    maxkIdx = -1
    validSubarray =0

    for i in range(len(nums)):
        if nums[i] < mink or nums[i] >maxk:
            invalidIdx = i
        
        if nums[i] == mink:
            minkIdx = i

        if nums[i] == maxk:
            maxkIdx = i
          
        count = max(min(minkIdx ,maxkIdx)-invalidIdx , 0)
        validSubarray +=count

    return validSubarray


print(countSubarrays([5,2,6,4,2,3,5,2,3] , 2, 5))
