# 🖱️ Virtual Mouse Using Computer Vision

A real-time computer vision application that enables users to control their computer's mouse cursor through the movement of a colored object using a webcam, eliminating the need for a physical mouse for cursor movement.

The system utilizes OpenCV for real-time object detection and tracking, NumPy for coordinate transformation, and PyAutoGUI for automated mouse cursor control.

## 🏷️ Technologies Used

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![PyAutoGUI](https://img.shields.io/badge/PyAutoGUI-Automation-orange?style=for-the-badge)
![Computer Vision](https://img.shields.io/badge/Computer_Vision-Image_Processing-blue?style=for-the-badge)

## 📌 Project Overview

Traditional computer interaction relies on physical input devices such as a mouse or touchpad. This project explores an alternative approach to Human-Computer Interaction (HCI) by utilizing real-time computer vision techniques.

The application captures live video through a webcam, detects a specific colored object, calculates its spatial position, and translates its movement into corresponding mouse cursor movements on the computer screen.

This project demonstrates how computer vision and automation can be integrated to build a touchless cursor control system without requiring specialized hardware or machine learning models.

## ✨ Key Features

- Real-time object detection using a webcam.
- Touchless mouse cursor movement.
- HSV-based color detection and segmentation.
- Contour detection for accurate object localization.
- Automatic selection of the largest detected contour.
- Dynamic coordinate mapping between camera and screen.
- Real-time bounding box and object center visualization.
- Binary mask visualization for detection monitoring.
- Simple, lightweight implementation.
- No external sensors or model training required.

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Webcam Input] --> B[Real-Time Frame Capture]
    B --> C[BGR to HSV Conversion]
    C --> D[Color Thresholding]
    D --> E[Binary Mask Generation]
    E --> F[Contour Detection]
    F --> G[Largest Contour Selection]
    G --> H[Bounding Box and Center Calculation]
    H --> I[Screen Coordinate Mapping]
    I --> J[PyAutoGUI Cursor Control]
    H --> K[Real-Time Visualization]
```

## ⚙️ How It Works

### 1. Video Capture

The webcam continuously captures video frames using OpenCV's VideoCapture functionality.

### 2. Color Space Conversion

Each captured frame is converted from BGR to HSV color space to facilitate color-based object detection.

### 3. Color Segmentation

A predefined HSV color range is used to isolate the target-colored object from the surrounding environment.

```python
lower_color = np.array([0, 100, 100])
upper_color = np.array([10, 255, 255])
```

The current configuration detects a specific range of red color.

### 4. Contour Detection

OpenCV identifies contours within the generated binary mask. The largest contour is selected as the target object.

### 5. Object Localization

A bounding rectangle is generated around the detected object, and its center coordinates are calculated.

```python
center_x = x + w // 2
center_y = y + h // 2
```

### 6. Coordinate Transformation

NumPy interpolation maps the detected object's camera coordinates to the computer's screen resolution.

### 7. Mouse Cursor Control

PyAutoGUI moves the mouse cursor to the calculated screen coordinates in real time.

### 8. Visual Feedback

The system displays the live webcam feed with a bounding box and center point, along with the binary detection mask.

## 🛠️ Technical Stack

| Technology | Purpose |
|------------|---------|
| Python | Core application development |
| OpenCV | Video capture, image processing and object tracking |
| NumPy | Numerical operations and coordinate transformation |
| PyAutoGUI | Mouse cursor automation |
| HSV Color Space | Color-based object segmentation |
| Contour Detection | Object identification and localization |
| Linear Interpolation | Camera-to-screen coordinate mapping |

## 📂 Project Structure

```text
Virtual-Mouse/
│
├── virtual_mouse.py
├── requirements.txt
└── README.md
```

## 🚀 Installation and Setup

### Prerequisites

- Python 3.x
- Functional webcam
- Desktop or laptop computer
- Red-colored object or glove

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Virtual-Mouse.git
cd Virtual-Mouse
```

### Step 2: Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

Activate the environment on Linux or macOS:

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install opencv-python numpy pyautogui
```

Alternatively, install using the requirements file:

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python virtual_mouse.py
```

## 🎮 Usage Instructions

1. Launch the Python application.
2. Position a red-colored object in front of the webcam.
3. Ensure sufficient lighting for proper color detection.
4. Move the object horizontally or vertically.
5. Observe the corresponding mouse cursor movement.
6. Monitor the detected object through the webcam window.
7. Press `Q` while the OpenCV window is focused to terminate the application.

## 📸 Demo and Screenshots

Add project screenshots or a demonstration GIF here to showcase the real-time functionality of the virtual mouse.

## 🌐 Potential Applications

- Human-Computer Interaction (HCI)
- Touchless computer interfaces
- Accessibility-focused assistive technologies
- Smart classroom applications
- Interactive presentation systems
- Virtual and augmented reality interfaces
- Computer vision research and education

## 🧠 Concepts Implemented

- Real-Time Computer Vision
- Digital Image Processing
- HSV Color Space Transformation
- Image Thresholding
- Binary Mask Generation
- Contour Extraction
- Bounding Box Localization
- Object Tracking
- Linear Interpolation
- Human-Computer Interaction
- GUI Automation

## ⚠️ Current Limitations

- Detection accuracy depends on environmental lighting.
- Similar-colored background objects may interfere with tracking.
- The current HSV range detects only a portion of the red color spectrum.
- Sudden object movements may cause cursor instability.
- The current implementation supports cursor movement only.
- Mouse clicking, scrolling, and dragging are not yet implemented.

## 🔮 Future Enhancements

- Integrate MediaPipe for hand landmark detection.
- Implement gesture-based left and right mouse clicks.
- Add scrolling and drag-and-drop functionality.
- Introduce cursor smoothing to reduce jitter.
- Implement noise reduction using morphological operations.
- Support adaptive color calibration.
- Add configurable cursor sensitivity.
- Develop a graphical user interface.
- Extend the system to support multi-gesture interaction.

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Developing real-time computer vision applications.
- Processing and analyzing live video streams.
- Implementing color-based object detection.
- Extracting spatial information using image processing.
- Mapping coordinates between different reference systems.
- Integrating computer vision with desktop automation.
- Designing alternative Human-Computer Interaction systems.

## 👨‍💻 Author

**G. Chandra Mani Shankar**

Artificial Intelligence & Machine Learning Student

Passionate about Computer Vision, Artificial Intelligence, Machine Learning, and developing intelligent real-world applications.


## 🤝 Contributing

Contributions, suggestions, and improvements are welcome. Feel free to fork this repository, create an issue, or submit a pull request.

## ⭐ Support

If you find this project interesting or useful, consider giving this repository a star.

---

**Transforming real-world object movements into digital interactions through Computer Vision.**
