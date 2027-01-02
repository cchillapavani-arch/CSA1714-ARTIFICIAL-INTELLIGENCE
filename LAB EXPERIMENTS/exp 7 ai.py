
def vacuum_cleaner(position, rooms):

    print("\nInitial Position:", position)
    print("Initial Rooms:", rooms)

    while 'Dirty' in rooms.values():

        if rooms[position] == 'Dirty':
            print("Cleaning", position, "Room")
            rooms[position] = 'Clean'

        if position == 'Left':
            position = 'Right'
            print("Moving to Right Room")

        else:
            position = 'Left'
            print("Moving to Left Room")

    print("Final Rooms:", rooms)
    print("Both Rooms are Clean!")


# Test Case 1: Start from Left
print("TEST CASE 1")

rooms1 = {
    'Left': 'Dirty',
    'Right': 'Dirty'
}

vacuum_cleaner('Left', rooms1)


# Test Case 2: Start from Right
print("\nTEST CASE 2")

rooms2 = {
    'Left': 'Dirty',
    'Right': 'Dirty'
}

vacuum_cleaner('Right', rooms2)
