student_profile = ("Melanie",11,"Section A",8)

print("Student name",student_profile[0])
print("Student grade",student_profile[1])
print(student_profile[2])
print("Number of subjects",student_profile[3])
print("First two details:",student_profile[:2])

monday_subjects={"Math","English","French","Biology"}
tuesday_subjects={"Math","Chemistry","English","Physics"}
print(monday_subjects.union(tuesday_subjects))

monday_subjects.add("History")
monday_subjects.discard("Biology")
tuesday_subjects.add("Computer")
tuesday_subjects.discard("Physics")

print("\n",monday_subjects)
print(tuesday_subjects)

print("\n",monday_subjects.union(tuesday_subjects))
print(monday_subjects.intersection(tuesday_subjects))
print(monday_subjects.symmetric_difference(tuesday_subjects))
print(monday_subjects.difference(tuesday_subjects))




