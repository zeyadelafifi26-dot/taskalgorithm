def finishTime(request):
    return request[2]


def validRequests(requests):
    good = []
    bad = []
    for doctor, start, finish in requests:
        if start < finish:
            good.append((doctor, start, finish))
        else:
            bad.append((doctor, start, finish))
    return good, bad

def bookHall(requests):
    ordered = sorted(requests, key=finishTime)      
    booked = []
    rejected = []
    lastFinish = None
    for doctor, start, finish in ordered:
        if lastFinish is None or start >= lastFinish:   
            booked.append((doctor, start, finish))
            lastFinish = finish
        else:
            rejected.append((doctor, start, finish))
    return booked, rejected

def showResult(title, requests):
    print("==", title, "==")
    good, invalid = validRequests(requests)
    booked, rejected = bookHall(good)
    print("Requests:", len(requests))
    print("Booked lectures:", len(booked))
    for doctor, start, finish in booked:
        print("   ", doctor, ":", start, "->", finish)
    print("Rejected (overlap):", len(rejected))
    for doctor, start, finish in rejected:
        print("   ", doctor, ":", start, "->", finish)
    if len(invalid) > 0:
        print("Invalid requests (start >= finish):", invalid)
    print()

requests1 = [("Dr. Ahmed", 9, 11), ("Dr. Sara", 10, 12), ("Dr. Omar", 11, 13),
             ("Dr. Mona", 8, 10), ("Dr. Hany", 12, 14), ("Dr. Laila", 9, 15),
             ("Dr. Khaled", 13, 16), ("Dr. Nour", 15, 17)]
showResult("Example 1", requests1)


requests2 = [("Dr. A", 8, 9), ("Dr. B", 9, 10), ("Dr. C", 10, 12), ("Dr. D", 11, 10), ("Dr. E", 8, 12)]
showResult("Example 2", requests2)

showResult("Example 3 (no requests)", [])