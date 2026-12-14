# Nhật ký thay đổi

## 2.9.0 - 2026-12-14

Xem ai đang kết nối tới máy chủ của bạn.

- New: Bản đồ thiết bị: khi đang chia sẻ, màn hình máy chủ hiển thị radar kiểu AirDrop với thiết bị của bạn ở giữa và mọi thiết bị đã kết nối xung quanh, kèm tên, biểu tượng nền tảng và huy hiệu mã hóa. Thiết bị im lặng sẽ mờ dần, thiết bị ngắt kết nối sẽ rời khỏi bản đồ. Chạm vào một thiết bị để xem nền tảng, địa chỉ, trạng thái mã hóa, thời điểm kết nối và lần hoạt động gần nhất; có thể chuyển qua lại giữa bản đồ và nhật ký bất cứ lúc nào.
- New: Tên thiết bị: chọn tên mà các thiết bị khác nhìn thấy trong Cài đặt. Mặc định là tên của chính thiết bị.
- Improved: Thiết bị chạy phiên bản Netshare cũ vẫn hiện trên bản đồ theo địa chỉ; cập nhật cả hai bên để thấy tên và nền tảng.

## 2.8.0 - 2026-12-08

Chia sẻ Wi-Fi và Netshare với 9 ngôn ngữ.

- New: Chia sẻ Wi-Fi (Premium): hiển thị mã QR Wi-Fi tiêu chuẩn để điện thoại khác tham gia mạng chỉ với một lần quét. Tên mạng được điền sẵn, mật khẩu chỉ cần nhập một lần và có thể lưu an toàn trên thiết bị này. Miễn phí trên máy tính, nơi không bán Premium.
- New: Netshare giờ hỗ trợ 9 ngôn ngữ: tiếng Anh, Thổ Nhĩ Kỳ, Ả Rập, Indonesia, Hàn, Nga, Đức, Bồ Đào Nha (Brazil) và tiếng Việt. Ứng dụng theo ngôn ngữ hệ thống, bạn cũng có thể chọn ngôn ngữ trong Cài đặt. Hỗ trợ bố cục viết từ phải sang trái.
- Improved: Thanh ứng dụng vừa với màn hình hẹp: trạng thái kết nối được rút gọn thay vì tràn, còn Premium, Chia sẻ Wi-Fi và Cài đặt được gom vào một menu trên màn hình nhỏ.
- Improved: Quyền riêng tư: đã gỡ bỏ công cụ phân tích và ghi lại phiên của bên thứ ba; báo cáo lỗi không còn kèm tên thiết bị hay địa chỉ LAN.
- Fixed: Đã sửa lỗi bố cục ở phần đầu danh sách tệp.

## 2.6.1 - 2026-11-18

Sửa lỗi điều hướng, kết nối và phạm vi thiết bị được hỗ trợ.

- Fixed: Cử chỉ vuốt để quay lại (iOS) và quay lại dự đoán (Android) đã hoạt động trở lại trên mọi màn hình.
- Improved: Màn hình mua Premium giờ mở dưới dạng bảng dưới cùng, bạn có thể vuốt xuống để đóng.
- Fixed: Nội dung không còn bị thanh điều hướng hệ thống của Android che khuất.
- Fixed: Màn hình kết nối giờ tự điền sẵn mạng con (subnet) dựa trên địa chỉ IP LAN của thiết bị, đồng thời bỏ qua các địa chỉ VPN, dữ liệu di động và Wi-Fi Direct.
- Fixed: Netshare giờ đã có trên Google Play cho các thiết bị không có phần cứng Wi-Fi.

## 2.6.0 - 2026-11-17

Mã hóa đầu cuối cho mọi lượt truyền.

- New: Mã hóa đầu cuối: toàn bộ lưu lượng giữa máy khách và máy chủ được truyền qua kênh X25519 + ChaCha20-Poly1305.
- New: Xác minh thiết bị bạn kết nối tới: mã QR chứa dấu vân tay khóa của máy chủ, còn kết nối thủ công được xác nhận bằng mã gồm 6 chữ số.
- New: Chỉ báo trạng thái mã hóa, kèm cảnh báo rõ ràng khi kết nối phải chuyển về HTTP không mã hóa để tương thích với thiết bị dùng phiên bản cũ.
- New: Mua Premium để xóa quảng cáo.
- New: Mục Giới thiệu trong Cài đặt, kèm liên kết đến nhật ký thay đổi này.
- Improved: Chia sẻ bảng nhớ tạm giờ dùng long-polling thay vì truy vấn mỗi 1,5 giây, giúp đồng bộ nhanh hơn và giảm lưu lượng mạng không cần thiết.

## 2.5.1 - 2026-10-24

Địa chỉ gần đây và các bản sửa lỗi theo nền tảng.

- New: Địa chỉ đã kết nối gần đây: thêm, dùng lại và xóa các máy chủ bạn từng kết nối.
- Improved: Phiên bản macOS tối thiểu được nâng lên 12.0.
- Fixed: Ứng dụng không còn bị đóng đột ngột trên iOS 27.
- Fixed: Khắc phục sự cố của dịch vụ tải xuống và giao diện trên macOS.
- Fixed: Nút bảng nhớ tạm không còn bị lệch.

## 2.4.5 - 2026-08-26

Chia sẻ bảng nhớ tạm và tải xuống trực tiếp cho macOS.

- New: Chia sẻ bảng nhớ tạm giữa các thiết bị, kể cả liên kết có thể mở trực tiếp.
- New: Tải xuống tệp DMG trực tiếp cho macOS, bên cạnh Mac App Store.
- Improved: Xử lý tốt hơn khi chọn các tệp rất lớn.
- Improved: Tiến trình tải lên giờ được đồng bộ giữa máy chủ và máy khách.
- Fixed: Máy khách iOS giờ đã nhận được nội dung bảng nhớ tạm từ máy chủ.
- Fixed: Khắc phục lỗi ký và xác thực (notarization) tệp DMG cho macOS.

## 2.4.3 - 2026-08-07

Tiếp tục tải xuống khi bị gián đoạn và xử lý tên tệp ổn định hơn.

- New: Tiếp tục tải xuống dang dở nhờ yêu cầu HTTP Range.
- Fixed: Tệp có tên và URL được mã hóa phần trăm (percent-encoding) giờ được tải xuống chính xác.

## 2.4.0 - 2026-07-19

Truyền tệp nhanh hơn, bảo vệ bằng mã PIN và kết nối thông minh hơn.

- New: Hủy và thử lại khi tải lên; máy chủ hiển thị trạng thái của các tệp đang được gửi đến.
- New: Xác thực bằng mã PIN.
- New: Tự động phát hiện địa chỉ IP, và dùng địa chỉ đã lưu gần nhất nếu không phát hiện được.
- Improved: Tốc độ truyền tệp được cải thiện đáng kể.

## 2.3.3 - 2026-05-26

Truy cập bộ nhớ trên Android và hoàn thiện bản máy tính.

- Improved: Chế độ máy chủ trên Android giờ sử dụng Storage Access Framework.
- Improved: Máy chủ chỉ hiển thị hộp thoại mới nhất khi mở tệp văn bản.
- Fixed: Cách xử lý quyền truy cập ảnh và video đã được điều chỉnh cho phù hợp với chính sách của Google Play.

## 2.3.0 - 2026-03-14

Trình tải xuống mới, tiến trình tải lên và quyền truy cập trên macOS.

- New: Hiển thị phần trăm tiến trình tải lên.
- Improved: Biểu tượng ứng dụng mới.
- Improved: Chuyển sang dùng file_saver_ffi để lưu tệp trên cả máy khách và máy chủ.
- Improved: Kiểm tra quyền truy cập trên macOS kèm hộp thoại hướng dẫn.
- Fixed: Bộ chọn tệp trên iOS giờ lọc đúng theo loại tệp.

## 2.2.0 - 2026-01-17

Gửi văn bản giữa các thiết bị.

- New: Gửi văn bản giữa các thiết bị, có hỗ trợ sao chép nội dung văn bản trên máy chủ.
- New: Hỗ trợ khay hệ thống trên máy tính.
- Improved: Tương thích với Flutter 3.38; cấu hình Gradle cho Android đã chuyển sang Kotlin DSL.
- Fixed: Lớp phủ mã QR không còn bị cắt ở cạnh phải.

## 2.1.0 - 2023-08-12

Phát hành trên iOS và giao diện Flutter 3.10.

- New: Phát hành phiên bản iOS.
- New: Giao diện Flutter 3.10: thanh kéo cho bảng dưới cùng ở danh sách tệp và ô tìm kiếm mới (search anchor).
- Fixed: Tệp có khoảng trắng trong tên giờ được tải xuống bình thường trên iOS.
- Fixed: Trạng thái tải xuống giờ được cập nhật đúng trên iOS.
- Fixed: Có thể chọn tệp đa phương tiện ở chế độ máy khách trên iOS.
- Fixed: Ứng dụng không còn bị đóng đột ngột khi chia sẻ tệp ở chế độ máy chủ trên iOS.

## 2.0.0

Windows và Linux, chế độ máy khách và máy chủ.

- New: Phát hành cho Windows và Linux.
- New: Chuyển đổi giữa chế độ Máy khách và Máy chủ.
- New: Kết nối bằng cách quét mã QR.
- New: Kéo và thả tệp trên màn hình tải lên.
- New: Biểu tượng theo loại tệp, trạng thái tệp và thời gian hoạt động của máy chủ.
- Fixed: Khắc phục URL tệp bị sai, trạng thái lỗi khi chuyển sang chế độ Máy khách và lỗi tràn giao diện khi thay đổi kích thước cửa sổ trên máy tính.
