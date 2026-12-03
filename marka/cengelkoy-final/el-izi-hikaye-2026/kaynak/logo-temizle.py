# İkinci görseldeki Çengelköy Final logosunu (amblem + iki yazı plakası) kraft kağıt dokusuyla doldurur.
import cv2, numpy as np
img = cv2.imread('kaynak/orijinal/el-izi-agac.jpg')
m = np.zeros(img.shape[:2], np.uint8)
cv2.rectangle(m, (862, 932), (1030, 1066), 255, -1)   # amblem
cv2.rectangle(m, (738, 1060), (1127, 1198), 255, -1)  # yazı plakaları
m = cv2.dilate(m, np.ones((9, 9), np.uint8))
out = cv2.inpaint(img, m, 25, cv2.INPAINT_TELEA)
cv2.imwrite('/private/tmp/claude-501/s/616387682496/scratchpad/temiz-ham.jpg', out)
cv2.imwrite('/private/tmp/claude-501/s/616387682496/scratchpad/maske.png', m)
