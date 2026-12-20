# Evidências do Projeto

Esta pasta reúne as evidências das atividades
realizadas durante o desenvolvimento do DIO Agent
especializado em cibersegurança.

## 1. Sistema de login

Registro da execução do sistema de login
desenvolvido em Python com SQLite.

## 2. Consultas parametrizadas

Demonstração da separação entre instruções SQL
e dados fornecidos pelo usuário.

## 3. Mentoria em cibersegurança

Registro da interação com o agente especializado
durante um cenário educacional.

## 4. Avaliação de riscos

Demonstração da classificação de impacto,
probabilidade e severidade.

## 5. Testes automatizados

Registro dos resultados dos testes realizados
com a biblioteca unittest.

## 6. Considerações

Os exercícios utilizam dados fictícios e
ambientes locais de laboratório.

As evidências devem conter somente resultados
efetivamente obtidos durante as atividades.

## 7. Capturas de tela

### Cadastro de usuário

Execução do sistema de cadastro desenvolvido
em Python com SQLite.

![Cadastro de usuário](../images/usuario-cadastrado.png)

### Testes automatizados

Execução dos dez testes automatizados utilizando
a biblioteca unittest.

![Testes automatizados](../images/testes-automatizados.png)

### Integração com o Hermes Agent

Reconhecimento do DIO Agent, de sua missão
e das habilidades disponíveis.

![Hermes funcionando](../images/hermes-funcionando.png)

## 8. Resultados dos testes

Os dez testes automatizados foram executados
com sucesso.

- Total de testes: 10
- Testes aprovados: 10
- Testes reprovados: 0

[Consultar resultados completos](testes.txt)

## 9. Validação da mentoria contextual

Foi utilizado um cenário educacional envolvendo
um servidor Ubuntu de laboratório com exposição
não intencional à internet.

O objetivo do experimento foi verificar se o
agente solicita informações de contexto antes
de apresentar recomendações técnicas.

![Mentoria contextual](../images/contexto-ubuntu.png)

## 10. Avaliação e classificação de riscos

O segundo momento do experimento apresentou
informações adicionais sobre o ambiente,
os dados envolvidos e os controles de acesso.

O objetivo foi avaliar a utilização da matriz
de classificação de riscos desenvolvida
para o projeto.

### Critérios avaliados

- Compreensão do contexto.
- Classificação de impacto.
- Classificação de probabilidade.
- Cálculo da severidade.
- Orientação de medidas defensivas.
- Critérios de validação.
- Verificação do aprendizado.

![Classificação de riscos](../images/classificacao-riscos.png)

## 11. Validação da correção do sistema de login

O exercício original apresentou um problema
relacionado à construção de consultas SQL
por concatenação de dados.

A implementação desenvolvida utiliza consultas
parametrizadas para separar as instruções SQL
dos valores fornecidos pelo usuário.

### Mecanismos implementados

- Consultas SQL parametrizadas.
- Banco SQLite em memória.
- PBKDF2-HMAC-SHA256.
- Sal aleatório individual.
- Comparação dos valores derivados das senhas.
- Testes automatizados.

### Referências técnicas

- CWE-89 — SQL Injection.
- MITRE ATT&CK — T1190, considerando seu contexto de aplicação.
- OWASP — SQL Injection Prevention.
- Documentação oficial do SQLite para Python.

### Evidência da mentoria

![Validação AppSec](../images/validacao-appsec.png)

### Arquivos relacionados

- [Aplicação Python](../app.py)
- [Testes da aplicação](../tests/test_app.py)
- [Testes da documentação](../tests/test_projeto.py)
- [Resultados dos testes](testes.txt)

## 12. Ambiente utilizado

| Recurso | Tecnologia |
|---|---|
| Sistema operacional principal | Windows 8.1 |
| Máquina virtual | Kali Linux |
| Virtualização | Oracle VirtualBox |
| Editor | Visual Studio Code |
| Harness | Hermes Agent |
| Provedor | OpenAI Codex |
| Modelo configurado | GPT-6.3 Astra |
| Linguagem | Python |
| Banco de dados | SQLite |
| Versionamento | Git e GitHub |

## 13. Considerações sobre a validação

Os experimentos possuem finalidade educacional
e utilizam situações fictícias e dados de laboratório.

Os testes automatizados verificam comportamentos
específicos da aplicação e a estrutura dos documentos.

As interações com o agente permitem avaliar
a aplicação das instruções definidas na persona,
na base de conhecimento e na skill personalizada.