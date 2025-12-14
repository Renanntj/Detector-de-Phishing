from imbox import Imbox
import os
from dotenv import load_dotenv
from datetime import date

hoje = date.today()

load_dotenv()
global risco

email = os.getenv('EMAIL')
senha = os.getenv('SENHA')
host = 'imap.gmail.com'
data = date.today().strftime("%d-%b-%Y")
GREEN = "\033[1;32m"
YELLOW = "\033[1;33m"
RED = "\033[1;31m"
RESET = "\033[0m"



def urgencia(assunto):
    global risco
    palavras_urgentes = ["urgente", "imediato", "ação necessária", "atualizar", "verificar", "senha", "segurança",
                         "alerta", "bloqueado", "suspenso", "confirmação"]
    return 3 if any(p in assunto.lower() for p in palavras_urgentes) else 0

def dominio_confiavel(remetente):
    seg_domains = { "paypal.com", "google.com", "apple.com", "outlook.com",
        "icloud.com", "yahoo.com", "bankofamerica.com", "chase.com",
        "wellsfargo.com", "amazon.com", "facebook.com", "microsoft.com",
        "netflix.com", "linkedin.com", "dropbox.com", "mail.shopee.com.br"
    }

    domain = remetente.split("@")[-1].lower()
    return domain in seg_domains

def links(html):
    import re
    score = 0
    links = re.findall(r'http[s]?://\S+', html)
    encurtadores = ["bit.ly", "tinyurl.com", "goo.gl", "ow.ly", "t.co", "is.gd", "buff.ly", "adf.ly"]

    for link in links:
        if any(e in link for e in encurtadores):
            score += 3
        if not link.startswith("https://"):
            score += 5

    return score
def anexos_perigos(anexos):
    extensoes_perigosas = [".exe", ".scr", ".bat", ".cmd", ".js", ".vbs", ".wsf", ".jar", ".com", ".pif", "pdf"]
    score = 0

    for anexo in anexos:
        nome_arquivo = anexo.get('filename', '')
        if nome_arquivo.lower().endswith(tuple(extensoes_perigosas)):
            score += 4

    return score

def falhas(headers):
    score = 0

    for h in headers:
        if (
            "spf" in h.get("Name", "").lower()
            and "fail" in h.get("Value", "").lower()
        ):
            score += 4
            break

    return score


def analisar_email(assunto, html, anexos, headers):
    risco = 0
    risco += urgencia(assunto)
    risco += links(html)
    risco += anexos_perigos(anexos)
    risco += falhas(headers)
    return risco
def print_sus(remetente, assunto):
    import time
    global risco
    resul = True
    risco = analisar_email(assunto, html, anexos, headers)
    time.sleep(1)
    print(f"Analisando e-mail de: {remetente}")
    if risco >= 7:
        print(f"{RED}[ALERTA DE POSSIVEL PHISHING]{RESET} E-mail suspeito detectado!\nEmail: {remetente}\nAssunto: {assunto}")
    else:
        print(f"{GREEN}Email seguro.{RESET}")

with Imbox(host, username=email, password=senha, ssl=True) as imbox:
    for uid, mensagem in imbox.messages(raw='newer_than:1d'):

        risco = 0
        remetente = mensagem.sent_from[0]['email']
        assunto = mensagem.subject
        plain = mensagem.body.get('plain')
        corpo = plain[0] if plain else ""
        html_body = mensagem.body.get('html')
        html = html_body[0] if html_body else ""
        headers = mensagem.headers
        anexos = mensagem.attachments
        if dominio_confiavel(remetente):
            continue
        print_sus(remetente, assunto)
        