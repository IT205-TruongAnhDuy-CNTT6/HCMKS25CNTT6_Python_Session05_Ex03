# Nhập số lượng phòng học
room_count = int(input("Nhập số lượng phòng học: "))

# Edge case: số lượng phòng không hợp lệ
if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")

else:
    # Duyệt từng phòng học
    for room_number in range(1, room_count + 1):
        print(f"\n===== PHÒNG HỌC {room_number} =====")

        # Nhập số hàng và số ghế
        row_count = int(input("Nhập số hàng ghế: "))
        seat_count = int(input("Nhập số ghế mỗi hàng: "))

        # Edge case: phòng quá lớn
        if row_count > 10 or seat_count > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        # Edge case: dữ liệu không hợp lệ
        if row_count <= 0 or seat_count <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

        # In sơ đồ phòng học
        print("\nSơ đồ chỗ ngồi:")
        for row in range(row_count):
            print("*" * seat_count)