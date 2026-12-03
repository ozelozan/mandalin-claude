import cv2, sys, json
img = cv2.imread(sys.argv[1]); h, w = img.shape[:2]
det = cv2.FaceDetectorYN.create('/Users/ozanmini/tools/modeller/face_detection_yunet_2023mar.onnx', '', (w, h), 0.5, 0.3, 5000)
res = []
for s in (1.0, 1.6):
    im = cv2.resize(img, None, fx=s, fy=s); det.setInputSize((im.shape[1], im.shape[0]))
    _, f = det.detect(im)
    for r in (f if f is not None else []):
        x, y, bw, bh, sc = r[0]/s, r[1]/s, r[2]/s, r[3]/s, float(r[14])
        res.append([round(x), round(y), round(bw), round(bh), round(sc, 2)])
# dedupe
out = []
for b in sorted(res, key=lambda b: -b[4]):
    cx, cy = b[0]+b[2]/2, b[1]+b[3]/2
    if all(abs(cx-(o[0]+o[2]/2)) > o[2]*0.5 or abs(cy-(o[1]+o[3]/2)) > o[3]*0.5 for o in out): out.append(b)
out.sort(key=lambda b: b[0])
print(json.dumps(out))
vis = img.copy()
for i, b in enumerate(out):
    cv2.rectangle(vis, (b[0], b[1]), (b[0]+b[2], b[1]+b[3]), (0, 0, 255), 2)
    cv2.putText(vis, str(i), (b[0], b[1]-4), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
cv2.imwrite(sys.argv[2], vis)
