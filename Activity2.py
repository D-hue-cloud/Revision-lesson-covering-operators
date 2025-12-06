print("Enter a number: (Numerator)")
numr=int(input())
print("Enter another number: (Denominator)")
denr=int(input())

if numr%denr == 0:
    print("Your numerator", numr,"is divisible by yor denominator", denr)
else:
    print("Your numerator", numr,"is not divisible by yor denominator", denr)