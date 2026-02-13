import cv2

class MotionDetector:
    """A simple class to detect motion in a video stream."""
    
    def __init__(self, threshold=30, min_area=500):
        """
        Initializes the motion detector.
        
        Args:
            threshold (int): The sensitivity for detecting changes. Lower is more sensitive.
            min_area (int): The minimum size of a moving object to be considered 'motion'.
        """
        self.threshold = threshold
        self.min_area = min_area
        self.background = None

    def detect(self, frame):
        """
        Detects motion in a single frame.
        
        Args:
            frame: The current frame from the video feed.
            
        Returns:
            A tuple containing:
            - motion_found (bool): True if motion is detected, False otherwise.
            - processed_frame: The frame with motion contours drawn on it.
        """
        # Convert the frame to grayscale and apply a blur to reduce noise
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.GaussianBlur(gray, (21, 21), 0)

        # If this is the first frame, store it as the background and return
        if self.background is None:
            self.background = gray
            return False, frame

        # Compute the absolute difference between the background and the current frame
        frame_delta = cv2.absdiff(self.background, gray)

        # Apply a threshold to the delta frame to get a binary image
        # Pixels with a difference greater than 'self.threshold' will be white
        thresh = cv2.threshold(frame_delta, self.threshold, 255, cv2.THRESH_BINARY)[1]

        # Dilate the thresholded image to fill in holes
        thresh = cv2.dilate(thresh, None, iterations=2)

        # Find contours (outlines of moving objects)
        contours, _ = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        motion_found = False
        processed_frame = frame.copy()

        # Loop over the contours
        for contour in contours:
            # If the contour is too small, ignore it
            if cv2.contourArea(contour) < self.min_area:
                continue

            # A significant contour was found, so motion is detected
            motion_found = True
            (x, y, w, h) = cv2.boundingRect(contour)
            cv2.rectangle(processed_frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            
        return motion_found, processed_frame