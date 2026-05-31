transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

transaction =transaction.strip();

parts = transaction.strip("|");

name = parts[0].strip().title();
course = parts[1].strip();
amount = int(parts[2].strip());
status = parts[3].strip().upper();


print("Học viện: ", name);
print("Khóa học: ", course);
print("Số tiền: ", f"{amount:,}", "VNĐ");
print("Trạng thái: ", status);