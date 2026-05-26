# PHÂN TÍCH LỖI
# câu 1:
# insert(0, "GE100-FAST") thêm đơn hỏa tốc vào đầu list
# các phần tử cũ bị đẩy sang phải

# câu 2:
# express_orders[1] sửa nhầm GE101  vì sau insert() GE102-WRONG không còn ở index 1

# câu 3:
# Sau insert() GE102-WRONG nằm ở index 2

# câu 4:
# pop(3) xóa theo vị trí nhưng vị trí 3 lúc này là GE103-CANCEL chỉ tạm đúng
# dùng remove() sẽ rõ ràng và đúng nghiệp vụ hơn

# câu 5:
# Xóa đúng: express_orders.remove("GE103-CANCEL")

# câu 6:
# pop() không truyền index sẽ lấy phần tử cuối list

# câu 7:
# current_order = express_orders.pop()
# lấy GE104 thay vì GE100-FAST

# câu 8:
# Muốn lấy phần tử đầu list: current_order = express_orders.pop(0)

# câu 9:
# express_orders[1] sửa thành express_orders[2]
# pop(3) sửa thành remove("GE103-CANCEL")
# pop() sửa thành pop(0)

# SỬA LỖI
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

express_orders.append("GE104")

express_orders.insert(0, "GE100-FAST")

express_orders[2] = "GE102-UPDATED"

express_orders.remove("GE103-CANCEL")

current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)