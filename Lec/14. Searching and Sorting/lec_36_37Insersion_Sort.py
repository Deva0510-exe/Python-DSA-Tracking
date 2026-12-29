def insersion_sort(arr):
    n=len(arr)

    for current in range(1,n):
        current_card=arr[current]
        correctposition=current-1

        while correctposition>=0:
            if (arr[correctposition] < current_card):
                break
            else:
                arr[correctposition+1]=arr[correctposition]
                correctposition-=1

            arr[correctposition +1]=current_card

    return arr

unsorted_list=[12,25,11,34,90,22]
sorted_list=insersion_sort(unsorted_list)
print(sorted_list)