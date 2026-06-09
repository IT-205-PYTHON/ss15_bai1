def main():

    inventory_stock = 100
    total_revenue = 0.0 


    def add_stock(amount):
        """
        Thêm vào kho hàng

        Args:
            amount (int): Số lượng sản phẩm muốn nhập (phải > 0 )
        
        """
        global inventory_stock          
        inventory_stock += amount       
        print(f"Đã nhập thành công {amount} sản phẩm.")
        print(f"Tồn kho hiện tại: {inventory_stock}")
        
    def process_sale(quantity):
        """
        Kiểm tra kho có đủ hàng để thực hiện giao dịch bán hay không.

        Args:
            quantity (int): Số lượng sản phẩm khách muốn mua.

        Returns:
            bool: True nếu kho đủ hàng, False nếu không đủ.
        """
        if quantity > inventory_stock:
            print("Không đủ số lượng để bán!!")
            return False
        return True


    def calculate_final_price(quantity, price):
        """
        Tính toán hóa đơn, cập nhật tồn kho và doanh thu.

        Args:
            quantity (int): Số lượng sản phẩm mua.
            price (float): Đơn giá của một sản phẩm.

        Returns:
            tuple: Gồm 4 giá trị theo thứ tự:
                - total_temp_price (float): Tổng tiền tạm tính trước giảm giá.
                - vat (float): Tiền thuế VAT (8%) tính trên giá sau giảm.
                - discount (float): Số tiền được giảm (0 nếu tạm tính < $1000).
                - final_total (float): Tổng tiền cuối cùng khách phải trả.
        """
        discount = 0
        total_temp_price = quantity * price
        if total_temp_price >= 1000:
            discount = total_temp_price * 0.1

        vat = (total_temp_price - discount) * 0.08
        final_total = (total_temp_price - discount) + vat
        global inventory_stock
        inventory_stock -= quantity

        global total_revenue
        total_revenue += final_total
        return total_temp_price, vat, discount, final_total


    def print_report():
        """
        In báo cáo tổng quan tình trạng kinh doanh hiện tại.
        Đọc trực tiếp 2 biến toàn cục inventory_stock và total_revenue.

        Args:
            Không có.

        Returns:
            None.
        """
        print(f"Tồn kho hiện tại: {inventory_stock}")
        print(f"Tổng doanh thu: {total_revenue}")



    while True:
        print("""
    ========== TECHSTORE MANAGEMENT SYSTEM ==========
    1. Nhập thêm hàng vào kho
    2. Bán hàng (Tính toán hóa đơn)
    3. Xem báo cáo tổng quan
    4. Thoát chương trình
    =================================================
        """)
        select = input("Chọn chức năng (1-4):")
        match select:
            case '1':
                while True:
                    try:
                        amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))
                    except ValueError:
                        print("Vui lòng chỉ nhập số nguyên dương !!!")
                        continue
                    if amount < 0 :
                        print("Vui lòng nhập số lượng lớn hơn 0 ")
                        continue
                    break
                add_stock(amount)
                    

            case '2':
                    print("--- BÁN HÀNG ---")
                    while True:
                        
                        try :
                            quantity = int(input("Nhập số lượng mua: "))
                        except ValueError:
                            print("Vui lòng nhập vào số nguyên !!")
                            continue
                        if quantity < 0 :
                            print("Vui lòng nhập vào số lượng lớn hơn 0 ")
                            continue
                        break
                    while True:
                        try:
                            price = float(input("Nhập đơn giá ($):"))
                        except ValueError:
                            print("LỖI: Vui lòng nhập số nguyên , hãy nhập lại !! ")
                            continue
                        if price < 0 :
                            print("LỖI: Vui lòng nhập số nguyên lớn hơn 0 , hãy nhập lại !! ")
                            continue
                        break
                    if not process_sale(quantity) :
                        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
                    else: 
                        print("-> Hoá đơn chi tiết :")
                        print(f"Số lượng : {quantity} | Đơn giá: ${price}")
                        temp_price , vat ,discount, final_price = calculate_final_price(quantity , price)

                        print(f"Tạm tính : ${temp_price}")
                        if temp_price >= 1000 :
                            print(f"Giảm giá (10%): ${discount}" )
                        else :
                            print("Giảm giá (0%): $0")
                        print(f"Thuế VAT (8%): {vat}")
                        print(f"Tổng thanh toán: {final_price}")
                        print("Đã bán thành công !")
            case '3':
                print_report()    
            case '4':
                print("Cảm ơn bạn đã sử dụng chương trình !!")
                break
            case _:  
                print("Bạn đã nhập sai , vui lòng nhập lại !")
                continue  

if __name__ == "__main__" :
    main()
