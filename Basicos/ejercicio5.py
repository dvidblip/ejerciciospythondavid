num1=int(input("ingrese el primer numero :"))
num2=int(input("ingrese el segundo nuemro: "))
op=input("Digite + - * o / ")
resultado=0

if (op=='+'):
    resultado=num1+num2
    print("el resultado de la suma es: ",resultado)
if(op=='-'):
    resultado=num1-num2
    print("el resultado de la resta es: ",resultado)
if(op=='*'):
    resultado=num1 * num2
    print("el resultado de la multipliccion es: ",resultado)
if(op=='/'):
    resultado=num1 // num2
    print("el resultado de la divison es: ",resultado)