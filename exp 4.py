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

    equalized = cv2.equalizeHist(gray)

    cv2.imshow("Original Grayscale Image", gray)
    cv2.imshow("Equalized Image", equalized)

    cv2.imwrite("equalized.jpg", equalized)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
