import os
import glob
import json
import shutil
import gdown

folder_id = os.environ.get("GDRIVE_FOLDER_ID")
if not folder_id:
    raise ValueError("ไม่พบค่า GDRIVE_FOLDER_ID ใน GitHub Secrets")

temp_dir = "temp_gdrive_download"
if os.path.exists(temp_dir):
    shutil.rmtree(temp_dir)
os.makedirs(temp_dir, exist_ok=True)

folder_url = f"https://drive.google.com/drive/folders/{folder_id}"
print("กำลังสแกนและดาวน์โหลดไฟล์จากโฟลเดอร์ Google Drive...")
gdown.download_folder(url=folder_url, output=temp_dir, quiet=False, use_cookies=False)

# ค้นหาไฟล์ .json ทั้งหมดที่โหลดมาได้ (เลือกไฟล์ที่แก้ไขล่าสุดหากมีหลายไฟล์)
json_files = glob.glob(os.path.join(temp_dir, "**", "*.json"), recursive=True)
if not json_files:
    raise FileNotFoundError("ไม่พบไฟล์ .json ในโฟลเดอร์ Google Drive (ตรวจสอบว่าแชร์โฟลเดอร์เป็น Anyone with the link แล้ว)")

latest_json = max(json_files, key=os.path.getmtime)
print(f"พบไฟล์เป้าหมาย: {os.path.basename(latest_json)}")

with open(latest_json, "r", encoding="utf-8") as f:
    parsed_json = json.load(f)

with open("data.json", "w", encoding="utf-8") as f:
    json.dump(parsed_json, f, ensure_ascii=False, indent=2)

shutil.rmtree(temp_dir)
print("อัปเดตไฟล์ data.json สำเร็จเรียบร้อย")
