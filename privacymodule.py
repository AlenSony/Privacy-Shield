import cv2
import numpy as np
from ultralytics import YOLO
import tkinter as tk
from PIL import Image, ImageTk, ImageFilter
import pyautogui

# Load YOLOv8 model
model = YOLO('yolov8n.pt')

class PrivacyGuard:
    def __init__(self):
        self.root = tk.Tk()
        self.root.withdraw() # Hide initially
        self.root.attributes("-fullscreen", True)
        self.root.attributes("-topmost", True) # Keep it on top of all apps
        
        self.label = tk.Label(self.root)
        self.label.pack()
        
        self.is_blurred = False
        self.cap = cv2.VideoCapture(0)

    def show_blur(self):
        if not self.is_blurred:
            # Take a screenshot
            screenshot = pyautogui.screenshot()
            # Apply a heavy blur
            blurred_image = screenshot.filter(ImageFilter.GaussianBlur(radius=20))
            
            # Convert to Tkinter format
            self.tk_image = ImageTk.PhotoImage(blurred_image)
            self.label.config(image=self.tk_image)
            
            self.root.deiconify()
            self.is_blurred = True
        self.root.update()

    def hide_blur(self):
        if self.is_blurred:
            self.root.withdraw()
            self.is_blurred = False
        self.root.update()

    def run(self):
        while True:
            ret, frame = self.cap.read()
            if not ret: break

            # Detection
            results = model(frame, stream=True, verbose=False)
            phone_detected = False
            for r in results:
                if 67 in r.boxes.cls.tolist():
                    phone_detected = True
                    break

            if phone_detected:
                self.show_blur()
            else:
                self.hide_blur()

            # Show the camera feed so you can monitor it
            cv2.imshow('Privacy Monitor', frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        self.cap.release()
        cv2.destroyAllWindows()
        self.root.destroy()

if __name__ == "__main__":
    guard = PrivacyGuard()
    guard.run()