# Desafio Prático: Calculadora de IMC com Testes Unitários

Este repositório contém a solução para o desafio prático de desenvolvimento e implementação de uma suíte de testes unitários automatizados. O projeto escolhido é uma **Calculadora de Índice de Massa Corporal (IMC)** simples, desenvolvida em Python, com foco em atingir **100% de cobertura** das regras de negócio críticas.

## 🚀 Tecnologias Utilizadas

* **Linguagem:** Python
* **Framework de Teste:** Pytest
* **Ferramenta de Cobertura:** Pytest-Cov

---

## 📋 Regras de Negócio Testadas

O projeto implementa duas funcionalidades principais: o cálculo do IMC e a classificação do resultado, além de validações robustas para os dados de entrada.

### 1. Cálculo do IMC

O cálculo do IMC é feito pela fórmula padrão:

$$\text{IMC} = \frac{\text{Peso} (kg)}{(\text{Altura} (m))^2}$$

### 2. Validação de Entrada (Testes de Exceção)

O sistema exige que os dados de entrada sejam válidos:

* **Peso:** Deve ser um valor positivo $(\text{peso} > 0)$.
* **Altura:** Deve ser um valor positivo $(\text{altura} > 0)$.
* Qualquer valor zero ou negativo levanta uma exceção (`ValueError`).

### 3. Classificação do IMC

A classificação é baseada nas seguintes faixas (Todas as faixas e seus limites foram testados):

| Faixa de IMC | Classificação |
| :---: | :---: |
| Abaixo de $18,5$ | Baixo peso |
| De $18,5$ a $24,9$ | Peso normal |
| De $25,0$ a $29,9$ | Sobrepeso |
| De $30,0$ a $34,9$ | Obesidade grau I |
| De $35,0$ a $39,9$ | Obesidade grau II (severa) |
| $40,0$ e acima | Obesidade grau III (mórbida) |

---

## ⚙️ Como Executar os Testes

Para rodar os testes e gerar o relatório de cobertura, siga os passos abaixo no terminal:

### 1. Clonar o Repositório

```bash
git clone [https://github.com/peterboy842/qa20252-pedro.git](https://github.com/peterboy842/qa20252-pedro.git)
cd qa20252-pedro

### 2. Execução dos Testes e Relatório de Cobertura

Execute o comando a seguir para rodar todos os testes unitários e gerar o relatório de cobertura do módulo `imc_calculator`:

```bash
pytest --cov=imc_calculator

### 3. Dentro do Bloco de Resultado (Contexto do Relatório)

Aqui, ele é colocado **dentro do bloco de código** para mostrar o **contexto** do relatório de cobertura, imitando o que aparece no seu terminal:

```markdown

![Relatório de Cobertura de Testes (100%)](assets/cobertura_100.png)