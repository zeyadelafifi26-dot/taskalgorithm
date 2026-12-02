def marksPerHour(topic):
    return topic[2] / topic[1]

def makePlan(topics, totalHours):
    ordered = sorted(topics, key=marksPerHour, reverse=True)   
    plan = []
    remaining = totalHours
    totalMarks = 0
    for name, hours, marks in ordered:
        if remaining >= hours:
            study = hours                       
        else:
            study = remaining                   
        gained = marks * study / hours
        plan.append((name, marks / hours, study))
        remaining = remaining - study
        totalMarks = totalMarks + gained
    return plan, totalMarks

def showPlan(title, topics, totalHours):
    print("==", title, "==")
    good = []
    for name, hours, marks in topics:
        if hours > 0:                           
            good.append((name, hours, marks))
    plan, totalMarks = makePlan(good, totalHours)
    print("Total hours:", totalHours)
    print("Topic | marks/hour | hours to study")
    for name, rate, study in plan:
        print(name, "|", round(rate, 2), "|", round(study, 2))
    print("Expected marks:", round(totalMarks, 2))
    print()

topics1 = [("Math", 10, 50), ("Physics", 6, 40), ("Chemistry", 8, 24), ("English", 4, 10), ("Biology", 5, 35)]
showPlan("Example 1: 20 hours", topics1, 20)
showPlan("Example 2: 100 hours (enough for everything)", topics1, 100)
showPlan("Example 3: 3 hours", topics1, 3)