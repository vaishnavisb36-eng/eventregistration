
import sys

def calculate_fee(category, participants):

    if category == "student":
        fee = 500

    elif category == "faculty":
        fee = 1000

    elif category == "industry":
        fee = 1500

    else:
        fee = 0

    return fee * participants


if __name__ == "__main__":

    name = sys.argv[1]
    category = sys.argv[2]
    participants = int(sys.argv[3])

    total = calculate_fee(category, participants)

    print("Participant name:", name)
    print("Participant category:", category)
    print("Number of participants:", participants)
    print("Total fee for registration:", total)
