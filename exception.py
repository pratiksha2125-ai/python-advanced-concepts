#  try
#  except
# else
# finally
try:
    x=int(input("Enter a number:"))
    result=10/x
except:
    print("Something wrong happend")
else:
    print("Result:",result)
finally:
    print("Program excution ...........done")
# except ZeroDivisionError:
#         print("Something wrong happend")

# except ValueError:
#     #  ,code
