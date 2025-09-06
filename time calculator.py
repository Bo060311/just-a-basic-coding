try:
    time = int(input("Type seconds: "))
    h = 0
    m = 0
    s = 0
    running = True
    result = []

    while running == True:
        h = time//3600
        m = (time // 60) % 60
        s = time % 60
        running = False
        if h != 0:
            result.append(f"{h} hours")
        if m != 0:
            result.append(f"{m} minutes")
        if s != 0:
            result.append(f"{s} seconds")

    print(",".join(result))
except ValueError:
    print("Error")
