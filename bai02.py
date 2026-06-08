'''
Phân tích lỗi 
Các key của dictionary ban đầu: employee_id, full_name, department, status.

Lỗi employee[0]: Gây lỗi KeyError vì dictionary truy cập bằng key, không dùng index. Để lấy mã nhân viên cần dùng employee["employee_id"].

Lỗi employee["name"]: Gây lỗi vì key "name" không tồn tại, key đúng là "full_name".

Lỗi employee["employee_status"] = "official": Chưa đúng vì tạo ra key mới thay vì cập nhật vào key "status" có sẵn.

Lỗi employee.append(...): Dictionary không có phương thức .append(). Để thêm lương cần dùng employee["base_salary"] = 15000000.

Lỗi del employee["team"]: Gây lỗi vì key "team" không tồn tại, key đúng cần xóa là "department".

'''

employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

employee_id = employee["employee_id"]
full_name = employee["full_name"]

employee["status"] = "official"

employee["base_salary"] = 15000000

del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)