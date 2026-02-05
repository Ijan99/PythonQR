import cv2
from pyzbar.pyzbar import decode

cap = cv2.VideoCapture(0)

print("Show a QR code to the camera. Press 'q' to quit.")

while True:
    success, frame = cap.read()

    for code in decode(frame):
        data = code.data.decode("utf-8")
        print("Scanned data:", data)

    cv2.imshow("QR Scanner", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
