def merge_sort(students):
    if len(students) <= 1:
        return students

    mid = len(students) // 2

    left = merge_sort(students[:mid])
    right = merge_sort(students[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i][1] >= right[j][1]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


students = []

n = int(input("Enter number of students: "))

if n < 3:
    print("Please enter at least three students.")

else:
    for i in range(n):
        name = input("Enter student name: ")
        score = float(input("Enter quiz score: "))
        students.append((name, score))

    sorted_students = merge_sort(students)

    print("\nTop Three Quiz Scorers")
    print("----------------------")

    for i in range(3):
        print(sorted_students[i][0], "-", sorted_students[i][1])