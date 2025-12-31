import cv2
from hand_tracker import HandTracker
from canvas import Canvas
from gesture import fingers_up
from ai_features import recognize_text

cap = cv2.VideoCapture(0)
tracker = HandTracker()
canvas = Canvas()

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)
    tracker.find_hands(img)
    lmList = tracker.get_positions(img)

    if lmList:
        fingers = fingers_up(lmList)

        x, y = lmList[8][1], lmList[8][2]

        # ✏️ Draw Mode (Index finger)
        if fingers == [0, 1, 0, 0, 0]:
            canvas.draw(x, y)

        # ✋ Stop drawing
        if fingers == [0, 0, 0, 0, 0]:
            canvas.reset()

        # 🖐 Clear board
        if fingers == [1, 1, 1, 1, 1]:
            canvas.clear()

        # ✌ Change color
        if fingers == [0, 1, 1, 0, 0]:
            canvas.color = (0, 255, 0)

        # 🤏 Eraser
        if fingers == [1, 0, 0, 0, 0]:
            canvas.color = (0, 0, 0)
            canvas.brush = 20
        else:
            canvas.brush = 5

    imgGray = cv2.cvtColor(canvas.canvas, cv2.COLOR_BGR2GRAY)
    _, inv = cv2.threshold(imgGray, 50, 255, cv2.THRESH_BINARY_INV)
    inv = cv2.cvtColor(inv, cv2.COLOR_GRAY2BGR)
    img = cv2.bitwise_and(img, inv)
    img = cv2.bitwise_or(img, canvas.canvas)

    cv2.imshow("AI Smart Whiteboard", img)

    key = cv2.waitKey(1)
    if key == ord('s'):
        cv2.imwrite("drawing.png", canvas.canvas)
        print("Saved drawing")

    if key == ord('t'):
        print("Recognized Text:")
        print(recognize_text(canvas.canvas))

    if key == 27:
        break

cap.release()
cv2.destroyAllWindows()
