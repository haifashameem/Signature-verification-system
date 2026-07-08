import cv2
import os
def preprocess_sign(img_path, target_size=(224,224)):
    img = cv2.imread(img_path)
    if img is None:
        raise FileNotFoundError(f"Image not found: {img_path}")
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    resized=cv2.resize(gray_img, target_size, interpolation=cv2.INTER_AREA)
    return resized
if __name__=="__main__":
    test_file="data/references/user1_base.jpeg"
    try:
        processed=preprocess_sign(test_file)
        print("Success..")
        cv2.imwrite(os.path.join('data/references/user1_base_processed.jpeg'),processed)
    except Exception as e:
        print("ERROR:", e)
