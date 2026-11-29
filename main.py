def add(a,b):
	return a+b

def sub(a,b):
	return a-b

if __name__ == "__main__":
	print("===== Simple Addition Program =====")
	num1=float(input("Enter the fist number: "))
	num2=float(input("Enter the second number: "))
	res_add=add(num1,num2)
	print(f"Result:{num1}+{num2}={res_add}")
	sub_res=sub(num1,num2)
	print(f"Subtraction Result:{num1}-{sub_res}")
