import cv2

#colour image
#method 1 - using cv2.IMREAD_COLOR
'''image1=cv2.imread("pikachu.png",cv2.IMREAD_COLOR)
cv2.imshow("pikachu image",image1)
cv2.waitKey(0)
cv2.destroyAllWindows()'''

#method 2 - using 1
image1=cv2.imread("pikachu.png",1)
cv2.imshow("pikachu image",image1)
cv2.waitKey(0)
cv2.destroyAllWindows()

#greyscale image
#method 1 - using cv2.IMREAD_GRAYSCALE
'''image1=cv2.imread("pikachu.png",cv2.IMREAD_GRAYSCALE)
cv2.imshow("pikachu image",image1)
cv2.waitKey(0)
cv2.destroyAllWindows()'''

#method 2 - using 0
'''image1=cv2.imread("pikachu.png",0)
cv2.imshow("pikachu image",image1)
cv2.waitKey(0)
cv2.destroyAllWindows()'''

#unchanged image
#method 1 - using cv2.IMREAD_UNCHANGED
'''image1=cv2.imread("pikachu.png",cv2.IMREAD_UNCHANGED)
cv2.imshow("pikachu image",image1)
cv2.waitKey(0)
cv2.destroyAllWindows()'''

#method 2 - using -1
image1=cv2.imread("pikachu.png",-1)
cv2.imshow("pikachu image",image1)
cv2.waitKey(0)
cv2.destroyAllWindows()
