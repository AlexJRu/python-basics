num = float (input("First Value: "))
USD_RATE=17
Kg2Lb=2.20462
#ASK for operation C,F,Kg,Lb,MXP,USD

print ("Available operations: Celsius (C>F) to Fahrenheit (F>C), Kilo (Kg>Lb) to Pound (Lb>Kg), Mexican Peso (MXP>USD) To American Dollar (USD>MXP)")
unit = input ("Select Operation: ").strip().upper()


if unit == "C":
    result= (num * 9 / 5) + 32 

elif unit == "F":
    result= (num - 32 ) *5 / 9

elif unit== "KG":
    result= num * Kg2Lb

elif unit== "LB":
    result= num / Kg2Lb

elif unit== "MXP":
    result= num * USD_RATE

elif unit== "USD":
    result= num / USD_RATE

else:
    print("Invalid operation")
    result = "N/A"

# 4. Show the result
print(f"Result: {result}")