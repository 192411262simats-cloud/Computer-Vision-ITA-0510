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
    bigger = cv2.resize(
        image, None,
        fx=2, fy=2,
        interpolation=cv2.INTER_LINEAR
    )

    smaller = cv2.resize(
        image, None,
        fx=0.5, fy=0.5,
        interpolation=cv2.INTER_AREA
    )

    cv2.imshow("Original Image", image)
    cv2.imshow("Bigger Image", bigger)
    cv2.imshow("Smaller Image", smaller)

    cv2.imwrite("bigger.jpg", bigger)
    cv2.imwrite("smaller.jpg", smaller)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
