import pandas as pd
import random
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from dotenv import load_dotenv
import os

# Cargar variables del archivo .env
load_dotenv()

EMAIL = os.getenv("EMAIL")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

# ============================
#   LEER EXCEL
# ============================

df = pd.read_excel("prueba.xlsx")

# Se esperan estas columnas:
# Nombre | Correo | Preferencias

nombres = df["Nombre"].tolist()
correos = df["Correo"].tolist()
preferencias = df["Preferencias"].tolist()

# Crear lista de personas
personas = list(zip(nombres, correos, preferencias))

# ============================
#   GENERAR ASIGNACIONES
# ============================

asignados = personas.copy()

while True:
    random.shuffle(asignados)
    # Verificar que nadie se asigne a sí mismo
    if all(p[0] != a[0] for p, a in zip(personas, asignados)):
        break

# ============================
#   PLANTILLA HTML
# ============================

html_template = """
<html>
  <body style="font-family: Arial, sans-serif; background-color: #fafafa; padding: 20px;">
    <div style="max-width: 500px; margin: auto; background: white; padding: 20px; border-radius: 10px;">
      <h2 style="color: #d62828; text-align: center;">🎅 Amigo Secreto 🎁</h2>

      <p>¡Hola!</p>

      <p>Te tocó <strong>{asignado}</strong> 🎉</p>

      <p><strong>Preferencias de esta persona:</strong></p>
      <p style="background:#f1f1f1; padding:10px; border-radius:5px;">
        {preferencias}
      </p>

      <p>💰 <strong>Recuerda que el máximo son 15.000 colones.</strong></p>

      <br>
    </div>
  </body>
</html>
"""


# ============================
#   FUNCIÓN PARA ENVIAR CORREOS
# ============================

def enviar_correo(destinatario, asunto, html):
    msg = MIMEMultipart()
    msg["From"] = EMAIL
    msg["To"] = destinatario
    msg["Subject"] = asunto

    msg.attach(MIMEText(html, "html"))

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(EMAIL, EMAIL_PASSWORD)
            smtp.send_message(msg)
        print(f"Correo enviado a {destinatario}")
    except Exception as e:
        print(f"Error al enviar a {destinatario}: {e}")


# ============================
#   ENVIAR TODOS LOS CORREOS
# ============================

for (nombre, correo, pref), (asig_nombre, _, asig_pref) in zip(personas, asignados):
    cuerpo = html_template.format(
        asignado=asig_nombre,
        preferencias=asig_pref
    )
    enviar_correo(
        destinatario=correo,
        asunto="🎁 Tu Amigo Secreto está listo 🎄",
        html=cuerpo
    )

print("Proceso completado.")