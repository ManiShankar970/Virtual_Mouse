import cv2
import numpy as np
import pyautogui

# Define the color range for the object to track (e.g., a red glove)
lower_color = np.array([0, 100, 100])  # Lower bound of HSV
upper_color = np.array([10, 255, 255])  # Upper bound of HSV

# Initialize the webcam
cap = cv2.VideoCapture(0)

# Get the screen size
screen_width, screen_height = pyautogui.size()

while True:
    # Read a frame from the webcam
    ret, frame = cap.read()
    if not ret:
        break

    # Convert the frame to HSV color space
    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Create a mask for the color
    mask = cv2.inRange(hsv_frame, lower_color, upper_color)

    # Find contours in the mask
    contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    if contours:
        # Get the largest contour
        largest_contour = max(contours, key=cv2.contourArea)

        # Get the coordinates of the bounding box around the largest contour
        x, y, w, h = cv2.boundingRect(largest_contour)

        # Calculate the center of the bounding box
        center_x = x + w // 2
        center_y = y + h // 2

        # Map the coordinates to the screen size
        screen_x = np.interp(center_x, [0, frame.shape[1]], [0, screen_width])
        screen_y = np.interp(center_y, [0, frame.shape[0]], [0, screen_height])

        # Move the mouse to the new position
        pyautogui.moveTo(screen_x, screen_y)

        # Draw a rectangle around the detected object
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.circle(frame, (center_x, center_y), 5, (255, 0, 0), -1)

    # Show the original frame and the mask
    cv2.imshow('Virtual Mouse', frame)
    cv2.imshow('Mask', mask)

    # Break the loop if 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the webcam and close the windows
cap.release()
cv2.destroyAllWindows()
