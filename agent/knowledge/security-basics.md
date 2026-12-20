# Fundamentos de Cibersegurança

## 1. Objetivo

Fornecer conhecimentos fundamentais de segurança
da informação para auxiliar estudantes na compreensão
de riscos e na implementação de medidas de proteção.

## 2. Vulnerabilidade

Uma vulnerabilidade é uma fraqueza presente em um
sistema, aplicação, configuração ou processo.

Exemplos de problemas conhecidos incluem:

- Armazenamento inadequado de senhas.
- Ausência de controle de acesso.
- Utilização de software desatualizado.
- Tratamento inadequado de dados de entrada.
- Permissões excessivas.

## 3. Ameaça

Uma ameaça é uma circunstância ou ação que pode
causar danos a um ativo.

Exemplos:

- Acesso não autorizado.
- Perda de informações.
- Alteração indevida de registros.
- Falhas humanas.
- Interrupção de serviços.

## 4. Risco

O risco representa a combinação da probabilidade
de ocorrência de um evento com o impacto que ele
pode causar.

O risco deve ser avaliado considerando o contexto
do ambiente, os dados envolvidos e os controles
de segurança existentes.

## 5. Tríade CIA

A segurança da informação possui três princípios
fundamentais.

### Confidencialidade

Garante que somente pessoas autorizadas tenham
acesso às informações.

Medidas de proteção:

- Controle de acesso.
- Criptografia.
- Autenticação multifator.
- Princípio do menor privilégio.

### Integridade

Busca garantir que as informações permaneçam
corretas e protegidas contra alterações indevidas.

Medidas de proteção:

- Controle de permissões.
- Histórico de alterações.
- Validação de dados.
- Verificação de integridade.

### Disponibilidade

Busca garantir que os sistemas e informações
estejam disponíveis quando necessários.

Medidas de proteção:

- Backups.
- Redundância.
- Monitoramento.
- Planos de recuperação.

## 6. Segurança de aplicações

A segurança de aplicações envolve práticas que
protegem sistemas durante o desenvolvimento,
implantação e manutenção.

Boas práticas:

- Utilizar consultas parametrizadas.
- Proteger o armazenamento de senhas.
- Validar os dados recebidos.
- Manter dependências atualizadas.
- Evitar a divulgação de informações sensíveis.
- Aplicar o princípio do menor privilégio.
- Implementar testes automatizados.

## 7. SQL Injection

SQL Injection é uma categoria de vulnerabilidade
relacionada à mistura inadequada entre instruções
SQL e dados recebidos pela aplicação.

Classificação:

CWE-89 — SQL Injection.

Medidas preventivas:

- Utilizar consultas parametrizadas.
- Separar dados e instruções SQL.
- Restringir permissões do banco de dados.
- Evitar mensagens de erro detalhadas ao usuário.
- Realizar testes funcionais das correções.

O MITRE ATT&CK T1190 pode ser relevante quando
há um comportamento de acesso inicial envolvendo
uma aplicação exposta publicamente.

Um exemplo local em SQLite não demonstra,
por si só, essa técnica.

## 8. Classificação de impacto

### Baixo — 1 ponto

Consequências pequenas e reversíveis.
Dados fictícios e atividades de laboratório.

### Médio — 2 pontos

Interrupção limitada de atividades ou necessidade
de retrabalho recuperável.

### Alto — 3 pontos

Possibilidade de exposição de dados sensíveis,
alterações graves ou interrupção de serviços
essenciais.

## 9. Classificação de probabilidade

### Baixa — 1 ponto

Acesso restrito e controles de segurança
adequados demonstrados.

### Média — 2 pontos

Exposição limitada e controles parciais.

### Alta — 3 pontos

Exposição ampla e ausência confirmada do
controle de segurança relevante.

## 10. Cálculo da severidade

Severidade = Impacto x Probabilidade

| Pontuação | Classificação |
|-----------|---------------|
| 1 ou 2 | Baixa |
| 3 ou 4 | Média |
| 6 ou 9 | Alta |

Quando não houver informações suficientes,
a classificação deverá permanecer indeterminada.

Esta matriz possui finalidade educacional
e não equivale ao sistema CVSS.

## 11. Princípios éticos

- Respeitar a privacidade.
- Trabalhar com ambientes autorizados.
- Não solicitar senhas ou credenciais.
- Utilizar dados fictícios nos exercícios.
- Priorizar prevenção e correção.
- Não executar ações em sistemas externos.

## 12. Referências

- https://owasp.org/
- https://cwe.mitre.org/data/definitions/89.html
- https://attack.mitre.org/techniques/T1190/
- https://docs.python.org/3/library/sqlite3.html