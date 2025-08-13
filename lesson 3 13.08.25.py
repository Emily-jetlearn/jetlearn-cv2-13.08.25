import cv2

image=cv2.imread(r"C:\Users\olada\OneDrive\Desktop\Opencv\opencvimages\pikachu image 2.png",-1)
B,G,R=cv2.split(image)
cv2.imshow("original",image)
cv2.waitKey(0)
cv2.imshow("blue saturation", B)
cv2.waitKey(0)
cv2.imshow("green saturation", G)
cv2.waitKey(0)
cv2.imshow("red saturation", R)
cv2.waitKey(0)
cv2.destroyAllWindows()