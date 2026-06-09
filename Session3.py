# # Phân tích hệ thống 
# # Bắt đầu đặt vé -> Người dùng nhập : số lượng (int),hạng vé (int)
# # Gọi hàm Gọi hàm: calculate_ticket_cost(quantity, ticket_type)
#       
# Nếu ticket_type == 1: price = BASE_PRICE
#Nếu ticket_type == 2: price = BASE_PRICE * 1.5
#        
#        
# Tính toán: subtotal = price * quantity
# Tính toán: total_fee = subtotal * 0.05
# Tính toán: total_payment = subtotal + total_fee
#      
#      
# [RETURN] total_payment ──(Trả giá trị về luồng chính) [Biến tạm: cost]
#                                                             
#                                                         
#  Gọi hàm: process_booking(quantity, cost)
#              
# Kiểm tra: quantity <= available_seats?
#  SAI: In lỗi "Overbooking" -> Kết thúc
#  ĐÚNG: Tiếp tục
#                                                            
# Cập nhật dữ liệu TOÀN CỤC (global):
#   available_seats -= quantity
# flight_revenue += cost
#                                                           
# [ĐẶT VÉ THÀNH CÔNG]


MAX_SEATS = 50
available_seats = 50 
flight_revenue = 0.0
BASE_PRICE = 2000.0


def calculate_ticket_cost(quantity: int, ticket_type: int) -> float:
    """Tính toán chi tiết chi phí đặt vé bao gồm giá gốc theo hạng và phí dịch vụ.

    Args:
        quantity (int): Số lượng vé muốn đặt (phải lớn hơn 0).
        ticket_type (int): Hạng vé (1 cho Economy, 2 cho Business).

    Returns:
        float: Tổng số tiền khách hàng phải thanh toán (đã bao gồm 5% phí).
    """ 
    if ticket_type == 1:
        seat_price = BASE_PRICE
        type_name = "Economy"
    else:
        seat_price = BASE_PRICE * 1.5
        type_name = "Business"
    
    subtotal = seat_price * quantity 
    service_fee = subtotal * 0.05 
    total_payment = subtotal + service_fee 
    
    print("\n-> Xác nhận đặt chỗ:")
    print(f"   Số lượng: {quantity} | Hạng: {type_name}") 
    print(f"   Tạm tính: ${subtotal:.1f}") 
    print(f"   Phí dịch vụ (5%): ${service_fee:.1f}")
    print(f"   Tổng thanh toán: ${total_payment:.1f}") # Đã thêm dòng hiển thị tổng tiền
    
    return total_payment 

def process_booking(quantity: int, total_cost: float) -> None:
    """Xử lý logic trừ ghế trống và cộng doanh thu vào hệ thống nếu đủ chỗ.""" 
    global available_seats, flight_revenue 
    
    if quantity > available_seats:
        print(f"Đặt vé thất bại! Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")  
        return 
        
    available_seats -= quantity
    flight_revenue += total_cost
    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}") 

def process_refund(quantity: int) -> float:
    """Xử lý hoàn vé: kiểm tra tính hợp lệ, cập nhật số ghế, doanh thu và trả về số tiền hoàn."""    
    global available_seats, flight_revenue
    
    if available_seats + quantity > MAX_SEATS:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return 0.0
        
    refund_amount = quantity * (BASE_PRICE * 0.8)
    available_seats += quantity
    flight_revenue -= refund_amount 
    return refund_amount 

def display_flight_status() -> None:
    """
    In ra báo cáo tình trạng chuyến bay hiện tại bao gồm:
    - Sức chứa tối đa 
    - Số ghế đã đặt
    - Số ghế trống hiện tại 
    - Tổng doanh thu thực tế 
    """    
    booked_seats = MAX_SEATS - available_seats # Đã sửa lỗi chính tả 'bookeed_seats'
    print("--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_SEATS}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")

# ==============================================================================
# HÀM ĐIỀU KHIỂN CHÍNH (MAIN LOOP)
# ==============================================================================

def main():
    while True:
        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        if choice == "1":
            print("\n--- ĐẶT VÉ MÁY BAY ---")
            
            # Bẫy 3: Kiểm tra dữ liệu rác cho số lượng vé
            try:
                quantity = int(input("Nhập số lượng vé: "))
                if quantity <= 0:
                    print("Lỗi: Số lượng vé phải lớn hơn 0.")
                    continue
            except ValueError:
                print("Lỗi: Định dạng nhập vào phải là số nguyên.")
                continue
                
            # Bẫy 3: Kiểm tra dữ liệu rác cho hạng vé
            try:
                ticket_type = int(input("Chọn hạng vé (1: Economy, 2: Business): "))
                if ticket_type not in [1, 2]:
                    print("Lỗi: Hạng vé không hợp lệ (Chỉ chọn 1 hoặc 2).")
                    continue
            except ValueError:
                print("Lỗi: Vui lòng nhập số 1 hoặc 2.")
                continue
            
            # Luồng xử lý gọi hàm liên tiếp (Đã đồng bộ đúng tên hàm)
            total_cost = calculate_ticket_cost(quantity, ticket_type)
            process_booking(quantity, total_cost)
            
        elif choice == "2":
            print("\n--- HỦY VÉ & HOÀN TIỀN ---")
            
            # Bẫy 3: Kiểm tra dữ liệu rác cho số lượng vé hủy
            try:
                quantity = int(input("Nhập số lượng vé muốn hủy: "))
                if quantity <= 0:
                    print("Lỗi: Số lượng vé hủy phải lớn hơn 0.")
                    continue
            except ValueError:
                print("Lỗi: Định dạng nhập vào phải là số nguyên.")
                continue
                
            # Gọi hàm xử lý hoàn tiền
            refund_money = process_refund(quantity)
            if refund_money > 0.0:
                print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_money:.1f} (80% giá cơ bản).")
                print(f"Ghế trống hiện tại: {available_seats}")
                
        elif choice == "3":
            print("\n")
            display_flight_status()
            
        elif choice == "4":
            print("\nCảm ơn bạn đã sử dụng SkyBooking System. Hệ thống đang đóng...")
            break
        else:
            print("Lỗi: Chức năng không hợp lệ, vui lòng chọn từ 1 đến 4.")

if __name__ == "__main__":
    main()