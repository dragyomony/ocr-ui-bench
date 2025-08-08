import os, cv2, pytesseract, pandas as pd
from Levenshtein import distance as edit_distance

def read_truth(csv_path):
    return pd.read_csv(csv_path)

def eval_image(path, expected):
    img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    img = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
    text = pytesseract.image_to_string(img, lang="eng").strip()
    return text, edit_distance(text, expected)

def main():
    truth = read_truth("data/truth.csv")
    rows = []
    for _, row in truth.iterrows():
        p = os.path.join("data", row["file"])
        got, ed = eval_image(p, row["text"])
        rows.append({"file": row["file"], "expected": row["text"], "got": got, "edit_distance": ed})
    df = pd.DataFrame(rows)
    df.to_csv("report.csv", index=False)
    print("Wrote report.csv")

if __name__ == "__main__":
    main()
