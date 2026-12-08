waiting = []


def join(name):
    waiting.append(name)

    print(name, "joined the queue")
def serve():

    if len(waiting) == 0:
        print("No students waiting")
        return None

    return waiting.pop(0)

def display_queue():

    print(",,,,Waiting students:")

    for student in waiting:
        print(student)

# Testing
join("John")
join("Mary")
join("Peter")

display_queue()

print("Serving:", serve())

display_queue()