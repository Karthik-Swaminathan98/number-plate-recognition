import cv2
import imutils
import numpy as np
import pytesseract
from PIL import Image

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders


pytesseract.pytesseract.tesseract_cmd=r'C:\\Program Files\\Tesseract-OCR\\tesseract.exe'
cap=cv2.VideoCapture(0)
while(True):
    ret,frame=cap.read()
    cv2.imshow("Display",frame)
    if cv2.waitKey(1) & 0xFF==ord('q'):
        cv2.imwrite("NewPicture.png",frame)
        print('Picture taken')
        break
cap.release()
cv2.destroyAllWindows()

img = cv2.imread('NewPicture.png',cv2.IMREAD_COLOR)
cv2.imshow("Display",img)

img = cv2.resize(img, (620,480) )

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) 
gray = cv2.bilateralFilter(gray, 11, 17, 17) 
edged = cv2.Canny(gray, 30, 200) 
cnts = cv2.findContours(edged.copy(), cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
cnts = imutils.grab_contours(cnts)
cnts = sorted(cnts, key = cv2.contourArea, reverse = True)[:10]
screenCnt = None

for c in cnts:
 # approximate the contour
 peri = cv2.arcLength(c, True)
 approx = cv2.approxPolyDP(c, 0.018 * peri, True)
 if len(approx) == 4:
  screenCnt = approx
  break

if screenCnt is None:
 detected = 0
 print("No contour detected")
else:
 detected = 1

if detected == 1:
 cv2.drawContours(img, [screenCnt], -1, (0, 255, 0), 3)


mask = np.zeros(gray.shape,np.uint8)
new_image = cv2.drawContours(mask,[screenCnt],0,255,-1,)
new_image = cv2.bitwise_and(img,img,mask=mask)
(x, y) = np.where(mask == 255)
(topx, topy) = (np.min(x), np.min(y))
(bottomx, bottomy) = (np.max(x), np.max(y))
Cropped = gray[topx:bottomx+1, topy:bottomy+1]
text = pytesseract.image_to_string(Cropped, config='--psm 11')
print("Detected Number is:",text)
cv2.imshow('image',img)
cv2.imshow('Cropped',Cropped)
cv2.imwrite('NewPicture.jpg',Cropped)
'''
if text=='~HR26DK8337':
    msg="Name:Krishna\nNumber Plate:~HR26DK8337\nPhone no:9983557401"
elif text=='MH12DE1433':
    msg="Name:Joseph\nNumber Plate: MH12DE1433\nPhone no:8876550014"
elif text=='TN22 AT 9066':
    msg="Name:Durairaj\nNumber Plate: TN22 AT 9066\nPhone no:9964701325"

mail_content = msg      
sender_address = 'smartdoorvideo@gmail.com'
sender_pass = 'Qwerty@98'
receiver_address = ['youthboyz98@gmail.com','karthik94870@gmail.com']
#receiver_address = ['abdulmsd7@gmail.com','elamvazhuthi62@gmail.com']
message = MIMEMultipart()
message['From'] = sender_address
message['To'] = ", ".join(receiver_address)
message['Subject'] = 'TESTING'
message.attach(MIMEText(mail_content, 'plain'))
attach_file_name = 'NewPicture.jpg'
attach_file = open(attach_file_name, 'rb') 
payload = MIMEBase('application', 'octate-stream')
payload.set_payload((attach_file).read())
encoders.encode_base64(payload) 
payload.add_header('Content-Disposition', 'attachment', filename=attach_file_name)
message.attach(payload)        
session = smtplib.SMTP('smtp.gmail.com', 587) 
session.starttls() 
session.login(sender_address, sender_pass) 
text = message.as_string()
session.sendmail(sender_address, receiver_address, text)
session.quit()
print('Mail Sent')'''
cv2.waitKey(0)
cv2.destroyAllWindows()
