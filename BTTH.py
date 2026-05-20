check = "y"
while check != "n" : 
    a = int(input("Nhập số lượng nhân viên : "))
    print()
    for i in range(1,a+1):
        print(f"Nhân viên : {i}")
        name = (input("Tên nhân viên : "))
        count_date = int(input("Nhập số ngày đi làm : "))
        print()
        print("Thông tin nhân viên")
        print(f"Tên nhân viên : {name}")
        print(f"Số ngày đi làm : {count_date}")
        if count_date < 20 : 
            print("Cần cải thiện chuyên cần")
        else : 
            print("Nhân viên chuyên cần tốt")
    print()
    check = input(("Tiếp tục chương trình ? (y/n) : "))