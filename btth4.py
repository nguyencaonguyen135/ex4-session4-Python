# Quy tắc 1 (Giới hạn lượt chơi): Mỗi khách hàng chỉ có tối đa 5 lần cơ hội để đưa ra dự đoán của mình.
# Quy tắc 2 (Gợi ý thông minh): Sau mỗi lần khách hàng nhập một số và đoán sai, máy tính phải thông báo cho 
# khách hàng biết số họ vừa nhập đang lớn hơn hay nhỏ hơn mã số may mắn của hệ thống để họ có cơ sở điều chỉnh ở lần đoán tiếp theo.
# Quy tắc 3 (Điểm dừng trò chơi): Trò chơi phải kết thúc lập tức ngay khi xảy ra một trong hai trường hợp:
# hoặc khách hàng đã đoán chính xác mã số, hoặc khách hàng đã sử dụng hết cả 5 lượt đoán của mình.
# Quy tắc 4 (Thông báo kết quả): Khi trò chơi kết thúc, hệ thống dựa vào kết quả đoán của khách để đưa ra lời chào phù hợp: 
# Hoặc chúc mừng họ trúng thưởng quà đặc biệt, hoặc thông báo họ đã hết lượt và chúc may mắn lần sau.

max_attempts = 5
lucky_number = 73
print("------------ TRÒ CHƠI ĐOÁN SỐ MAY MẮN ------------")
print("Chào mừng bạn đến với trò chơi đoán số may mắn!")
print("-" * 50)
while max_attempts > 0:
    input_number = int(input("Nhập một số từ 1 đến 100: "))
    print(f"Số lượt đoán còn lại: {max_attempts}")
    if input_number == lucky_number:
        print("Chúc mừng bạn đã trúng thưởng")
        break
    elif input_number > lucky_number:
        print("Gợi ý: Số của bạn lớn hơn số may mắn")
        print()
    else:
        print("Gợi ý: Số của bạn nhỏ hơn số may mắn")
        print()
        max_attempts -= 1
        if max_attempts == 0:
            print("Bạn đã hết lượt đoán. Chúc may mắn lần sau!")   
        