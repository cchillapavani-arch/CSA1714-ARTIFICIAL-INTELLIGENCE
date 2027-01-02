
# Simple Reflex Agent for Vacuum World

def vacuum_agent(location, status):

    print("\nCurrent Location:", location)
    print("Room Status:", status)

    if status[location] == 'Dirty':

        print("Action: SUCK")
        status[location] = 'Clean'

    elif location == 'A':

        print("Action: MOVE RIGHT")
        location = 'B'

    else:

        print("Action: MOVE LEFT")
        location = 'A'

    return location, status


# Initial environment
location = 'A'

status = {
    'A': 'Dirty',
    'B': 'Dirty'
}

print("Initial Environment:", status)

# Run the agent
for i in range(5):

    location, status = vacuum_agent(location, status)

    if status['A'] == 'Clean' and status['B'] == 'Clean':
        print("\nBoth squares are clean!")
        break

print("\nFinal Environment:", status)
