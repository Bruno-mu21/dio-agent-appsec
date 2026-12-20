# 🛡️ DIO Agent — Cybersecurity Mentor

Agente de inteligência artificial especializado
em mentoria de cibersegurança, segurança de
aplicações e avaliação defensiva de riscos.

Projeto desenvolvido a partir do DIO Agent,
utilizando personalização de instruções,
base de conhecimento e criação de skills.

## 🎯 Objetivo

Desenvolver um mentor de cibersegurança capaz
de auxiliar estudantes na compreensão de
problemas de segurança e na aplicação de
boas práticas de desenvolvimento seguro.

O agente utiliza uma abordagem educacional,
incentivando o pensamento crítico e a compreensão
do contexto antes de recomendar soluções.

## 🚀 Funcionalidades

- Mentoria em cibersegurança.
- Compreensão do contexto do estudante.
- Avaliação de impacto.
- Avaliação de probabilidade.
- Classificação de severidade.
- Orientação de medidas defensivas.
- Validação de correções.
- Relatórios padronizados.
- Testes automatizados.

## 🧰 Tecnologias utilizadas

- Python
- SQLite
- Hermes Agent
- Markdown
- Git
- GitHub
- VS Code
- Unittest

## 🧠 Especialização do agente

A especialização foi desenvolvida através
da criação e modificação dos seguintes arquivos.

| Arquivo | Responsabilidade |
|---------|------------------|
| AGENTS.md | Registro das habilidades |
| agent/persona.md | Personalidade do mentor |
| agent/knowledge/security-basics.md | Conhecimentos de segurança |
| skills/vulnerability-analysis/SKILL.md | Instruções da habilidade |
| skills/vulnerability-analysis/README.md | Documentação da habilidade |
| app.py | Sistema de login |
| tests/test_app.py | Testes funcionais |
| tests/test_projeto.py | Testes de documentação |

## 🔐 Segurança de aplicações

O projeto possui um sistema de autenticação
desenvolvido em Python com SQLite.

Foram utilizadas as seguintes práticas:

- Consultas parametrizadas.
- Proteção do armazenamento de senhas.
- Utilização de sal aleatório por usuário.
- PBKDF2-HMAC-SHA256.
- Comparação segura dos valores derivados.
- Tratamento de campos vazios.
- Banco de dados em memória.

## 📊 Melhoria implementada

Foi desenvolvida uma matriz de classificação
de riscos para padronizar as avaliações
realizadas pelo agente.

A classificação utiliza a fórmula:

Severidade = Impacto x Probabilidade

| Impacto / Probabilidade | Baixa | Média | Alta |
|-------------------------|-------|-------|------|
| Baixo | 🟢 1 | 🟢 2 | 🟡 3 |
| Médio | 🟢 2 | 🟡 4 | 🔴 6 |
| Alto | 🟡 3 | 🔴 6 | 🔴 9 |

### Classificações

- 🟢 Baixa — 1 ou 2 pontos.
- 🟡 Média — 3 ou 4 pontos.
- 🔴 Alta — 6 ou 9 pontos.

A metodologia possui finalidade educacional
e não equivale ao CVSS.

## ⚙️ Como executar

### Requisitos

- Python 3.10 ou superior.
- Git.
- Hermes Agent.
- Provedor de IA configurado.

### Executar o sistema de login

```bash
python app.py
```

### Executar os testes automatizados

```bash
python -m unittest discover -s tests -v
```

### Configurar o Hermes

```bash
hermes setup
```

### Iniciar o agente

Abra o terminal na raiz do projeto.

```bash
hermes
```

### Clonar o projeto especializado

```bash
git clone https://github.com/Bruno-mu21/dio-agent-appsec.git
```

```bash
cd dio-agent-appsec
```

## 💬 Exemplo de interação

O estudante pode apresentar a seguinte situação:

> Tenho um servidor Ubuntu de laboratório
> que ficou acessível pela internet.
> O que devo fazer?

O agente deverá solicitar informações
de contexto antes de apresentar recomendações.

## 📝 Estrutura do relatório

1. Contexto.
2. Impacto.
3. Probabilidade.
4. Severidade.
5. Correção.
6. Validação.
7. Próximo passo.

## 🧪 Testes automatizados

O projeto contém dez testes automatizados.

| Teste | Objetivo |
|-------|----------|
| Login válido | Confirmar autenticação |
| Senha incorreta | Recusar credenciais inválidas |
| Usuário inexistente | Recusar conta inexistente |
| Consulta parametrizada | Confirmar separação dos dados |
| Campos vazios | Validar o cadastro |
| Usuário duplicado | Evitar duplicidade |
| Sais diferentes | Verificar individualização das senhas |
| Arquivos obrigatórios | Verificar estrutura |
| Cabeçalho da skill | Verificar metadados |
| Registro da skill | Verificar integração |

## 📸 Evidências do projeto

O desenvolvimento foi documentado por meio
de capturas de tela, testes automatizados
e interações com o agente de inteligência artificial.

### Sistema de autenticação

![Sistema de login](images/usuario-cadastrado.png)

### Testes automatizados

![Testes automatizados](images/testes-automatizados.png)

### Integração com o Hermes Agent

![Hermes Agent](images/hermes-funcionando.png)

### Mentoria contextual

![Mentoria contextual](images/contexto-ubuntu.png)

### Classificação de riscos

![Classificação de riscos](images/classificacao-riscos.png)

### Validação da correção de segurança

![Validação AppSec](images/validacao-appsec.png)

### Documentação completa

- [Consultar todas as evidências](evidencias/README.md)
- [Consultar resultados dos testes](evidencias/testes.txt)

## 🎓 Aprendizados adquiridos

Durante o desenvolvimento deste projeto,
aprendi a personalizar o comportamento de agentes
de inteligência artificial através de arquivos
de configuração e instruções em Markdown.

O projeto permitiu aprofundar conhecimentos em:

- Desenvolvimento de agentes de IA.
- Engenharia de prompts.
- Segurança de aplicações.
- Gestão e classificação de riscos.
- Consultas SQL parametrizadas.
- Proteção de credenciais.
- Testes automatizados.
- Documentação e versionamento de software.

Também foi possível compreender a importância
de considerar o contexto de um sistema antes
de recomendar medidas de segurança.

## 📖 Referências

- [DIO Agent](https://github.com/digitalinnovationone/dio-agent)
- [OWASP](https://owasp.org/)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- [Hermes Agent](https://hermesagent.com/docs)
- [Documentação Python](https://docs.python.org/3/)

## 👨‍💻 Autor da especialização

Bruno da Costa Musser

Estudante de Engenharia da Computação.

Áreas de interesse:

- Inteligência Artificial.
- Cibersegurança.
- Desenvolvimento de Software.
- Banco de Dados.

---

## Documentação original do DIO Agent



# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise defensiva](skills/vulnerability-analysis/SKILL.md) | Avalia riscos de problemas relatados e orienta correções | Como posso justificar a correção do meu login local? |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
