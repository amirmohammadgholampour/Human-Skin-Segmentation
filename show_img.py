import math 
import matplotlib.pyplot as plt 
import matplotlib
matplotlib.use("Agg")

def show_images(image_list, cols=3, figsize=(12, 8)):
    rows = math.ceil(len(image_list) / cols)
    plt.figure(figsize=figsize)
    for idx, (img, title) in enumerate(image_list):
        plt.subplot(rows, cols, idx + 1)
        if img.ndim != 2:
            plt.imshow(img[..., ::-1])
        else:
            plt.imshow(img, cmap="gray")
        plt.title(title)
        plt.axis("off")
    plt.tight_layout()
    plt.savefig("output.png")