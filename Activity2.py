costprice= int(input("Please enter the actual product price: "))
sellingprice= int(input("Please enter the selling price: "))
if (sellingprice>costprice) :
    amount= sellingprice-costprice
    print("The total profit amount is: ", amount)
else:
    print("No profit!")