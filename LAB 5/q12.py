class DynamicArray:

    def __init__(self):
        self.capacity = 2
        self.array = [None] * self.capacity
        self.size = 0

    def add(self, value):

        if self.size == self.capacity:

            self.capacity = self.capacity * 2

            new_array = [None] * self.capacity

            for i in range(self.size):
                new_array[i] = self.array[i]

            self.array = new_array

            print("Resized to capacity:", self.capacity)

        self.array[self.size] = value
        self.size += 1

    def display(self):

        for i in range(self.size):
            print(self.array[i], end=" ")

        print()
        print("Size =", self.size, "Capacity =", self.capacity)

# Testing
arr = DynamicArray()

arr.add(10)
arr.add(20)
arr.add(30)
arr.add(40)
arr.add(50)

arr.display()