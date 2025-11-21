def leapyear(year):
    x=int(input("How many year you want to test"))
    list=[]
    for i in range(x):
        year = int(input("Enter a year: "))
        list.append(year)
    j=0
    for i in range(len(list)):
        year=list[j]
        j=j+1
        if(year<1582):print("Not within the Gregorian calender period"),exit()
        if(year%100!=0)and(year%4==0)or(year%400==0):print("It's a Leap year")
        else:print("It's a common year")
leapyear(1)
