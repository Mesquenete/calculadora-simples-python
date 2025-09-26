while True:
    first_number = float(input("Digite o primeiro número: "))
    second_number = float(input("Digite o segondo número: "))

    # valid_operators = "+-x/"
    operator = input("Escolha a operação digitando ela | [+] [-] [x] [/]: ").lower()

    # if operator not in valid_operators:
    #     print("Você digitou um operador inválido")

    #   exit_or_restart = input('Digite [r] para tentar novamente ou [e] para sair: ').lower()

    # if exit_or_restart == 'r':
    #   operator = input('Escolha a operação digitando ela | [+] [-] [x] [/]: ').lower()
    # elif exit_or_restart == 'e':
    #    print('Fechando calculadora...')
    #    break

    if operator == "+":
        print(first_number + second_number)
    elif operator == "-":
        print(first_number - second_number)
    elif operator == "x":
        print(first_number * second_number)
    elif operator == "/":
        print(first_number / second_number)
    else:
        print("Você digitou um operador inválido.")

    exit = input("Quer sair? [y]es: ").lower().startswith("y")

    if exit:
        print("Fechando calculadora...")
        break
    else:
        continue
