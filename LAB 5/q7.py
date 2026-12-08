def delete_at_position(lst, position):
    n = len(lst)

    if position < 0 or position >= n:
        print("Invalid position")
        return None

    return lst.pop(position)
#test
numbers = [10, 20, 30, 40, 50]

deleted = delete_at_position(numbers, 2)

print("Deleted:", deleted)
print("Updated list:", numbers)