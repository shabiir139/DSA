def rotate(arr,d):
    n= len(arr)
    # for cases <n
    d %= n
    temp= [0]* n
    # copy n-d to the front of the row
    for i in range(n-d):
        temp[i]= arr[d+i]

    for i in range(d):
        temp[n-d+i]= arr[i]


