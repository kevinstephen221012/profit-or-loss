#write a progeame to ask the user for the the cost price and the selling price and find out profit or loss
cost_price=int(input("what is the cost price?: "))
selling_price=int(input("what is the selling price: "))
if selling_price>cost_price:
    p=selling_price-cost_price
    print("profit: ",p)

else:
    l=cost_price-selling_price
    print("loss: ",l)