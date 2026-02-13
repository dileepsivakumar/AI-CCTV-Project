import cv2
import os
import time
from datetime import datetime

class Recorder:
    """A class to handle motion-triggered video recording."""

    def __init__(self, output_dir, cooldown_seconds, fps, frame_size):
        """
        Initializes the recorder.

        Args:
            output_dir (str): Directory to save recorded videos.
            cooldown_seconds (float): Seconds of no motion before stopping recording.
            fps (float): Frames per second for the output video.
            frame_size (tuple): (width, height) of the video frames.
        """
        self.output_dir = output_dir
        self.cooldown_seconds = cooldown_seconds
        self.fps = fps
        self.frame_size = frame_size

        self.is_recording = False
        self.last_motion_time = 0
        self.video_writer = None

        # Create the output directory if it doesn't exist
        os.makedirs(self.output_dir, exist_ok=True)

    def _start_recording(self):
        """Initializes a new video writer to start recording."""
        print("Recording started...")
        self.is_recording = True
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"{self.output_dir}/{timestamp}.avi"
        
        fourcc = cv2.VideoWriter_fourcc(*'XVID')
        self.video_writer = cv2.VideoWriter(filename, fourcc, self.fps, self.frame_size)

    def record_frame(self, frame):
        """Starts recording if not already started and writes the current frame."""
        self.last_motion_time = time.time()
        
        if not self.is_recording:
            self._start_recording()
        
        if self.video_writer:
            self.video_writer.write(frame)

    def stop_if_needed(self):
        """Stops recording if the cooldown period has passed."""
        if self.is_recording and (time.time() - self.last_motion_time > self.cooldown_seconds):
            print(f"Recording stopped. Video saved.")
            self.is_recording = False
            if self.video_writer:
                self.video_writer.release()
                self.video_writer = None