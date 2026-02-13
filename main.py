import cv2
import config
import time
from utils.motion_detector import MotionDetector
from utils.recorder import Recorder
from utils.logger import ActivityLogger

def main():
    """Main function to run the AI CCTV application with Status HUD."""
    print("Starting AI CCTV...")
    
    # --- Initialization ---
    cap = cv2.VideoCapture(config.WEBCAM_INDEX)
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    # Set camera resolution from config
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.VIDEO_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.VIDEO_HEIGHT)

    logger = ActivityLogger(config.LOG_FILE)
    logger.log("System started. Monitoring for motion.")

    # Note: min_area comes from your config.MOTION_THRESHOLD
    motion_detector = MotionDetector(threshold=25, min_area=config.MOTION_THRESHOLD)
    
    recorder = Recorder(
        output_dir=config.RECORDINGS_DIR,
        cooldown_seconds=config.RECORD_COOLDOWN_SECONDS,
        fps=config.FPS,
        frame_size=(config.VIDEO_WIDTH, config.VIDEO_HEIGHT)
    )

    motion_was_found_previously = False

    # --- Main Loop ---
    while True:
        success, frame = cap.read()
        if not success:
            logger.log("Error: Failed to capture frame.")
            break

        # 1. Detect Motion
        motion_found, processed_frame = motion_detector.detect(frame)

        # 2. Logic for Logging and Status
        if motion_found:
            status_text = "STATUS: RECORDING"
            status_color = (0, 0, 255)  # Red
            
            # Start recording the raw frame
            recorder.record_frame(frame)
            
            if not motion_was_found_previously:
                logger.log("Motion detected. Recording started.")
                
            # [FUTURE STEP]: Place AI Weapon Detection call here
            # weapon_found = weapon_ai.detect(frame)
            
        else:
            status_text = "STATUS: MONITORING"
            status_color = (0, 255, 0)  # Green
            recorder.stop_if_needed()
            
            if motion_was_found_previously:
                logger.log("Motion stopped. Monitoring for motion.")

        motion_was_found_previously = motion_found

        # --- Draw Status HUD on screen ---
        # Draw a semi-transparent black bar at the top for the text
        overlay = processed_frame.copy()
        cv2.rectangle(overlay, (0, 0), (config.VIDEO_WIDTH, 40), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.5, processed_frame, 0.5, 0, processed_frame)

        # Add the Status Text
        cv2.putText(
            processed_frame, 
            status_text, 
            (20, 28), 
            cv2.FONT_HERSHEY_SIMPLEX, 
            0.6, 
            status_color, 
            2
        )
        
        # Add Timestamp to the HUD
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        cv2.putText(
            processed_frame, 
            timestamp, 
            (config.VIDEO_WIDTH - 200, 28), 
            cv2.FONT_HERSHEY_SIMPLEX, 
            0.5, 
            (255, 255, 255), 
            1
        )

        # Show the result
        cv2.imshow("AI CCTV Feed", processed_frame)

        # --- Exit Logic ---
        if cv2.waitKey(1) & 0xFF == ord('q'):
            logger.log("System stopped by user.")
            if recorder.is_recording:
                recorder.stop_if_needed()
            break
            
    # --- Cleanup ---
    cap.release()
    cv2.destroyAllWindows()
    print("Application stopped.")

if __name__ == "__main__":
    main()