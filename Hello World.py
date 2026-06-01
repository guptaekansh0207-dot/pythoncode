weight = int(input("Enter your weight"))
type = input("In kg or lbs:")
if type.upper() == "KG":
    converted = weight /0.45
    print("Weight in lbs " + str(converted))
else:
    converted = int(weight) *0.45
    print("Weight in kg " + str(converted))