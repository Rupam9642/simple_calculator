
#simple mini calculator

first_num=int(input("enter the first_num:"))
second_num=int(input("enter the second_num:"))
operator=input("enter operator(+, -, *, /, %, **,//):")


if operator=="+":
    print(first_num+second_num)

elif operator=="-":
    print(first_num-second_num)

elif operator=="*":
    print(first_num*second_num)

elif operator=="/":
    print(first_num%second_num)

elif operator=="**":
    print(first_num**second_num)

elif operator=="//":
    print(first_num//second_num)

else:
    print("invalid operator")

    

