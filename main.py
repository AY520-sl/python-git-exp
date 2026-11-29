def add(a,b):
	return a+b

if __name__ == "__main__":
	print("===== Simple Addition Program =====")
	num1=float(input("Enter the fist number: "))
	num2=float(input("Enter the second number: "))
	res=add(num1,num2)
	print(f"Result:{num1}+{num2}={res}")
