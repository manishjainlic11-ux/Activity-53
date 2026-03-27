try: 
    num, num2 = eval(input("Enter two numbers, seperated  by a coma: "))
    result= num/num2
    print("Result is ", result)

except ZeroDivisionError:
    print("Division by 0 is not possible !!!")
except SyntaxError:
    print("Coma is missing, Enter numbers seperated by a coma ex: 1, 2 ")
except:
    print("wrong input")
else: 
    print("no exceptions")
finally:
    print("THIS WILL EXECUTE NO MATTER WHAT")
