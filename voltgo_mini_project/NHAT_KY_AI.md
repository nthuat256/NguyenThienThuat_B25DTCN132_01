# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | ChatGPT | Chưa tạo link chia sẻ; cần mở cuộc trò chuyện và chọn Chia sẻ để tạo link trước khi nộp | Hỗ trợ hoàn thiện Phần 2, kiểm tra trường hợp biên, viết kiểm thử và tài liệu |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[{"kwh": 10}, {"kwh": 20}]` cho kết quả `30` | Duyệt từng phiên một lần, cộng đúng tổng kWh, không sửa dữ liệu đầu vào. |
| ai_bo_phien_xong | Loại bỏ, thay bằng `bo_phien_xong` | Trạng thái lần lượt `xong, xong, dang_sac` có thể khiến hàm cũ bỏ sót phiên `xong` thứ hai; hàm cũ còn sửa list gốc. | Không nên xoá phần tử khỏi list trong lúc duyệt. Bản mới tạo list kết quả, giữ thứ tự và không sửa đầu vào. |
| ai_dem_luot | Giữ | `['A', 'B', 'A', 'C', 'B', 'A']` cho `[('A', 3), ('B', 2), ('C', 1)]` | Kết quả đúng theo thứ tự xuất hiện đầu tiên. Hàm có thể chậm khi dữ liệu lớn do độ phức tạp O(n²). |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Hàm `ai_bo_phien_xong` duyệt list rồi gọi `remove()` ngay trên list đang duyệt. Khi có hai phiên `"xong"` đứng cạnh nhau, sau khi xoá phiên đầu, phiên tiếp theo dịch sang vị trí trước nhưng vòng lặp chuyển sang chỉ số tiếp theo nên có thể bỏ qua phiên đó.

Dữ liệu kiểm tra: `[{"trang_thai": "xong"}, {"trang_thai": "xong"}, {"trang_thai": "dang_sac"}]`. Kết quả đúng chỉ được giữ phiên `"dang_sac"`, nhưng hàm cũ có thể còn lại một phiên `"xong"`. Cách sửa là tạo list mới bằng cách lọc `phien["trang_thai"] != "xong"`. Bộ test riêng cũng kiểm tra rằng list đầu vào vẫn có đủ phần tử sau khi gọi hàm.
