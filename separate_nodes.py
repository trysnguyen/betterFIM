import random


def extract_nodes_and_create_random_list(input_file, output_file):
    # Đọc file và trích xuất tất cả các node
    nodes = set()

    with open(input_file, 'r') as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) >= 2:
                nodes.add(parts[0])  # Node đầu tiên
                nodes.add(parts[1])  # Node thứ hai

    # Chuyển set thành list và sắp xếp
    nodes_list = sorted(list(nodes), key=int)

    # Trộn ngẫu nhiên danh sách các node
    random.shuffle(nodes_list)

    # Ghi vào file output
    with open(output_file, 'w') as f:
        for node in nodes_list:
            f.write(node + '\n')

    print(f"Đã tạo file {output_file} với {len(nodes_list)} node ngẫu nhiên")
    return nodes_list


# Sử dụng hàm
input_filename = "dataset/Email_EU_Core.txt"
output_filename = "random_nodes.txt"

random_nodes = extract_nodes_and_create_random_list(input_filename, output_filename)

# In ra 10 node đầu tiên để kiểm tra
print("10 node ngẫu nhiên đầu tiên:")
for i in range(min(10, len(random_nodes))):
    print(random_nodes[i])

