parking_list = []
next_id = 1

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ BÃI ĐỖ XE THÔNG MINH =====")
    print("1. Check-in (Thêm xe vào bãi)")
    print("2. Báo cáo tồn kho (Danh sách xe)")
    print("3. Tìm kiếm xe theo biển số")
    print("4. Check-out (Tính phí và trả xe)")
    print("5. Thoát chương trình")
    print("================================================")
    
    lua_chon = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    if lua_chon == "1":
        print("\n--- TIẾN HÀNH CHECK-IN ---")
        
        biyen_so = input("Nhập biển số xe: ").strip().upper()
        while biyen_so == "":
            print("[ERR-02] Biển số xe không được để trống!")
            biyen_so = input("Nhập lại biển số xe: ").strip().upper()
            
        trung_bien = False
        for xe in parking_list:
            if xe["plate"] == biyen_so:
                trung_bien = True
                break
                
        if trung_bien == True:
            print("[ERR-03] Thao tác thất bại: Biển số xe này đã có trong bãi!")
        else:
            print("Chọn loại xe (1: Xe máy | 2: Ô tô)")
            loai_xe_nhap = input("Nhập lựa chọn: ").strip()
            while loai_xe_nhap != "1" and loai_xe_nhap != "2":
                print("[ERR-02] Lựa chọn sai! Chỉ nhập 1 (Xe máy) hoặc 2 (Ô tô)")
                loai_xe_nhap = input("Nhập lại loại xe: ").strip()
                
            if loai_xe_nhap == "1":
                ten_loai = "Xe may"
            else:
                ten_loai = "O to"
                
            str_gio_vao = input("Nhập giờ vào (0-23): ").strip()
            while not str_gio_vao.isdigit() or int(str_gio_vao) < 0 or int(str_gio_vao) > 23:
                print("[ERR-02] Giờ vào không hợp lệ! Phải là số nguyên từ 0 đến 23.")
                str_gio_vao = input("Nhập lại giờ vào (0-23): ").strip()
                
            gio_vao = int(str_gio_vao)
            
            xe_moi = {
                "id": next_id,
                "plate": biyen_so,
                "type": ten_loai,
                "entry_time": gio_vao
            }
            parking_list.append(xe_moi)
            next_id = next_id + 1
            print("Check-in thành công! Đã cấp ID:", xe_moi["id"])
            
    elif lua_chon == "2":
        print("\n--- BÁO CÁO TỒN KHO ---")
        if len(parking_list) == 0:
            print("Danh sách xe hiện đang trống (Bãi xe trống).")
        else:
            print(f"{'ID':<5}{'Biển số':<15}{'Loại xe':<15}{'Giờ vào':<10}")
            print("-" * 50)
            for xe in parking_list:
                print(f"{xe['id']:<5}{xe['plate']:<15}{xe['type']:<15}{xe['entry_time']:<10}")
            print("-" * 50)
            print("Tổng số lượng xe đang có trong bãi:", len(parking_list))
            
    elif lua_chon == "3":
        print("\n--- TÌM KIẾM XE ---")
        tim_bien_so = input("Nhập biển số xe cần tìm: ").strip().upper()
        while tim_bien_so == "":
            print("[ERR-02] Biển số không được để trống!")
            tim_bien_so = input("Nhập lại biển số xe cần tìm: ").strip().upper()
            
        tim_thay = False
        for xe in parking_list:
            if xe["plate"] == tim_bien_so:
                print("\n[Kết quả tìm thấy]")
                print("ID Xe:", xe["id"])
                print("Biển số:", xe["plate"])
                print("Loại xe:", xe["type"])
                print("Giờ vào bãi:", xe["entry_time"], "giờ")
                tim_thay = True
                break
                
        if tim_thay == False:
            print("[ERR-04] Không tìm thấy xe có biển số vừa nhập!")
            
    elif lua_chon == "4":
        print("\n--- TIẾN HÀNH CHECK-OUT ---")
        out_bien_so = input("Nhập biển số xe ra bãi: ").strip().upper()
        while out_bien_so == "":
            print("[ERR-02] Biển số không được để trống!")
            out_bien_so = input("Nhập lại biển số xe ra bãi: ").strip().upper()
            
        vi_tri = -1
        for i in range(len(parking_list)):
            if parking_list[i]["plate"] == out_bien_so:
                vi_tri = i
                break
                
        if vi_tri == -1:
            print("[ERR-04] Không tìm thấy xe cần check-out!")
        else:
            gio_vao = parking_list[vi_tri]["entry_time"]
            loai_xe = parking_list[vi_tri]["type"]
            
            str_gio_ra = input("Nhập giờ ra (0-23): ").strip()
            while not str_gio_ra.isdigit() or int(str_gio_ra) < 0 or int(str_gio_ra) > 23:
                print("[ERR-02] Giờ ra không hợp lệ! Phải là số nguyên từ 0 đến 23.")
                str_gio_ra = input("Nhập lại giờ ra (0-23): ").strip()
                
            gio_ra = int(str_gio_ra)
            
            while gio_ra < gio_vao:
                print("[ERR-05] Lỗi logic: Giờ ra (", gio_ra, ") không được nhỏ hơn giờ vào (", gio_vao, ")!", sep="")
                str_gio_ra = input("Nhập lại giờ ra hợp lệ (0-23): ").strip()
                while not str_gio_ra.isdigit() or int(str_gio_ra) < 0 or int(str_gio_ra) > 23:
                    print("[ERR-02] Giờ ra không hợp lệ!")
                    str_gio_ra = input("Nhập lại giờ ra (0-23): ").strip()
                gio_ra = int(str_gio_ra)
                
            so_gio_gui = gio_ra - gio_vao
            if so_gio_gui == 0:
                so_gio_gui = 1
                
            if loai_xe == "Xe may":
                don_gia = 5000
            else:
                don_gia = 20000
                
            tong_tien = so_gio_gui * don_gia
            
            print("\n--- HÓA ĐƠN THANH TOÁN ---")
            print("Mã ID xe:", parking_list[vi_tri]["id"])
            print("Biển số:", parking_list[vi_tri]["plate"])
            print("Loại xe:", loai_xe)
            print("Thời gian gửi:", gio_vao, "giờ ->", gio_ra, "giờ (Tổng:", so_gio_gui, "giờ)")
            print("Thành tiền phải trả:", tong_tien, "VND")
            
            parking_list.pop(vi_tri)
            print("Check-out thành công! Xe đã rời bãi.")
            
    elif lua_chon == "5":
        print("\nĐang đóng hệ thống... Tạm biệt!")
        break
        
    else:
        print("[ERR-01] Lựa chọn không hợp lệ! Vui lòng chỉ nhập số từ 1 đến 5.")