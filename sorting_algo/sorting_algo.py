#bubble sort 

def bubble_sort(my_list):
    n = len (my_list)
    for i in range (n-1):
        for j in  range (n-i-1):
            if my_list[j] > my_list[j+1] :
                my_list[j],my_list[j+1] = my_list[j+1],my_list[j]
               
    print(my_list)

my_list1 = [8,33,8,9,1,5]
bubble_sort(my_list1)
print("======================")

#selection sort 

def selection_sort(my_list):
    n = len (my_list)
    for i in range (n):
       min_index = i 
       for j  in range (i+1,n):
           if my_list[j] < my_list[min_index]:
                min_index = j
       my_list[i], my_list[min_index] = my_list[min_index], my_list[i]
    print(my_list)

my_list2=[7,665,3,22,56,89]
selection_sort(my_list2)
    