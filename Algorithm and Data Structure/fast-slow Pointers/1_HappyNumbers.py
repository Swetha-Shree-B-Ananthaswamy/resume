def is_happy_number(n):

    def get_sum_of_squared_digits(number):
        total_sum = 0
        while number >0:
            number ,digit = divmod(number , 10);
            total_sum += digit ** 2;
        return total_sum;

    slow_pointer =n ;
    fast_pointer = get_sum_of_squared_digits(n);
    while fast_pointer !=1 and slow_pointer !=fast_pointer:

        slow_pointer = get_sum_of_squared_digits(slow_pointer);

        fast_pointer = get_sum_of_squared_digits(get_sum_of_squared_digits(fast_pointer));

    if fast_pointer == 1:
        return True;
    return False;

print(is_happy_number(19));