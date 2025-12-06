number = [3,43,22,9,77,35]

def third_number(nums):
    biggest = 0
    second = 0
    third = 0

    for n in nums :
        if n > biggest:
            third = second
            second = biggest
            biggest = n
        elif n > second and n != biggest:
            third = second
            second=n
        elif n > third and n!= biggest and n != second:
            third = n   
    return  third ,second,biggest


print(third_number(number))   
    
