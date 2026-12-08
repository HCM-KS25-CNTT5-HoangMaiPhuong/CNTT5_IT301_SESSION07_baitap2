"""Chương trình menu dòng lệnh sơ đồ ghế CGV. Chạy: python main.py"""
from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    hall = make_sample_hall()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("Chúc quý khách xem phim vui vẻ!")
            break

        if choice == "1":
            # Chức năng 1: Hiển thị sơ đồ ghế và số ghế còn trống
            print(render(hall))
            free_seats, total_seats = free_count(hall)
            print(f"Còn trống {free_seats}/{total_seats} ghế")

        elif choice == "2":
            # Chức năng 2: Đặt ghế theo tên ghế người dùng nhập
            seat_input = input("Ghế (ví dụ C5): ")
            try:
                seat_name = book(hall, seat_input)
                print(f"Đã đặt ghế {seat_name}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            # Chức năng 3: Hủy đặt ghế theo tên ghế người dùng nhập
            seat_input = input("Ghế (ví dụ C5): ")
            try:
                seat_name = cancel(hall, seat_input)
                print(f"Đã hủy ghế {seat_name}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            # Chức năng 4: Tìm k ghế trống liền nhau (k nguyên trong đoạn 1..10)
            raw_group_size = input("Số người: ").strip()
            try:
                group_size = int(raw_group_size)
                if not (1 <= group_size <= 10):
                    raise ValueError
            except ValueError:
                print("Lỗi: Số người phải là số nguyên từ 1 đến 10")
            else:
                block = find_block(hall, group_size)
                if block is None:
                    print("Không còn đủ ghế liền nhau.")
                else:
                    start_seat, end_seat = block
                    print(f"Gợi ý: {start_seat} đến {end_seat}")

        elif choice == "5":
            # Chức năng 5: Thoát chương trình
            print("Chúc quý khách xem phim vui vẻ!")
            break

        else:
            # Bẫy 5: Lựa chọn menu không nằm trong 1..5
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
