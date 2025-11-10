import cv2
from cv2 import aruco
import os

os.makedirs("markers", exist_ok=True)
aruco_dict = aruco.getPredefinedDictionary(aruco.DICT_4X4_50)

for marker_id in range(5):
    marker_size = 400
    if hasattr(aruco, "drawMarker"):
        marker_img = aruco.drawMarker(aruco_dict, marker_id, marker_size)
    elif hasattr(aruco, "generateImageMarker"):
        marker_img = aruco.generateImageMarker(aruco_dict, marker_id, marker_size)
    else:
        raise AttributeError("Neither drawMarker nor generateImageMarker found in cv2.aruco")

    path = os.path.join("markers", f"marker_{marker_id}.png")
    cv2.imwrite(path, marker_img)
    print(f"Saved: {path}")



# import cv2
# from cv2 import aruco
# import os

# os.makedirs("markers", exist_ok=True)
# aruco_dict = aruco.getPredefinedDictionary(aruco.DICT_4X4_50)

# for marker_id in range(5):
#     marker_img = aruco.drawMarker(aruco_dict, marker_id, 400)
#     cv2.imwrite(f"markers/marker_{marker_id}.png", marker_img)
#     print(f"Saved marker {marker_id}")



# # import cv2
# # import os

# # save_folder = "markers"
# # os.makedirs(save_folder, exist_ok=True)

# # aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)

# # for marker_id in range(5):
# #     marker_size = 400
# #     marker_img = cv2.aruco.generateImageMarker(aruco_dict, marker_id, marker_size)
# #     file_path = os.path.join(save_folder, f"marker_{marker_id}.png")
# #     cv2.imwrite(file_path, marker_img)
# #     print(f"Marker {marker_id} saved at {file_path}")

