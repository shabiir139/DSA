def thirdlargest(arr):
    n= len(arr)
    arr.sort()


    for i in range(n-3,-1,-1):
         if arr[i] != arr[n-1]:
             return arr[i]
    return -1

if __name__=="__main__":
    arr=[12,24,4,45]
    print(thirdlargest(arr))
