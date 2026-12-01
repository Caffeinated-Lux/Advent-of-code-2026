id_counts = {}

with open("day01.txt", "r") as file:
    for line in file:
        id_num = int(line.strip())
        if id_num not in id_counts:
            id_counts[id_num] = 1
        else:
            id_counts[id_num] += 1

# part 1

sorted_ids = sorted(id_counts.items(), key=lambda item: item[1], reverse=True)
top_three = sorted_ids[:3]

first_id, _ = top_three[0]
second_id, _ = top_three[1]
third_id, _ = top_three[2]

top_three_product = first_id * second_id * third_id
print(top_three_product)

# part 2

bottom_three = sorted_ids[-3:]
first_id, _ = bottom_three[0]
second_id, _ = bottom_three[1]
third_id, _ = bottom_three[2]

bottom_three_product = first_id * second_id * third_id
print(bottom_three_product)