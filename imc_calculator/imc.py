class CalculadoraIMC:

    @staticmethod
    def calcular_imc(peso, altura):
        """Calcula o Índice de Massa Corporal (IMC) e valida as entradas."""

        if peso <= 0 or altura <= 0:
            raise ValueError("Peso e Altura devem ser valores positivos.")
        
        imc = peso / (altura ** 2)
        return imc

    @staticmethod
    def classificar_imc(imc):
        """Classifica o IMC de acordo com as faixas da OMS."""
        
        if imc < 18.5:
            return "Baixo peso"
        elif 18.5 <= imc <= 24.9:
            return "Peso normal"
        elif 25.0 <= imc <= 29.9:
            return "Sobrepeso"
        elif 30.0 <= imc <= 34.9:
            return "Obesidade grau I"
        elif 35.0 <= imc <= 39.9:
            return "Obesidade grau II (severa)"
        else:
            return "Obesidade grau III (mórbida)"
