class aio():
    def items():
        list=["Machine Learning","Neural Networks","VisionRobotics","Speech Processing","Natural Language Processing"]
        print("sub field in ai are:")
        for i in list:
            if(i in list):
                print(i)
        return list
    def oddeven():
        a=int(input("enter a number"))
        if(a%2==0):
            print("EVEN")
            oe="EVEN"
        else:
            print("ODD")
            oe="ODD"
        return oe
    def check():
        gender=input("Gender:")
        age=int(input("Enter age:"))
        if(gender=="Male"):
            if(age>21):
                print("eligible")
                m="eligible"
            else:
                print("Not eligible")
                m="not eligible"
        elif(gender=="Female"):
            if(age>18):
                print("eligible")
                m="eligible"
            else:
                print("Not eligible")
                m="not eligible"
        return m
    def mark():
        total = 0
        for i in range(1, 7):
            print("Subject", i, end="= ")
            m = int(input())
            total = total + m
        print("Total : ", total)
        print("Percentage : ", total / 6)
    def triangle():
        a=int(input("Enter height:"))
        b=int(input("Enter breadth:"))
        print("area formula: (Height*Breadth)/2")
        print("area of a triangle:",(a*b)/2)
        c=int(input("Enter height1:"))
        d=int(input("Enter breadth2:"))
        e=int(input("Enter breadth:"))
        print("Perimeter formula: Height1+Height2+Breadth")
        print("perimeter of a triangle:",c+d+e)