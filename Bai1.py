#Phân tích:
# lỗi xảy ra bởi vì vòng lặp bên ngoài đang duyệt theo 
# tháng và vòng lặp trong đang duyệt theo chi nhánh
# - Theo yêu cầu nghiệp vụ thì vòng lặp ngoài duyệt theo 
# chi nhánh và vòng trong duyệt theo tháng
# - Vòng lặp trong nên duyệt theo các tháng của từng chi nhánh

#Phần code:
branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3
result = ""
for branch in range(1, branch_count + 1):
    result += f"Chi nhánh {branch}:\n"
    for month in range(1, month_count + 1):
        revenue = int(
            input(
                f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: "
            )
        )
        result += (
                f"  Tháng {month}: {revenue} triệu đồng\n"
            )
print(result)