# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Nguyễn Thiện Thuật
- **Lớp:** D25TXCN07-B
- **Link repository:** https://github.com/nthuat256/NguyenThienThuat_B25DTCN132_01
- **Máy đo:** AMD EPYC 9V74 80-Core Processor, Linux x86_64
- **Phiên bản Python:** 3.13.5

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hai LinkedQueue | enqueue O(1), dequeue O(1), tìm/xoá O(n) | Xe đến trước được gọi trước; có head và tail nên thêm cuối, lấy đầu nhanh. | List dùng pop(0) phải dời các phần tử, O(n). |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai LinkedQueue và biến đếm `_lien_tiep` | goi_xe O(1) | Hai hàng giữ FIFO riêng; biến đếm đảm bảo sau tối đa 3 xe ưu tiên sẽ gọi xe thường nếu có. | Gộp vào một list khiến việc chọn đúng nhóm và giữ FIFO phức tạp hơn. |
| Xe rời hàng chờ (FR-07) | LinkedQueue.roi_hang | O(n) | Duyệt tìm đúng node, nối node trước với node sau, không làm thay đổi thứ tự các xe còn lại. | Chuyển queue sang list rồi xoá sẽ tốn bộ nhớ phụ và phải dựng lại queue. |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | List lưu lịch và hai LinkedStack lưu lịch sử | dat O(n) do kiểm tra trùng; huy O(n); push/pop stack O(1) | List tiện lưu thứ tự lượt sạc; stack phù hợp thao tác gần nhất được hoàn tác/làm lại trước. | Queue không phù hợp vì cần lấy thao tác mới nhất trước. |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | append O(1) | Tự loại xe cũ nhất khi thêm xe thứ sáu. | List cần tự xoá phần tử đầu và dời phần tử còn lại. |
| Tính tiền theo bậc (FR-08) | Đệ quy trên bảng giá | O(b), b là số bậc giá | Mỗi lần xử lý một bậc, phần còn lại chuyển sang lời gọi đệ quy. | Vòng lặp không đáp ứng yêu cầu bài tập đệ quy. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Nối node mới trực tiếp qua `tail`. |
| LinkedQueue.dequeue | O(1) | Lấy `head` và cập nhật sang node kế tiếp. |
| LinkedQueue.roi_hang | O(n) | Có thể phải duyệt toàn bộ hàng để tìm giá trị. |
| LichSac.huy_lich | O(n) | Tìm vị trí trong list và xoá phần tử tại vị trí đó. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | `list.insert(vi_tri, bien_so)` có thể phải dời các phần tử. |
| TramSac.xe_den | O(n) | Kiểm tra biển số đã tồn tại bằng cách duyệt hai hàng chờ. |
| TramSac.goi_xe | O(1) | Chỉ kiểm tra trạng thái hai hàng rồi dequeue một node. |

## 3. Số đo hiệu năng (chức năng 10 trên máy đo)

Kết quả đo thực tế bằng `timeit` (ms):

| n | list pop(0) | LinkedQueue dequeue | deque popleft |
|---:|---:|---:|---:|
| 1.000 | 0.1 | 0.1 | 0.0 |
| 2.000 | 0.2 | 0.2 | 0.0 |
| 4.000 | 0.9 | 0.4 | 0.1 |
| 8.000 | 3.3 | 0.9 | 0.2 |

Nhận xét: Khi n tăng gấp đôi, thời gian của list pop(0) tăng nhanh hơn vì mỗi lần lấy đầu phải dịch chuyển các phần tử còn lại, nên tổng công việc gần O(n²). LinkedQueue và deque lấy đầu trong O(1), do đó thời gian tăng gần tuyến tính theo số phần tử; số đo nhỏ có thể dao động do độ phân giải đồng hồ. Với VoltGo cần hàng đợi FIFO và tự cài đặt cấu trúc dữ liệu, LinkedQueue phù hợp; deque có tốc độ tốt và phù hợp lưu 5 xe gần đây.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt mỗi phiên đúng một lần và cộng kWh. |
| ai_bo_phien_xong | Sai | O(n²) | Xoá phần tử khỏi list trong lúc duyệt có thể bỏ sót phần tử `"xong"` liền kề; đồng thời làm thay đổi list đầu vào. |
| ai_dem_luot | Đúng kết quả | O(n²) | Giữ thứ tự xuất hiện đầu tiên và đếm đủ số lượt, nhưng mỗi phần tử lại tìm trong kết quả và gọi count trên toàn list. |

Bản sửa `bo_phien_xong` tạo list mới bằng cách lọc các phiên có trạng thái khác `"xong"`. Hàm duyệt dữ liệu một lần, giữ nguyên thứ tự và không thay đổi list đầu vào nên có độ phức tạp O(n).
