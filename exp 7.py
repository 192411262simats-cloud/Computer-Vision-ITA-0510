import cv2
from tkinter import Tk, filedialog

Tk().withdraw()

path = filedialog.askopenfilename(
    title="Select Video",
    filetypes=[("Video Files", "*.mp4 *.avi *.mov")]
)

cap = cv2.VideoCapture(path)

if not cap.isOpened():
    print("Cannot open video!")
else:
    fps = cap.get(cv2.CAP_PROP_FPS)

    if fps <= 0:
        fps = 30

    print("Press ESC to stop.")

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        cv2.imshow("Normal Video", frame)
        if cv2.waitKey(max(1, int(1000 / fps))) == 27:
            break

    cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        cv2.imshow("Slow Motion Video", frame)
        if cv2.waitKey(int(2000 / fps)) == 27:
            break

    cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        cv2.imshow("Fast Motion Video", frame)
        if cv2.waitKey(max(1, int(500 / fps))) == 27:
            break

    cap.release()
    cv2.destroyAllWindows()
