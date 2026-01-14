import random


def add_random_attributes(input_file, output_file):
    # Tập hợp attribute
    attributes = ['Sales', 'Marketing', 'Engineering']

    # Đọc file chứa các node
    nodes = []
    with open(input_file, 'r') as f:
        for line in f:
            node = line.strip()
            if node:  # Đảm bảo dòng không rỗng
                nodes.append(node)

    # Tạo file mới với 2 cột
    with open(output_file, 'w') as f:
        for node in nodes:
            # Chọn attribute ngẫu nhiên
            random_attribute = random.choice(attributes)
            # Ghi node và attribute vào file
            f.write(f"{node}\t{random_attribute}\n")

    print(f"Đã tạo file {output_file} với {len(nodes)} node và attributes ngẫu nhiên")
    return nodes


# Sử dụng hàm
input_filename = "random_nodes.txt"
output_filename = "dataset/Email_EU_Core.attr"

nodes_with_attrs = add_random_attributes(input_filename, output_filename)

# In ra 10 dòng đầu tiên để kiểm tra
print("\n10 dòng đầu tiên của file mới:")
with open(output_filename, 'r') as f:
    for i, line in enumerate(f):
        if i < 10:
            print(line.strip())
        else:
            break