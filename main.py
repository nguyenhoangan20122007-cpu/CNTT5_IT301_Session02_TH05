from quet_the import make_logs, to_text, latest, add_swipe, count_card, busiest_hour, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def latest_menu(logs):
    try:
        count = int(input("Số lượt cần xem: "))
        if count <= 0:
            raise ValueError
    except ValueError:
        print("Lỗi: Số lượt phải là số nguyên dương")
        return
    for position, (card, minute) in enumerate(latest(logs, count), start=1):
        print(f"{position}. {to_text(minute)} | {card}")


def add_menu(logs):
    card = input("Mã thẻ: ")
    time_text = input("Giờ quẹt (HH:MM): ")
    try:
        saved_card, minute = add_swipe(logs, card, time_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã ghi lượt {saved_card} lúc {to_text(minute)}. Tổng {len(logs)} lượt.")


def search_menu(logs):
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    choice = input("Chọn tra cứu: ").strip()
    if choice == "1":
        card = input("Mã thẻ: ")
        try:
            count = count_card(logs, card)
        except ValueError as error:
            print(f"Lỗi: {error}")
            return
        print(f"Thẻ {card.strip().upper()} quẹt {count} lượt.")
    elif choice == "2":
        hour, count = busiest_hour(logs)
        if hour is None:
            print("Chưa có lượt quẹt nào.")
        else:
            print(f"Giờ đông nhất: {hour:02d}:00-{hour:02d}:59 với {count} lượt.")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")
    previous = None
    for size, count_ms, busiest_ms in benchmark(SIZES):
        count_text = f"{count_ms:.2f}"
        busiest_text = f"{busiest_ms:.2f}"
        if previous is not None:
            previous_count_ms, previous_busiest_ms = previous
            count_text += f" (x{count_ms / previous_count_ms:.1f})"
            busiest_text += f" (x{busiest_ms / previous_busiest_ms:.1f})"
        print(f"{size} | {count_text} | {busiest_text}")
        previous = count_ms, busiest_ms


def main():
    logs = make_logs()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            latest_menu(logs)
        elif choice == "2":
            add_menu(logs)
        elif choice == "3":
            search_menu(logs)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
