# Chức năng 1:
n = int(input("Nhập số lượng hóa đơn trong ca: "))

max_invoice = None
min_invoice = None

# Chức năng 2: 
for i in range(1, n + 1):
    invoice = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))
 
    if i == 1:
        max_invoice = invoice
        min_invoice = invoice
    else:
        if invoice > max_invoice:
            max_invoice = invoice
        if invoice < min_invoice:
            min_invoice = invoice

print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print(f"Hóa đơn có giá trị cao nhất: {max_invoice} VND")
print(f"Hóa đơn có giá trị thấp nhất: {min_invoice} VND")