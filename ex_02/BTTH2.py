atm_vault_balance = 50000000
user_account_balance = 10000000

# CHỨC NĂNG 1: XEM SỐ DƯ TÀI KHOẢN 
def display_balances():
    print("\n--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")

# CHỨC NĂNG 2: NẠP TIỀN VÀO TÀI KHOẢN 
def deposit_money(amount):
    global atm_vault_balance, user_account_balance

    atm_vault_balance += amount
    user_account_balance += amount

    print(f"Số dư tài khoản mới nhất: {user_account_balance:,} VND")
    return True

# CHỨC NĂNG 3: KIỂM TRA LUẬT RÚT TIỀN 
def check_withdrawal_rules(amount):
    fee = 1100
    total_deduction = amount + fee

    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
    elif total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    else:
        return "OK"

# CHỨC NĂNG 3 : THỰC THI RÚT TIỀN & CẬP NHẬT BIẾN GLOBAL 
def execute_withdrawal(total_deduction, amount_to_dispense):
    global atm_vault_balance, user_account_balance
    
    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense
    
    print(f"Phí giao dịch: 1,100 VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")


def main():
    while True:
        print("\n========== TECHSTORE ATM MANAGEMENT SYSTEM ==========")
        print("1. Xem số dư tài khoản")
        print("2. Nạp tiền vào tài khoản")
        print("3. Rút tiền mặt")
        print("4. Thoát chương trình")
        print("=====================================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        match choice:
            case "1":
                display_balances()
                
            case "2":
                print("\n--- NẠP TIỀN ---")
                while True:
                    amount_input = input("Nhập số tiền muốn nạp: ").strip()
                    if not amount_input.isdigit():
                        print("Lỗi: Số tiền nạp phải là một số nguyên dương!")
                        continue
                        
                    amount = int(amount_input)
                    if amount <= 0:
                        print("Lỗi: Số tiền nạp phải lớn hơn 0!")
                        continue
                    break
                
                deposit_money(amount)
                
            case "3":
                print("\n--- RÚT TIỀN ---")
                while True:
                    amount_input = input("Nhập số tiền cần rút: ").strip()
                    if not amount_input.isdigit():
                        print("Lỗi: Số tiền rút phải là một số nguyên dương!")
                        continue
                        
                    amount = int(amount_input)
                    if amount <= 0:
                        print("Lỗi: Số tiền rút phải lớn hơn 0!")
                        continue
                    break
                
                print("Giao dịch đang xử lý...")

                status = check_withdrawal_rules(amount)
                
                if status == "ATM_OUT_OF_CASH":
                    print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
                elif status == "INSUFFICIENT_FUNDS":
                    print("Giao dịch thất bại: Số dư tài khoản không đủ để thực hiện.")
                elif status == "OK":
                    fee = 1100
                    total_deduction = amount + fee
                    execute_withdrawal(total_deduction, amount)
                 
            case "4":
                print("Cảm ơn bạn đã sử dụng dịch vụ ATM. Hẹn gặp lại!")
                break 
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 4.")
main()