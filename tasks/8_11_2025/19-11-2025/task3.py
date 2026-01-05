#  3. Convert a dictionary of student marks to grade using dict comprehension.
#  Sample Input: {"Aju": 92, "Binu": 76, "Chandru": 64}
#  Sample Output: {'Aju': 'A', 'Binu': 'B', 'Chandru': 'C'}
student_marks={"Aju": 92, "Binu": 76, "Chandru": 64}
result={k:("A" if v>90 else "B" if v>70 else "C") for k,v in student_marks.items()}
print(result)