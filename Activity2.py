s1={2,3,1}
s2="a", "b", "c"
s3=list(zip(s1,s2))
print(s3, "\n")
list1=[20,40,60,80,100]
list2=[100,200,300,40]
for x,y in zip(list1,list2[::-1]):
    print(x,y)

stocks=["reliance", "infosys", "tcs"]
prices=[2175,1127,2750]

newdict={stocks: prices for stocks, prices in zip(stocks,prices)}
print("\n {}",format(newdict))



