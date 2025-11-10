import cairosvg

# Replace with your actual SVG filename
cairosvg.svg2png(url="marker_0.svg", write_to="marker_0.png", output_width=400, output_height=400)
print("✅ marker_0.png generated successfully!")


# import cv2
# from cv2 import aruco

# img = cv2.imread("markers/marker_0.png")
# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# aruco_dict = aruco.getPredefinedDictionary(aruco.DICT_4X4_50)
# parameters = aruco.DetectorParameters()
# detector = aruco.ArucoDetector(aruco_dict, parameters)

# corners, ids, _ = detector.detectMarkers(gray)
# print("Detected IDs:", ids)
