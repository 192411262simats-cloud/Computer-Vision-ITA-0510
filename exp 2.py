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
    blurred_image = cv2.GaussianBlur(
        image, (15, 15), 0
    )

    cv2.imshow("Original Image", image)
    cv2.imshow("Gaussian Blurred Image", blurred_image)

    cv2.imwrite("blurred.jpg", blurred_image)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
