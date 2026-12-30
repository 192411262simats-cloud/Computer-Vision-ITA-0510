import cv2
from tkinter import Tk, filedialog

Tk().withdraw()

path = filedialog.askopenfilename(
    title="Select an Image",
    filetypes=[("Image Files", "*.jpg *.png *.jpeg *.bmp")]
)

image = cv2.imread(path)

if image is None:
    print("Image not found!")
else:
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    cv2.imshow("Original Image", image)
    cv2.imshow("Grayscale Image", gray_image)

    cv2.imwrite("grayscale.jpg", gray_image)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
