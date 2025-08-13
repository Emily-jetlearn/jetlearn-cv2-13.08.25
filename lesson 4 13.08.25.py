import cv2

image1=cv2.imread(r"C:\Users\olada\OneDrive\Desktop\Opencv\opencvimages\mesa image.jpg",-1)
image2=cv2.imread(r"C:\Users\olada\OneDrive\Desktop\Opencv\opencvimages\space image.jpg",-1)

sumimage=cv2.addWeighted(image1,0.6,image2,0.5,0)
cv2.imshow("adding images",sumimage)
cv2.waitKey(0)
cv2.destroyAllWindows()