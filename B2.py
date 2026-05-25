transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "
new_transaction = transaction.split("|")
name = new_transaction[0].strip().title()
id = new_transaction[1].strip()
price = new_transaction[2].strip()
cost = int(price)
status = new_transaction[3].strip().upper()

print(f"Tên học viên: {name}")
print(f"Mã khóa học: {id}")
print(f"Số tiền: {cost:,} VND")
print(f"Trạng thái: {status}")