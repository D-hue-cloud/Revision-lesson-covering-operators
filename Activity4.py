s1=int(input("Enter your first speed: "))
s2=int(input("Enter your second speed: "))
s3=int(input("Enter your third speed: "))
avg=(s1+s2+s3)/3
print("Your average is", avg)
if s1<avg:
    print("Your first speed is lower than \naverage with a difference of", (avg-s1))
if s2<avg:
    print("Your second speed is lower than \naverage with a differnce of", (avg-s2))
if s3<avg:
    print("Your third speed is lower than \naverage with a difference of", (avg-s3))