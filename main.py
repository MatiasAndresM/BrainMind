from flask import Flask, render_template, request
from flask_mail import Mail, Message

# Creamos la app Flask
app = Flask(__name__)

# === CONFIGURACIÓN DE FLASK-MAIL (correo principal) ===
#app.config['MAIL_SERVER'] = 'smtp.gmail.com'
#app.config['MAIL_PORT'] = 465
#app.config['MAIL_USE_SSL'] = True
#app.config['MAIL_USERNAME'] = 'deepbrainmind@gmail.com'
#app.config['MAIL_PASSWORD'] = 'hvwy ozcf msys fwdm'

# Inicializamos Flask-Mail con la app
#mail = Mail(app)



# =========================
# FUNCIÓN DE PRUEBA DE EMAIL
# =========================
#def sendTestEmail():
    # Crea un email simple de prueba
#    msg = Message(
#        "Envio de email",
#        sender="info@brainmai.com",
#        recipients=["info@brainmai.com", "info@brainmai.com"]
#    )

    # Envía el mail
#    mail.send(msg)



# =====================================
# FUNCIÓN PARA FORMULARIO DE CONTACTO
# =====================================
#def sendContactForm(result):
    # Crea el mail que se envía cuando alguien completa el formulario
#    msg = Message(
#        "Contacto de web BrainMind",
#        sender="info@brainmai.com",
#        recipients=["info@brainmai.com", "info@brainmai.com"]
#    )

    # Cuerpo del email usando los datos del formulario
#    msg.body = """
#    Hola,

#    Recibiste un nuevo correo de un cliente.

#    Name: {}
#    Email: {}
#    Enterprise: {}
#    Industry: {}
#    Scale: {}

#    Saludos
#    """.format(
#        result['name'],
#        result['email'],
#       result['enterprise'],
#       result['industry'],
#        result['scale']
#    )

    # Envía el mail
#    mail.send(msg)



# =========
# RUTAS WEB
# =========

@app.route("/")
def index():
    # Renderiza la home
    return render_template("index.html")

@app.route("/brainmind")
def brainmind():
    # Página BrainMind
    return render_template("brainmind.html")



# ==========================
# RUTA DEL FORMULARIO CONTACT
# ==========================
#@app.route("/contact", methods=["GET", "POST"])
#def contact():

    # Si el formulario se envía por POST
#    if request.method == 'POST':
#        result = {}
        
        # Tomamos los datos del formulario HTML
#        result['name'] = request.form['name']
#        result['email'] = request.form['email'].replace(' ', '').lower()
#        result['enterprise'] = request.form['enterprise']
#        result['industry'] = request.form['industry']
#        result['scale'] = request.form['scale']

        # Llamamos a la función que envía el mail
#        sendContactForm(result)

        # Variable para mostrar mensaje de éxito en la web
#        success = True

    # Volvemos a renderizar la home con success
#    return render_template('index.html', success=success)


# Arranca el servidor Flask
app.run(debug=True)
