try:
    var1=int(input("enter:"))
    var2=int(input("enter:"))
    myvar=var1/var2
    print("var1/var2=%d"%myvar)
except Exception as e:
    print("cant divide")
    print(e)
else:
    print("hi im else block")
print("outside exception")
