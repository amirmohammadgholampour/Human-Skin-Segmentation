# Human Skin Segmentation using Classical Image Processing

## Overview
**Human skin detection** is a fundamental task in computer vision that aims to isolate skin regions from an image. This technique is widely used in applications such as face analysis, gesture recognition, medical image preprocessing, and as an initial step for more advanced vision systems. By extracting only skin regions, unnecessary background information is removed, making further processing simpler and more efficient.

## Why YCrCb Color Space?
In this project, input images are converted from the **BGR color space to YCrCb**. The key reason for this conversion is that YCrCb separates **luminance (Y)** from **chrominance (Cr and Cb)**. Skin color information is mainly represented in the Cr and Cb channels, while the Y channel is strongly affected by lighting conditions. By ignoring the Y channel, skin detection becomes more stable under different illumination environments.

## Skin Masking using Cr and Cb Channels
Skin regions are extracted by applying a **binary mask** using predefined threshold ranges on the **Cr and Cb channels**. This classical threshold-based approach filters out non-skin colors and keeps only the pixels that statistically correspond to human skin tones. This step forms the core of the skin detection pipeline.

## Morphological Operations for Region Refinement
After generating the initial skin mask, **morphological operations** such as closing and opening are applied. Closing helps fill small holes inside facial skin regions, while opening removes isolated noise and small artifacts. These operations improve the continuity and visual quality of the detected skin areas, especially on the face and ears.

## Future Work
Currently, this project is implemented using **only classical image processing techniques** and does not include any deep learning models. In future versions, a deep learning–based segmentation model may be integrated to improve robustness against lighting variations, diverse skin tones, and complex backgrounds.

## How to Run the Project
To run this project, follow these steps:

1. Make sure **Python3** is installed on your system.

2. Create and activate a **virtual environment**:
- Create virtual environment: ``` python3 -m venv venv ``` 
- active in linux: ``` venv\Scripts\activate ``` 
- active in windows: ``` source venv/bin/activate ``` 

3. Install the required dependencies:
   - Install opencv, numpy and matplotlib library: ``` pip install opencv-python numpy matplotlib ``` 

4. Run the main script:
   ```python main.py```

## Results
Below is an example of the project output, showing the original image, the generated skin mask, and the final extracted skin regions.

![Skin Detection Result](output/output.png)