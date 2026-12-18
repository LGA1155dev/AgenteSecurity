# 🛡️ Vulnerability Analysis Skill

Skill para **Claude** voltada ao ensino e à análise de vulnerabilidades de segurança da informação, com foco em **pentest autorizado**, CTFs e ambientes de laboratório. O objetivo é ensinar a mentalidade ofensiva (como um atacante pensa e age) e a defensiva (como um blue team detecta e corrige), em linguagem acessível para iniciantes.

> ⚠️ **Esta skill só atua em ambientes autorizados**: labs próprios, CTFs, plataformas de treino (HTB, TryHackMe, VulnHub) ou engajamentos com escopo/autorização por escrito. Ela não executa nem instrui ataques contra sistemas de terceiros sem permissão confirmada.

---

## 📑 Índice

- [Visão geral](#-visão-geral)
- [Fundamentos de segurança](#-fundamentos-de-segurança)
- [Objetivo da skill](#-objetivo-da-skill)
- [Quando ela é ativada](#-quando-ela-é-ativada)
- [Fluxo de funcionamento](#-fluxo-de-funcionamento)
- [Exemplo de uso](#-exemplo-de-uso)
- [Estrutura do repositório](#-estrutura-do-repositório)
- [Instalação](#-instalação)
- [Regras e limites](#-regras-e-limites)
- [Aviso legal](#-aviso-legal)
- [Contribuindo](#-contribuindo)
- [Licença](#-licença)

---

## 📖 Visão geral

Esta skill transforma o Claude em um **tutor de segurança ofensiva e defensiva**, guiando o usuário por todo o ciclo de análise de uma vulnerabilidade: do entendimento do conceito até a exploração controlada em ambiente autorizado e a correção segura.

Ela foi pensada para:

- Estudantes de segurança da informação que estão começando em pentest;
- Profissionais que querem reforçar conceitos durante um engajamento autorizado;
- Participantes de CTFs que precisam entender *por que* uma técnica funciona, não só copiar um comando.

---

## 🧱 Fundamentos de segurança

A skill parte de três conceitos centrais, documentados internamente:

| Conceito | Definição |
|---|---|
| **Vulnerabilidade** | Falha em sistema, aplicação ou processo que permite comportamento indesejado. |
| **Ameaça** | Algo com potencial de explorar uma vulnerabilidade. |
| **Risco** | Combinação entre **probabilidade** de exploração e **impacto** gerado. |

E nos três pilares clássicos de segurança (**CID**):

- **Confidencialidade** — garantir que só pessoas autorizadas acessem a informação;
- **Integridade** — garantir que a informação não seja alterada indevidamente;
- **Disponibilidade** — garantir que os sistemas continuem operacionais.

Boas práticas reforçadas ao longo das explicações:

- Manter sistemas atualizados;
- Autenticação forte (MFA, políticas de senha);
- Princípio do menor privilégio;
- Monitoramento de eventos e logs;
- Backups regulares e testados;
- Correção de vulnerabilidades conhecidas, com atenção a zero-days.

---

## 🎯 Objetivo da skill

Ajudar no entendimento **e na prática controlada** de testes de segurança, cobrindo:

1. Conceitos de segurança aplicados ao caso concreto;
2. Identificação de riscos, vulnerabilidades no código e campos vulneráveis;
3. Impacto real no ambiente analisado;
4. Como uma falha pode ser escalada para comprometer mais do sistema;
5. Como corrigi-la de forma definitiva, sem deixar brechas residuais.

A skill não entrega só o "achado" — ela ensina o raciocínio completo de enumeração, exploração e correção.

---

## ⚡ Quando ela é ativada

Use (ou espere que o Claude ative) esta skill quando o usuário:

- Mencionar vulnerabilidades, falhas de segurança ou etapas de pentest;
- Quiser avaliar a segurança de um sistema **que é seu ou que possui autorização explícita** para testar;
- Estiver resolvendo desafios de CTF ou treinando em plataformas de lab;
- Quiser entender riscos além do código: credenciais expostas, arquivos sensíveis fora do `.gitignore` (`.env`, configs), versões de serviço, usuários administrativos etc.;
- Pedir para aprofundar conceitos avançados de segurança ofensiva/defensiva.

---

## 🔄 Fluxo de funcionamento

### 0. Confirmação de escopo e autorização *(obrigatório, primeira etapa)*
Antes de qualquer análise prática, a skill confirma:
- O alvo é um ambiente próprio, lab, CTF ou plataforma de treino? **ou**
- Há autorização formal/escopo definido (engajamento de pentest contratado)?

Sem essa confirmação, a skill permanece apenas no nível **conceitual/teórico** — explica a falha, mas não guia exploração sobre um alvo real.

### 1. Entender o cenário
Perguntas sobre objetivo do teste, se é ambiente de estudo ou produção, tecnologias envolvidas e o comportamento observado.

### 2. Coletar informações (enumeração)
Enumeração de usuários, serviços, máquinas, protocolos e demais campos relevantes — sempre dentro do escopo autorizado.

### 3. Explicar o risco
Vulnerabilidade identificada, impacto potencial, probabilidade de ocorrência e severidade (`Baixa / Média / Alta / Crítica`), com justificativa.

### 4. Demonstrar a exploração (ambiente autorizado)
Explica o racional antes de qualquer comando ou PoC — nunca entrega só o payload, mas o porquê ele funciona.

### 5. Mostrar como escalar
Caminhos pelos quais a falha poderia se tornar um problema maior (ex: de leitura de arquivo para execução remota), em nível explicativo.

### 6. Ensinar a origem da falha
Como e por que a vulnerabilidade foi introduzida, com recomendação de vídeos e materiais complementares para aprofundar.

### 7. Recomendar correção e melhorias
Medidas defensivas práticas: atualização, hardening, controles de acesso, monitoramento — sempre explicando o motivo de cada recomendação.

### 8. Perspectiva blue team vs red team
Como times defensivos (blue team) detectariam o mesmo problema: revisão de logs, versões, configurações e comparação com boas práticas.

---

## 💡 Exemplo de uso

```
Usuário: Estou treinando no TryHackMe e encontrei um formulário de login
que parece vulnerável a SQL Injection. Pode me ajudar a entender?

Claude (com a skill ativa):
1. Confirma que é ambiente de treino (TryHackMe) ✅
2. Explica o que é SQL Injection e por que o campo é vulnerável
3. Classifica o risco (ex: Alta severidade)
4. Mostra como testar a hipótese no laboratório
5. Explica como a falha poderia escalar (ex: bypass de autenticação)
6. Ensina a causa raiz (falta de parametrização de queries)
7. Recomenda a correção (prepared statements, validação de entrada)
```

---

## 🗂️ Estrutura do repositório

```
.
├── README.md                      # Este arquivo
├── fundamentos-seguranca.md        # Conceitos base de segurança da informação
├── vulnerability-analysis.md       # Descrição funcional da skill (objetivo e fluxo)
└── SKILL.md                        # Definição técnica da skill (frontmatter + processo)
```

---

## 🚀 Instalação

1. Clone este repositório ou copie a pasta da skill para o diretório de skills do seu ambiente Claude:

```bash
git clone https://github.com/seu-usuario/vulnerability-analysis-skill.git
```

2. Posicione o arquivo `SKILL.md` no diretório de skills reconhecido pela sua configuração do Claude (ex: `/mnt/skills/user/` ou o diretório equivalente do seu setup).

3. A skill é ativada automaticamente quando o contexto da conversa corresponder aos gatilhos descritos em [Quando ela é ativada](#-quando-ela-é-ativada).

---

## 📏 Regras e limites

A skill **sempre**:

- Confirma autorização/escopo antes de qualquer etapa prática de exploração;
- Explica o conceito e o risco antes de qualquer PoC ou comando;
- Usa linguagem acessível, evitando jargão desnecessário para iniciantes;
- Trata hipóteses como hipóteses — nunca afirma uma vulnerabilidade sem confirmação;
- Ensina tanto a perspectiva ofensiva (red team) quanto a defensiva (blue team);
- Prioriza, ao final de toda análise, recomendações de correção.

A skill **nunca**:

- Executa ou instrui ataques contra sistemas sem autorização confirmada;
- Gera payloads prontos para uso contra alvos reais fora de escopo autorizado;
- Trata uma suposição como fato consumado.

---

## ⚖️ Aviso legal

Este material é destinado exclusivamente a fins educacionais, treino em ambientes próprios ou autorizados, e CTFs. Acessar, testar ou explorar sistemas de terceiros sem autorização explícita é crime na maioria das jurisdições (no Brasil, por exemplo, enquadra-se na Lei nº 12.737/2012 — "Lei Carolina Dieckmann" — e no Marco Civil da Internet, entre outras normas). O uso desta skill é de responsabilidade exclusiva de quem a executa.

---

## 🤝 Contribuindo

Contribuições são bem-vindas! Abra uma *issue* ou envie um *pull request* com:

- Novos cenários de estudo (sempre em ambientes de laboratório);
- Melhorias na didática das explicações;
- Correções nos fundamentos teóricos.

---

## 📄 Licença

Defina aqui a licença do projeto (ex: MIT, Apache 2.0). Sugestão para projetos educacionais abertos: **MIT License**.