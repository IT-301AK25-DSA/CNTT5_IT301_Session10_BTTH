# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: Nguyễn Minh Trung  
Mã sinh viên: N25DTCN064

Quyết định: **giữ** (đúng ở mọi trường hợp, giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).
Bằng chứng: tên test `test_em_` em viết hoặc số đo thời gian em tự đo, kết quả với bản của AI và với bản em đã sửa.

| Hàm | Trường hợp em thử | Test hoặc số đo | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `note` | Ghi thêm dòng khi log đã có 3 dòng (log_size=3): `arrive` 3 lần rồi `note(room, "SU_CO HV2001")` | `test_em_note_dung_thu_tu_va_gioi_han_log` | Sai: `room.log` thành `["SU_CO HV2001", "DEN HV2001", "DEN HV2002"]` (đảo thứ tự, cắt mất dòng mới nhất `DEN HV2003`); `recent_log(room, 2)` trả `["DEN HV2002", "DEN HV2001"]` | **sửa** | Dòng `room.log.appendleft(text)` trong `note`; đổi thành `room.log.append(text)` để dòng mới ở bên phải, đúng quy ước cũ ở trái – mới ở phải của `ExamRoom` và `recent_log` | Đạt: `room.log == ["DEN HV2002", "DEN HV2003", "SU_CO HV2001"]`, `recent_log(room, 2) == ["SU_CO HV2001", "DEN HV2003"]` |
| `peek_next` | Hàng chờ rỗng | `test_em_peek_next_hang_cho_rong` | Lỗi `IndexError: deque index out of range` | **sửa** | Dòng `return room.waiting[0]` trong `peek_next`; thêm `if not room.waiting: return None` trước khi trả `room.waiting[0]` | Đạt: trả `None`, không lấy phần tử khỏi hàng chờ |
| `move_all_to_backup` | Hàng chờ 25 000, 50 000, 100 000 mã; kiểm tra thứ tự và hàng chờ rỗng | `test_em_move_all_to_backup_giu_thu_tu_va_lam_rong` và bảng số đo bên dưới | Đúng kết quả nhưng chậm O(n²): 202.7 ms, 953.4 ms, 3861.0 ms | **sửa** | Dòng `moved.append(queue.pop(0))` trong vòng `while queue`; `pop(0)` phải dịch các phần tử còn lại nên mỗi lần O(n), cả vòng O(n²). Sửa thành `moved = list(room.waiting)` rồi `room.waiting.clear()` và `return moved` (O(n)) | Đạt: đúng thứ tự, hàng chờ rỗng; 1.55 ms, 3.01 ms, 6.30 ms (nhanh hơn khoảng 131, 317, 613 lần) |
| `waiting_position` | Hàng chờ rỗng; hàng chờ có `HV2001, HV2002, HV2003`; tìm mã không có | `test_waiting_position` (có sẵn) và `test_em_waiting_position_hang_cho_rong` | Đúng: rỗng/không có trả `None`, vị trí đầu là 1, cuối là 3 | **giữ** | Không có dòng gây lỗi; giữ nguyên vòng lặp duyệt `room.waiting` | Đạt: giữ nguyên, tất cả test xanh |

Bảng số đo `move_all_to_backup` (chép từ máy em; cách đo theo `do_thoi_gian.py` của lab Session 10):

| n | Bản AI (ms) | Tỉ lệ | Bản đã sửa (ms) | Tỉ lệ |
|---|---|---|---|---|
| 25 000 | 202.7 | 1.00 | 1.55 | 1.00 |
| 50 000 | 953.4 | 4.70 | 3.01 | 1.94 |
| 100 000 | 3861.0 | 19.05 | 6.30 | 4.06 |

Máy đo: Python 3.15.2, Windows 11; mỗi số là thời gian nhỏ nhất trong 5 lần đo (chỉ tính thời gian gọi `move_all_to_backup`, hàng chờ dựng sẵn ngoài phần đo). Tỉ lệ tính so với mốc n = 25 000 của cùng phiên bản. Khi n tăng gấp đôi, bản AI tăng khoảng 4.7 rồi 4.1 lần (O(n²)), bản đã sửa tăng khoảng 1.9 rồi 2.1 lần (O(n)).

Kết quả cuối cùng của `python -m pytest -q test_ai_phong_thi.py`: **8 passed in 0.07s**

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Trả lời trong 1-2 câu:

Bốn test AI viết sẵn chỉ kiểm tra trường hợp thường với điều kiện lỏng: `note` chỉ kiểm tra có chuỗi trong log và đúng độ dài (không kiểm tra thứ tự hay dòng bị cắt khi log đầy), `peek_next` chỉ thử hàng chờ khác rỗng, còn `move_all_to_backup` chỉ so kết quả mà không đo thời gian với n lớn. Vì vậy lỗi thứ tự log, lỗi hàng chờ rỗng và độ phức tạp O(n²) đều lọt qua.

Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi và chỗ em không đồng ý với câu trả lời:

- Câu lệnh: Đọc toàn bộ tệp trong thư mục IT301_S10_thuc_hanh_ve_nha_starter và hoàn thành bài tập đúng yêu cầu, không thêm hoặc bớt.
- Chỗ không đồng ý và bằng chứng: Không đồng ý với lời nhắn của AI rằng `note` dùng `appendleft` để dòng mới nhất ở vị trí 0: `ExamRoom.log` quy ước dòng cũ ở trái, mới ở phải và `recent_log` đọc ngược từ phải sang, nên `appendleft` làm đảo thứ tự và khi log đầy cắt nhầm dòng mới nhất (bằng chứng: `test_em_note_dung_thu_tu_va_gioi_han_log` đỏ với bản AI, xanh sau khi đổi sang `append`). Ngoài ra `peek_next` ném `IndexError` khi hàng chờ rỗng thay vì trả `None`, và `move_all_to_backup` dùng `pop(0)` lặp nên chậm O(n²) (bằng chứng: bảng số đo trên).
