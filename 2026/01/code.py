# AoC Day 1
# @author: Friedrich Leez

with open("file.txt") as f:
    s = f.read()

ID_list = s.split("\n")

frequency_array = [0] * 999


for id in ID_list:
    frequency_array[int(id)] += 1

print(frequency_array)

max_value = max(frequency_array)
max_index = frequency_array.index(max_value)
print(max_index)

#sort the frequency_array!