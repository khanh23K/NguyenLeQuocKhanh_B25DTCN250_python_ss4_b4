print("Chào bạn đến với trò chơi đoán số chính xác")
so_dung = 48
for i in range(1,6):
    nguoi_dung = int(input(f"lượt đoán {i} Nhập số của bạn : "))
    if nguoi_dung > so_dung:
        print("Gợi ý: Số của bạn lớn hơn số may mắn")
    elif nguoi_dung < so_dung:
        print("Gợi ý: Số của bạn nhở hơn số may mắn")
    elif nguoi_dung == so_dung:
        print("Chúc mừng bạn đã đoán chính xác sô may mắn!!!")
        break
    if i == 5:
        print("Chức bạn may mắn lần sau")
        break
    
print("--- TRÒ CHƠI KẾT THÚC ---")