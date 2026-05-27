bill_quantity = int(input ("Nhập số lượng hoa đơn trong ca: "))
max = int(0)
min = int('inf') #inf la gia tri vo cung 


if bill_quantity < 0:
    print("Tổng số tiền hóa đơn không hợp lệ!")
else:
    for i in range(1, bill_quantity+1, 1):
        bill_price = int(input(f"Nhập giá trị hóa đơn thứ{i}: "))

        if bill_price > max:
            max = bill_price
        if bill_price < min:
            min = bill_price

print("---KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE---")
print("Hóa đơn có giá trị cao nhất: ", max, "VND")
print("Hóa đơn có giá trị thấp nhất: ", min, "VND")