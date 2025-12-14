# 🛡️ Analisador de E-mails de Phishing em Python

Projeto desenvolvido em Python com o objetivo de identificar **possíveis tentativas de phishing** a partir da análise automática de e-mails recebidos via IMAP.

O sistema avalia múltiplos fatores de risco comuns em ataques de engenharia social, atribuindo uma pontuação e alertando o usuário quando um e-mail é considerado suspeito.

---

## 🚀 Funcionalidades

- Conexão direta com e-mail via **IMAP**
- Leitura automática de e-mails recentes
- Análise de risco baseada em múltiplos critérios
- Detecção de padrões comuns de phishing
- Alerta visual no terminal para e-mails suspeitos

---

## 🔍 Critérios de Análise de Risco

O e-mail é analisado com base nos seguintes fatores:

- **Palavras de urgência no assunto**
  - Ex: "urgente", "ação necessária", "senha", "conta bloqueada"
- **Links suspeitos**
  - URLs sem HTTPS
  - Uso de encurtadores (bit.ly, tinyurl, etc.)
- **Anexos perigosos**
  - Extensões como `.exe`, `.bat`, `.js`, `.vbs`, `.jar`, entre outras
- **Falhas de autenticação**
  - SPF Fail nos headers do e-mail
- **Domínio do remetente**
  - Ignora automaticamente domínios confiáveis conhecidos

---

## 🧠 Lógica de Pontuação

Cada critério soma pontos de risco.  
Se a pontuação final atingir um valor elevado, o e-mail é marcado como:

🚨 **Possível tentativa de phishing**

Caso contrário, o e-mail é considerado seguro.

---

## 🛠️ Tecnologias Utilizadas

- Python 3
- IMAP (Imbox)
- Regex
- dotenv
- SMTP/IMAP Headers Analysis

---

## 📦 Bibliotecas Necessárias

```bash
pip install imbox python-dotenv
```

---

## ⚙️ Configuração

Crie um arquivo `.env` na raiz do projeto com:

```env
EMAIL=seu_email@gmail.com
SENHA=sua_senha_ou_app_password
```

> ⚠️ Recomendado usar **App Password** do Gmail.

---

## ▶️ Execução

```bash
python main.py
```

O script irá analisar os e-mails recebidos nas últimas 24 horas.

---

## 📌 Observações

- Este projeto é educacional e voltado para estudos em **Programação**
- Pode ser expandido com:
  - Machine Learning
  - NLP avançado
  - Dashboard
  - Integração com SIEM

---

## 👨‍💻 Autor

Renan Alves de França  
