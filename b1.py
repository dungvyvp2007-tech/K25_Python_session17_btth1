raw_logs = []
processed_logs = []

def clean_logs():
    print("--- NẠP DỮ LIỆU LOG ---")
    raw_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
    if not raw_input.strip():
        print("Dữ liệu nhập vào rỗng.")
        return
    
    del_chars = "!@#$"
    trans_table = str.maketrans("", "", del_chars)
    cleaned_string = raw_input.translate(trans_table)
    
    global raw_logs
    raw_logs = [log.strip() for log in cleaned_string.split(";") if log.strip()]
    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")

def filter_logs():
    print("--- LỌC CẢNH BÁO ---")
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return
    
    global processed_logs
    processed_logs = [
        log for log in raw_logs 
        if "ERROR" in log.upper() or "CRITICAL" in log.upper()
    ]
    
    if not processed_logs:
        print("Không tìm thấy cảnh báo nguy hiểm nào.")
    else:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
        for log in processed_logs:
            print(f"- {log}")

def mask_ip_logs():
    print("--- MÃ HÓA IP ---")
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return
    if not processed_logs:
        print("Chưa có log cảnh báo nào được lọc từ chức năng 2.")
        return
    
    masked_list = []
    for log in processed_logs:
        words = log.split()
        new_words = []
        for word in words:
            if "." in word:
                parts = word.split(".")
                if len(parts) == 4:
                    parts[2] = "*"
                    parts[3] = "*"
                    word = ".".join(parts)
            new_words.append(word)
        masked_list.append(" ".join(new_words))
    
    print("Báo cáo log an toàn:")
    for idx, log in enumerate(masked_list, start=1):
        print(f"{idx}. {log}")
    return masked_list

while True:
    print("\n============= SECURITY LOG ANALYZER =============")
    print("1. Nhập và làm sạch dữ liệu Log thô")
    print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
    print("3. Mã hóa địa chỉ IP (Masking)")
    print("4. Đóng hệ thống")
    print("=================================================")
    
    choice = input("Chọn chức năng (1-4): ").strip()
    print()
    
    if choice == "1":
        clean_logs()
    elif choice == "2":
        filter_logs()
    elif choice == "3":
        mask_ip_logs()
    elif choice == "4":
        print("Đang đóng hệ thống... Tạm biệt!")
        break
    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 4.")