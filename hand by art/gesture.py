def fingers_up(lmList):
    tips = [4, 8, 12, 16, 20]
    fingers = []

    if lmList[tips[0]][1] > lmList[tips[0] - 1][1]:
        fingers.append(1)
    else:
        fingers.append(0)

    for i in range(1, 5):
        if lmList[tips[i]][2] < lmList[tips[i] - 2][2]:
            fingers.append(1)
        else:
            fingers.append(0)

    return fingers
