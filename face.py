import cv2

#inits
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml') #load face detection classifier
cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION) #opens webcam with AVFoundation backend

# set camera properties
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

print("Press 'q' to quit")
while True:
    ret, frame = cap.read() # read frame

    if not ret:
        print("Failed to grab frame")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) #convert to grayscale
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)) #detect face

    # draw rectangle around face
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, 'Face', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 1)

    cv2.imshow('Face Tracker', frame) #disp frame
 
    # keyboard interrupt w/ 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# release everything
cap.release()
cv2.destroyAllWindows()