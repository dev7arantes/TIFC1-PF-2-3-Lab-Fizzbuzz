for numero in range(1, 1001):


    if numero % 3 == 0 and numero % 5 == 0:
        print("Fizzbuzz")

    elif numero % 3 == 0:
        print("Fizz")

    elif numero % 5 == 0:
        print("Buzz")

    else: 
         print(numero)


#  if - verifica a condição
# elif - verifica outra conição
# else - executa se nenhuma condição for verdadeira
# 3 - fizz
# 5 - buzz
# 3 e 5 - fizzbuzz
  