price= int (input("Enter you ticket price rate "))

if price <= 100:
  print("your movie is kollywood")
elif price > 100 and price <= 150:
  print("your movie is Hollywood")
elif price >= 200 and price <= 250:
  print("your movie is an 3d Movie")
else:
  print("invalid input")