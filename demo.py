def outer():
    x = 10 
    def inner():
        print(f"Đang in giá trị x: {x}")
    
    # KHÁC BIỆT Ở ĐÂY: Trả về tên hàm, KHÔNG có dấu ngoặc ()
    return inner 

# Khi gọi outer(), nó KHÔNG chạy inner ngay
# Nó trả về "cái hàm inner" cho biến my_func nắm giữ
my_func = outer()

# Bây giờ outer() đã chạy xong và kết thúc rồi nhé!
print("Hàm outer đã kết thúc.")

# Lúc này ta mới gọi my_func (thực chất là inner)
my_func()