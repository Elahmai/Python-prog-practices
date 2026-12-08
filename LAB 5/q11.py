class MyList:

    def __init__(self):
        self.capacity = 2
        self.data = [None] * self.capacity
        self.count = 0

    def grow(self):
        self.capacity = self.capacity * 2

        new_data = [None] * self.capacity

        for i in range(self.count):
            new_data[i] = self.data[i]

        self.data = new_data

    def add(self, value):
        if self.count == self.capacity:
            self.grow()

        self.data[self.count] = value
        self.count += 1

    def insert(self, position, value):
        if position < 0 or position > self.count:
            print("Invalid position")
            return

        if self.count == self.capacity:
            self.grow()

        for i in range(self.count, position, -1):
            self.data[i] = self.data[i - 1]

        self.data[position] = value
        self.count += 1

    def delete(self, position):
        if position < 0 or position >= self.count:
            print("Invalid position")
            return None

        removed = self.data[position]

        for i in range(position, self.count - 1):
            self.data[i] = self.data[i + 1]

        self.data[self.count - 1] = None
        self.count -= 1

        return removed

    def search(self, value):
        for i in range(self.count):
            if self.data[i] == value:
                return i

        return -1

    def get(self, position):
        if position < 0 or position >= self.count:
            print("Invalid position")
            return None

        return self.data[position]

    def set(self, position, value):
        if position < 0 or position >= self.count:
            print("Invalid position")
            return

        self.data[position] = value

    def size(self):
        return self.count

    def display(self):
        for i in range(self.count):
            print(self.data[i], end=" ")

        print()

# Testing MyList
mylist = MyList()

mylist.add(10)
mylist.add(20)
mylist.add(30)

mylist.insert(1, 15)

mylist.display()

print("Search:", mylist.search(20))
print("Get:", mylist.get(1))

mylist.set(1, 25)

print("After update:")
mylist.display()

print("Deleted:", mylist.delete(2))

mylist.display()

print("Size:", mylist.size())