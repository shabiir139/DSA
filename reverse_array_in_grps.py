def revarrgrps(arr,k):
    i=0
    n= len(arr)


    while i<n:
        # this ensures the pointer like to start with bcz this method is in group
        # so we divide the pointer based on it

        left = i

        #to handle the case where
        # k is not a multiple of n

        # this is the roght pointer where this is the end pointer in this situation we have the iternate
        # and count in 3 grps
        right = min(i+k-1,n-1)

        # reverse the sub array [left,right]

        while left < right:
            arr[left],arr[right] = arr[right],arr[left]
            left += 1
            right -= 1


        i += k

if __name__=="__main__":
    arr=[1,2,3,4,5,6,7,8]
    k=3
    revarrgrps(arr,k)
    print(" ".join(map(str,arr)))

