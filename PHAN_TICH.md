Phân tích và thiết kế Viettel Tower Access Log CLI

Mỗi lượt quẹt được lưu dưới dạng [mã thẻ, số phút tính từ 00:00]. Ví dụ, [VT1024, 485] biểu diễn lượt quẹt lúc 08:05. Nhật ký được xếp theo thời gian từ cũ đến mới. Khi khởi động, chương trình lấy bản sao của tám lượt mẫu từ 07:50 đến 13:30.

Chức năng 1 – Xem các lượt gần nhất

Người dùng nhập số lượt k. Chương trình in tối đa k lượt, mới nhất trước, theo mẫu i. HH:MM | mã thẻ, trong đó i là số thứ tự. Với k bằng 3, ba lượt được in theo thứ tự 13:30, 12:05 và 12:00. Khi k lớn hơn tổng số lượt, chương trình in toàn bộ. Nếu k không phải số nguyên dương, chương trình in Lỗi: Số lượt phải là số nguyên dương.

Chức năng 2 – Ghi lượt quẹt mới

Người dùng nhập mã thẻ và giờ quẹt. Chương trình bỏ khoảng trắng ở hai đầu, đổi mã thẻ thành chữ in hoa và chuyển giờ thành số phút. Khi giờ quẹt bằng hoặc muộn hơn lượt cuối, chương trình thêm lượt vào cuối nhật ký. Chẳng hạn, ghi VT5000 lúc 14:00 vào nhật ký mẫu cho kết quả Đã ghi lượt VT5000 lúc 14:00. Tổng 9 lượt.

Mã thẻ phải gồm VT và đúng bốn chữ số. Mã sai cho thông báo Lỗi: Mã thẻ phải gồm VT và 4 chữ số. Các giờ 7:05, 24:00, 08:60 và 08-30 đều cho thông báo Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59. Nếu lượt cuối là 14:00 và người dùng nhập 13:59, chương trình in Lỗi: Giờ quẹt không được sớm hơn lượt trước (14:00). Nhật ký giữ nguyên sau mỗi lỗi. Nhật ký rỗng chấp nhận lượt đầu tiên vào bất kỳ giờ hợp lệ nào.

Chức năng 3 – Tra cứu

Chọn 1 rồi nhập mã thẻ để đếm số lượt. Chương trình chấp nhận mã viết hoa hoặc viết thường. Với mã vt1024 trong nhật ký mẫu, chương trình in Thẻ VT1024 quẹt 3 lượt. Nếu mã hợp lệ nhưng vắng mặt, số lượt là 0. Mã sai định dạng cho thông báo Lỗi: Mã thẻ phải gồm VT và 4 chữ số.

Chọn 2 để tìm giờ đông nhất. Chương trình đếm số lượt trong từng giờ từ 00 đến 23 rồi chọn giờ có nhiều lượt nhất. Nếu nhiều giờ có cùng số lượt tối đa, chương trình lấy giờ sớm nhất. Với nhật ký mẫu, chương trình in Giờ đông nhất: 08:00-08:59 với 3 lượt. Nếu nhật ký rỗng, hàm trả (None, 0) và menu in Chưa có lượt quẹt nào.

Chức năng 4 – Đo hiệu năng

Người dùng chọn mục 4 ở menu chính. Chương trình tạo nhật ký giả lập với 20.000, 40.000 và 80.000 lượt, rồi dùng timeit đo thời gian trung bình của một lần đếm thẻ VT1000 và một lần tìm giờ đông nhất. Kết quả được in theo mili giây, kèm tỉ lệ so với cỡ dữ liệu liền trước. Việc tạo dữ liệu diễn ra trước khi bắt đầu tính giờ.

Chức năng 5 – Thoát

Người dùng chọn mục 5. Chương trình in Đã lưu nhật ký. Tạm biệt! rồi kết thúc.

Luồng chương trình

Khởi tạo nhật ký mẫu và hiển thị menu chính. Đọc lựa chọn, hỏi thêm dữ liệu nếu chức năng yêu cầu, gọi hàm nghiệp vụ rồi in kết quả. Khi nhận ValueError, menu in thông báo và quay lại menu chính. Mục tra cứu in Lựa chọn không hợp lệ. nếu nhập sai menu phụ. Menu chính in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. nếu nhập sai. Vòng lặp kết thúc khi người dùng chọn mục 5.

Thời gian và bộ nhớ

Xem k lượt gần nhất. Gọi n là số lượt hiện có và m = min(k, n). Truy cập trực tiếp từ cuối danh sách về trước mất O(m) thời gian. Danh sách kết quả chứa m tham chiếu, chiếm O(m) bộ nhớ. Ngoài kết quả, thao tác dùng O(1) bộ nhớ phụ. In các lượt cũng mất O(m) thời gian.

Ghi lượt mới. Kiểm tra mã và giờ có độ dài cố định, rồi so sánh trực tiếp với lượt cuối. Thêm vào cuối list mất O(1) thời gian trung bình theo chuỗi thao tác. Một lần thêm có thể mất O(n) nếu Python cần cấp phát lại vùng chứa. Hàm dùng O(1) bộ nhớ phụ ngoài vùng lưu trữ của nhật ký.

Đếm lượt theo thẻ. Duyệt hết n lượt và tăng một biến đếm khi mã trùng khớp. Thời gian là O(n) và bộ nhớ phụ là O(1).

Tìm giờ đông nhất. Duyệt n lượt để tăng bộ đếm tương ứng, rồi xét 24 bộ đếm theo thứ tự giờ tăng dần. Thời gian là O(n + 24), tương đương O(n). Danh sách bộ đếm luôn có 24 phần tử, nên bộ nhớ phụ là O(1).

Kết quả đo trên máy chạy bài

Phiên bản CPython 3.12.14 trên Windows. Chạy hàm benchmark bảy đợt. Trong mỗi đợt, timeit đo mười lần gọi cho từng thao tác và chia tổng thời gian cho mười. Bảng dùng trung vị của bảy đợt. Tỉ lệ được tính từ các số đo trước khi làm tròn.

n | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms)

20000 | 0,803 | 0,876

40000 | 1,579 (gấp 1,97 lần) | 1,862 (gấp 2,12 lần)

80000 | 3,057 (gấp 1,94 lần) | 3,651 (gấp 1,96 lần)

Khi n tăng gấp đôi, thời gian đếm lượt tăng khoảng 1,94 đến 1,97 lần, còn thời gian tìm giờ đông nhất tăng khoảng 1,96 đến 2,12 lần. Các tỉ lệ gần 2 phù hợp với độ phức tạp O(n) của hai thao tác. Trên 200.000 lượt, hai thao tác chạy nối tiếp mất trung bình 16,84 ms qua năm lần đo, dưới giới hạn 3 giây.

Một lần chạy có thể bị ảnh hưởng bởi tiến trình nền, cách hệ điều hành phân bổ thời gian CPU hoặc trạng thái bộ nhớ đệm. Lặp phép đo và lấy trung vị giúp giảm ảnh hưởng của những lần chạy chậm hoặc nhanh bất thường.
