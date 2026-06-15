import os

def create_log_dir(dir_name):
    try:
        if not os.path.exists(dir_name):
            os.makedirs(dir_name)
        return True
    except Exception as e:
        print(f"[ERROR] Không thể tạo thư mục {dir_name}: {e}")
        return False
