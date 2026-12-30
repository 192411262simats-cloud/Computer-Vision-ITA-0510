import cv2
import matplotlib.pyplot as plt
from tkinter import Tk, filedialog

def analyze_histogram(path):

    image = cv2.imread(path)

    if image is None:
        print("Image not found!")
        return

    colors = ('b', 'g', 'r')

    plt.figure(figsize=(10, 5))

    for i, color in enumerate(colors):

        histogram = cv2.calcHist(
            [image], [i], None, [256], [0, 256]
        )

        plt.plot(
            histogram,
            color=color,
            label=color.upper() + " Channel"
        )

    plt.title("Color Histogram Analysis")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Frequency")
    plt.xlim([0, 256])
    plt.legend()
    plt.grid()

    plt.show()

Tk().withdraw()

path = filedialog.askopenfilename(
    filetypes=[("Image Files", "*.jpg *.png *.jpeg")]
)

analyze_histogram(path)
