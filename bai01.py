import logging


logging.basicConfig(
    filename="test_wallet.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def find_input(balance_input, name_input):
    for index, value in enumerate(balance_input):
        if name_input == value['name']:
            return index
    return -1


wallet_balance = 0

def update_price():
    global wallet_balance 

    while True:
        try:
            amount = int(input("Nhập số tiền cần nạp: "))

            if amount > 0:
                wallet_balance += amount
                logging.info(
                    f"Deposit successful: +{amount} VND. Current Balance: {wallet_balance}")
                print(f"Nạp thành công -> Số dư: {wallet_balance}")
                break
            else:
                print("Lỗi: Số tiền phải lớn hơn 0.")

        except ValueError:
            print("Lỗi: Vui lòng chỉ nhập số.")


def send_money():
    global wallet_balance  

    while True:
        try:
            phone_number = input("Nhập số điện thoại người dùng:  ")

            if len(phone_number) != 10 or not phone_number.isdigit():
                print("Số điện thoại không hợp lệ.")
                return

            money_need_send = int(input("Nhập số tiền cần chuyển: "))

            print(f"Chuyển tiền thành công tới số điện thoại {phone_number}.")
            print(f"Số tiền đã chuyển {money_need_send}")

            if money_need_send <= 0:
                print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
                logging.error(
                    f"InvalidAmountError: Attempted to process {money_need_send} VND.")
                break

            if wallet_balance < money_need_send:
                print("Giao dịch thất bại: Số dư của bạn không đủ.")
                logging.error(
                    f"InsufficientBalanceError: Attempted to transfer {money_need_send} VND with balance {wallet_balance} VND.")
                break

            if money_need_send >= 10000000:
                logging.warning(
                    f"High value transaction detected: {money_need_send} VND to {phone_number}"
                )

            wallet_balance = wallet_balance - money_need_send
            print(f"Số dư còn lại : {wallet_balance}")
            logging.info(
                f"Transfer successful: -{money_need_send} VND to {phone_number}. Current Balance: {wallet_balance}")
            break

        except ValueError:
            print("Phải nhập số thay vì chữ")


def read_logging():
    try:
        with open("test_wallet.log", "r", encoding="utf-8") as file:
            data = file.readlines()

        if len(data) == 0:
            print("Chưa có lịch sử giao dịch nào trong hệ thống.")
            return

        last_logs = data[-5:]

        for index, value in enumerate(last_logs, start=1):
            print(f"{index}. {value.strip()}")

    except FileNotFoundError:
        print("Chưa có lịch sử giao dịch nào trong hệ thống.")


def check_wallet():
    global wallet_balance 

    print(f"Số dư hiện tại: {wallet_balance:,} VNĐ ")
    logging.info(f"Balance checked. Current Balance: {wallet_balance}")


choice = 0


def main():
    while True:
        print('''
        "========== VÍ MOMO GIẢ LẬP =========="
        "1. Nạp tiền vào ví"
        "2. Chuyển tiền"
        "3. Xem lịch sử hệ thống"
        "4. Xem số dư tài khoản"
        "5. Thoát chương trình"
        "====================================="
        "Chọn chức năng (1-5): "
''')

        choice = input("Chọn chức năng (1-5): ")

        match choice:
            case '1':
                print("")
                print("--- NẠP TIỀN VÀO VÍ ---")
                update_price()
            case '2':
                print("")
                print("--- CHUYỂN TIỀN ---")
                send_money()
            case '3':
                print("")
                print("--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---")
                read_logging()
            case '4':
                print("")
                print(" --- SỐ DƯ VÍ MOMO --- ")
                check_wallet()
            case '5':
                print("")
                print("Thoát")
                break


main()