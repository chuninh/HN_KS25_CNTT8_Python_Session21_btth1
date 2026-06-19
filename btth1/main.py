import logging

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

import logging

from wallet import deposit
from wallet import transfer
from wallet import get_balance

from exceptions import InvalidAmountError
from exceptions import InsufficientBalanceError


def display_menu():
    """
    Display menu.
    """
    print("\n========== VI MOMO GIA LAP ==========")
    print("1. Nap tien vao vi")
    print("2. Chuyen tien")
    print("3. Xem so du hien tai")
    print("4. Thoat")
    print("====================================")


def deposit_money():
    """
    Handle deposit.
    """
    print("\n--- NAP TIEN VAO VI ---")

    while True:
        try:
            amount = int(input("Nhap so tien can nap: "))

            deposit(amount)

            print(
                f"\nNap tien thanh cong: "
                f"+{amount:,} VND")

            print(
                f"So du hien tai: "
                f"{get_balance():,} VND")

            break

        except ValueError:
            logging.error(
                "ValueError: Invalid numeric input "
                "for deposit."
            )

            print(
                "Loi: Vui long nhap so tien hop le."
            )

        except InvalidAmountError:
            print(
                "Loi: So tien giao dich phai lon hon 0."
            )


def Transfer_money():
    phone_number=input("moi ban nhap so dien thoai nguoi nhan :")

    if len(phone_number) == 10 and phone_number.isdigit:
        print("so dien thoai hop le")
    else:
        print("so dien thoai ko hop le")
        return

    try:
        amount = int(input("moi ban nhap so tien muon chuyen"))

        transfer(phone_number,amount)
        print(
            f"\nChuyen tien thanh cong toi "
            f"{phone_number}")

        print(
            f"So tien da chuyen: "
            f"{amount:,} VND")

        print(
            f"So du con lai: "
            f"{get_balance():,} VND")



    except ValueError:
        logging.error(
            "ValueError: Invalid numeric input "
            "for transfer.")

        print("Loi: Vui long nhap so tien hop le.")


    except InvalidAmountError:
        print("Loi: So tien giao dich phai lon hon 0.")

    except InsufficientBalanceError:
        print(
            "\nGiao dich that bai: "
            "So du cua ban khong du.")

        print(
            f"So du hien tai: "
            f"{get_balance():,} VND")
        

def show_balance():
    """
    Display balance.
    """
    print("\n--- SO DU VI MOMO ---")

    print(
        f"So du hien tai: "
        f"{get_balance():,} VND"
    )

def main():
    """
    Main function.
    """
    while True:
        display_menu()

        choice = input(
            "Chon chuc nang (1-4): "
        )

        if choice == "1":
            deposit_money()

        elif choice == "2":
            Transfer_money()

        elif choice == "3":
            show_balance()

        elif choice == "4":
            logging.info("System shutdown")

            print("Cam on ban da su dung dich vu")

            break

        else:
            print("Lua chon khong hop le.")


main()