import cv2
from tkinter import Tk, filedialog

Tk().withdraw()

path = filedialog.askopenfilename(
    filetypes=[("Image Files", "*.jpg *.png *.jpeg")]
)

image = cv2.imread(path)

if image is None:
    print("Image not found!")
else:
    gray = cv2.cvtColor(
        image, cv2.COLOR_BGR2GRAY
    )

    edges = cv2.Canny(gray, 100, 200)

    cv2.imshow("Original Image", image)
    cv2.imshow("Canny Edge Detection", edges)

    cv2.imwrite("edges.jpg", edges)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
