# Input
# Số lượng chi nhánh: kiểu int.
# Với mỗi chi nhánh:
# Số học viên đi học của lớp 1: kiểu int.
# Số học viên đi học của lớp 2: kiểu int.

# Output
# Trạng thái của từng lớp ngay sau khi nhập hợp lệ:
# ≥ 20 học viên thì in ra "Lớp học ổn định"
# 1–19 học viên thì in ra→ "Lớp cần được nhắc nhở theo dõi"
# 0 học viên thì in ra "Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái"
# Nếu nhập số âm thì in ra "Số học viên không hợp lệ. Vui lòng nhập lại." và yêu cầu nhập lại cho đến khi hợp lệ.
# Edge Cases
# Số học viên âm thì in ra thông báo báo lỗi và yêu cầu nhập lại.
# Số học viên bằng 0 → báo "Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái" và không đánh giá trạng thái.

# Giải pháp
# Dùng vòng lặp for để duyệt qua từng chi nhánh.
# Mỗi chi nhánh có 2 lớp, dùng vòng lặp for để nhập số học viên.
# Kiểm tra dữ liệu:
# Nếu âm thì in ra yêu cầu nhập lại (dùng vòng lặp while).
# Nếu bằng 0 thì in ra in thông báo bỏ qua.
# Nếu hợp lệ thì in ra trạng thái theo quy tắc.

# nhập số lượng chi nhánh
# cho từng chi nhánh:
#     cho từng lớp (1 đến 2):
#         nhập số học viên
#         nếu số học viên < 0:
#             in lỗi, yêu cầu nhập lại
#         nếu số học viên == 0:
#             in "Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái"
#         nếu số học viên >= 20:
#             in "Lớp học ổn định"
#         nếu số học viên < 20:
#             in "Lớp cần được nhắc nhở theo dõi"

branch_count = int(input("Nhập số lượng chi nhánh: "))

for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}:")
    for class_num in range(1, 3):
        while True:
            students = int(input(f"Nhập số học viên đi học của lớp {class_num}: "))
            
            if students < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                continue
            if students == 0:
                print(f"Chi nhánh {branch} - Lớp {class_num}: Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái")
                break
            if students >= 20:
                print(f"Chi nhánh {branch} - Lớp {class_num}: Lớp học ổn định")
            else:
                print(f"Chi nhánh {branch} - Lớp {class_num}: Lớp cần được nhắc nhở theo dõi")
            break
