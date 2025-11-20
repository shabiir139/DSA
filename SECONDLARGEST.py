# to find the second largest array

def secondlargest(arr):
    n= len(arr)
    # this sorts the array in non decending order
    arr.sort()

    
    for i in range(n-2,-1,-1):
        if arr[i] != arr[n-1]:
            return arr[i]
    return -1

if __name__=="__main__":
    arr=[12,35,15]
    print(secondlargest(arr))