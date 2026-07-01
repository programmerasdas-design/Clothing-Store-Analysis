import matplotlib.pyplot as plt 
import pandas as pd 
data_clothing_store_analysis=pd.read_csv("Clothing Store Analysis.csv")
print(data_clothing_store_analysis.head())
print(data_clothing_store_analysis.tail())
plt.figure()
plt.plot(data_clothing_store_analysis["Day"],data_clothing_store_analysis["Revenue"],color="red",marker="o")
plt.title("Total Revenue over time")
plt.xlabel("Days")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()
plt.figure()
products1=["T-Shirt","Jeans","Jacket","Dress","Kids T-Shirt","Kids Pants"]
revenue_data=[data_clothing_store_analysis[data_clothing_store_analysis["Product"]=="T-Shirt"]["Revenue"].sum(),
   data_clothing_store_analysis [data_clothing_store_analysis["Product"]=="Jeans"]["Revenue"].sum(),
   data_clothing_store_analysis [data_clothing_store_analysis["Product"]=="Jacket"]["Revenue"].sum(),
   data_clothing_store_analysis[data_clothing_store_analysis["Product"]=="Dress"]["Revenue"].sum(),
   data_clothing_store_analysis [data_clothing_store_analysis["Product"]=="Kids T-Shirt"]["Revenue"].sum(),
   data_clothing_store_analysis [data_clothing_store_analysis["Product"]=="Kids Pants"]["Revenue"].sum()]
plt.bar(products1,revenue_data,color=["skyblue","blue","red","orange","black","blue"])
plt.title("Total Products with Revenue")
plt.xlabel("Products")
plt.ylabel("Revenue")
plt.show()
plt.figure()
products2=["T-Shirt","Jeans","Jacket","Dress","Kids T-Shirt","Kids Pants"]
Quantity_Sold_data=[data_clothing_store_analysis[data_clothing_store_analysis["Product"]=="T-Shirt"]["Quantity_Sold"].sum(),
   data_clothing_store_analysis [data_clothing_store_analysis["Product"]=="Jeans"]["Quantity_Sold"].sum(),
   data_clothing_store_analysis [data_clothing_store_analysis["Product"]=="Jacket"]["Quantity_Sold"].sum(),
   data_clothing_store_analysis[data_clothing_store_analysis["Product"]=="Dress"]["Quantity_Sold"].sum(),
   data_clothing_store_analysis [data_clothing_store_analysis["Product"]=="Kids T-Shirt"]["Quantity_Sold"].sum(),
   data_clothing_store_analysis [data_clothing_store_analysis["Product"]=="Kids Pants"]["Quantity_Sold"].sum()]
plt.bar(products2,Quantity_Sold_data,color=["skyblue","blue","red","orange","black","blue"])
plt.title("Total Quantity Sold by Product")
plt.xlabel("Products")
plt.ylabel("Quantity Sold")
plt.show()
plt.figure()
Category=["Men","Women","Kids"]
Clothing_Category_Comparison_by_Quantity_Sold=[
   data_clothing_store_analysis [data_clothing_store_analysis["Category"]=="Men"]["Quantity_Sold"].sum(),
   data_clothing_store_analysis [data_clothing_store_analysis["Category"]=="Women"]["Quantity_Sold"].sum(),
   data_clothing_store_analysis[data_clothing_store_analysis["Category"]=="Kids"]["Quantity_Sold"].sum(),
]
plt.bar(Category,Clothing_Category_Comparison_by_Quantity_Sold,color=["skyblue","blue","red"])
plt.title("Total Quantity Sold by Category")
plt.xlabel("Categories")
plt.ylabel("Quantity Sold")
plt.show()
plt.figure()
plt.scatter(data_clothing_store_analysis["Price"],data_clothing_store_analysis["Quantity_Sold"],color=["skyblue"])
plt.title("Price VS Quantity sold ")
plt.xlabel("Price")
plt.ylabel("Quantity Sold")
plt.show()




