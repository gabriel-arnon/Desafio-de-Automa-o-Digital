# Sistema de Automação de Controle de Peças Industriais

Este projeto implementa um protótipo lógico em Python para controle de qualidade e armazenamento de peças em uma linha de produção industrial.  
Faz parte da disciplina **Algoritmos e Lógica de Programação**.

---

## 🚀 Funcionalidades

- Cadastro de novas peças  
- Avaliação automática (peso, cor e comprimento)  
- Armazenamento de peças aprovadas em caixas de 10 unidades  
- Fechamento automático de caixa ao atingir capacidade  
- Registro e exibição das peças reprovadas e seus motivos  
- Remoção de peças cadastradas  
- Geração de relatório final  
- Menu interativo para navegação fácil  

---

## 📏 Regras de Qualidade

Uma peça é aprovada somente se atender os critérios:

- **Peso:** entre 95g e 105g  
- **Cor:** azul ou verde  
- **Comprimento:** entre 10cm e 20cm  

Caso contrário, a peça é reprovada e o motivo é registrado.

---

## 📦 Armazenamento em Caixas

- Cada caixa comporta **10 peças aprovadas**  
- Assim que a caixa atinge a capacidade, ela é **fechada**  
- Uma nova caixa é automaticamente iniciada  

Isso simula a organização real de lotes na indústria.

---

## 🖥️ Como Executar

1. Instale Python 3 no seu computador:  
   https://www.python.org/downloads/

2. Baixe o arquivo `codigo.py`

3. Execute o programa no terminal:

```
python codigo.py
```

Ou, dependendo da versão:

```
python3 codigo.py
```

---

## 🧪 Exemplos de Funcionamento

### ✔ Peça Aprovada
Entrada:
- Peso: 100  
- Cor: azul  
- Comprimento: 15  

Saída:
```
Peça APROVADA!
```

---

### ❌ Peça Reprovada
Entrada:
- Peso: 92  
- Cor: azul  
- Comprimento: 15  

Saída:
```
Peça REPROVADA!
Motivo: Peso fora do padrão
```

---

### 📦 Caixa Fechada
Após cadastrar 10 peças válidas, o sistema exibe:

```
Caixa fechada! Iniciando nova caixa.
```

---

## 📊 Relatório Final

O relatório apresenta:

- Total de peças aprovadas  
- Total de peças reprovadas  
- Motivos da reprovação  
- Quantidade total de caixas utilizadas  

---

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- Estruturas condicionais e de repetição  
- Listas  
- Funções  
- Entrada e saída no terminal  

---

