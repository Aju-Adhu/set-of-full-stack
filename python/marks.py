marks = [34, 56, 78, 45, 67, 50]
print(marks[0])
print(marks[2:5])
marks[0] = 25
print("after update", marks)
marks.append(66)
print("after add", marks)
marks.pop()
marks.pop(0)
print("last update", marks)
marks.extend([78, 67, 45])
print("after extend", marks)
marks.insert(1, 50)
print("after insert", marks)
if 78 in marks:
    marks.remove(78)
print("after remove 78", marks)
marks.clear()
print("after clean",marks)
