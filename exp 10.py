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
    rotated = cv2.rotate(
        image, cv2.ROTATE_90_CLOCKWISE
    )

    cv2.imshow("Original Image", image)
    cv2.imshow("90 Degree Clockwise Rotation", rotated)

    cv2.imwrite("rotated_90.jpg", rotated)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
