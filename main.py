import cv2
import mediapipe as mp
import numpy as np



class FingerDetector:

    def __init__(self):

        print("Program Started...")

        self.mp_hands = mp.solutions.hands
        self.mp_draw = mp.solutions.drawing_utils

        # Drawing Utility
        self.mp_draw = mp.solutions.drawing_utils

        # Hand Detection Object
        self.hands = self.mp_hands.Hands(
            max_num_hands=1,
            min_detection_confidence=0.7
        )

        # Camera Start
        self.cap = cv2.VideoCapture(0)

    def detectFinger(self, hand_landmarks):

        finger_name = "UNKNOWN"

        lm = hand_landmarks.landmark

        # THUMB
        if (
            lm[4].x < lm[3].x and
            lm[8].y > lm[6].y and
            lm[12].y > lm[10].y and
            lm[16].y > lm[14].y and
            lm[20].y > lm[18].y
        ):

            finger_name = "THUMB"

        # INDEX FINGER
        elif (
            lm[8].y < lm[6].y and
            lm[12].y > lm[10].y and
            lm[16].y > lm[14].y and
            lm[20].y > lm[18].y
        ):

            finger_name = "INDEX FINGER"

        # MIDDLE FINGER
        elif (
            lm[8].y > lm[6].y and
            lm[12].y < lm[10].y and
            lm[16].y > lm[14].y and
            lm[20].y > lm[18].y
        ):

            finger_name = "MIDDLE FINGER"

        # RING FINGER
        elif (
            lm[8].y > lm[6].y and
            lm[12].y > lm[10].y and
            lm[16].y < lm[14].y and
            lm[20].y > lm[18].y
        ):

            finger_name = "RING FINGER"

        # PINKY FINGER
        elif (
            lm[8].y > lm[6].y and
            lm[12].y > lm[10].y and
            lm[16].y > lm[14].y and
            lm[20].y < lm[18].y
        ):

            finger_name = "PINKY FINGER"

        # FULL HAND
        elif (
            lm[8].y < lm[6].y and
            lm[12].y < lm[10].y and
            lm[16].y < lm[14].y and
            lm[20].y < lm[18].y
        ):

            finger_name = "FULL HAND"

        return finger_name 
    def runProgram(self):

        while True:
 
            success, frame = self.cap.read()

            if not success:
                break
 
            frame = cv2.flip(frame, 1)
 
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
 
            result = self.hands.process(rgb_frame)
 
            output_window = np.ones((300, 500, 3),
                                    dtype="uint8") * 255

            detected_text = "SHOW YOUR HAND"
 
            if result.multi_hand_landmarks:

                for hand_landmarks in result.multi_hand_landmarks:
 
                    self.mp_draw.draw_landmarks(
                        frame,
                        hand_landmarks,
                        self.mp_hands.HAND_CONNECTIONS
                    )
 
                    detected_text = self.detectFinger(
                        hand_landmarks
                    )
 
            cv2.putText(
                output_window,
                detected_text,
                (40, 150),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 0),
                3
            )
 
            cv2.imshow("Camera UI", frame)
 
            cv2.imshow("Detection UI", output_window)
 
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
 
        self.cap.release()
 
        cv2.destroyAllWindows()

obj = FingerDetector()

obj.runProgram()