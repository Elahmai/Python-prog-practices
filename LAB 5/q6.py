def insert_at_position(my_list, position, value):

    n = len(my_list)

    if position < 0 or position > n:
        print("Invalid position")
        return False

    my_list.insert(position, value)

    return True

#test
numbers = [10, 20, 30, 40, 50]

insert_at_position(numbers, 2, 25)

print(numbers)

# invalid position
insert_at_position(numbers, 10, 60)