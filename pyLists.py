stu_list = ["Punit", "Bhagade", "Gaitonde"]
print(stu_list)

stu_details = ["Suresh", 56, 8.8, False]
print(stu_details)

stu1_details = ["Rajesh", 84, 8.1, False]
print(stu1_details)
stu_list.append("Rajesh")
print(stu_list)
stu_list.insert(0, "Rahul")
print(stu_list)
stu_list.remove("Rajesh")
stu_list[1].replace("Rajesh", "Gaitonde")
stu_list.sort(reverse=True)
print(stu_list)
print(len(stu_list))

school = [stu_list, stu_details, stu1_details]
print(school)
print(school[1][1])