from aoc_utils import data_import
from collections import Counter

raw_data = data_import.get_input()
data_import.preview()

def data_prep(raw_data):
    return raw_data.splitlines()

def main_p1(data):
    most_common = Counter(data).most_common(3)
    most_common_ids = []
    for id, count in most_common:
        most_common_ids.append(int(id))
    
    return most_common_ids[0] * most_common_ids[1] * most_common_ids[2]

def main_p2(data):
    count = Counter(data).most_common()
    least_common = count[:-4:-1]
    least_common_ids = []
    for id, count in least_common:
        least_common_ids.append(int(id))
    
    return least_common_ids[0] * least_common_ids[1] * least_common_ids[2]

if __name__ == "__main__":
    data = data_prep(raw_data)
    print(main_p1(data))
    print(main_p2(data))
