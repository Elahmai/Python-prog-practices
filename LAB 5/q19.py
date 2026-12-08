actions = []

def type_text(char):

    actions.append(char)

    print("Typed:", char,"-",actions)


def undo():

    if len(actions) == 0:
        print("Nothing to undo")
        return

    removed = actions.pop()

    print("Undid:", removed,"-",actions)
#test
type_text("H")
type_text("E")
type_text("L")
type_text("L")
type_text("O")

undo()
undo()