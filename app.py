from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)

# 🔐 CONFIGURACIÓN SALESFORCE
CLIENT_ID = 'TU_CLIENT_ID'
CLIENT_SECRET = 'TU_CLIENT_SECRET'
USERNAME = 'TU_USUARIO'
PASSWORD = 'TU_PASSWORD'
SECURITY_TOKEN = 'TU_TOKEN'

LOGIN_URL = 'https://login.salesforce.com/services/oauth2/token'
# Si es sandbox usa:
# LOGIN_URL = 'https://test.salesforce.com/services/oauth2/token'

# 🌐 Página HTML simple
login_page = """
<h2>Login Salesforce</h2>
<form method="post">
    <button type="submit">Probar Login</button>
</form>
{% if message %}
<p>{{ message }}</p>
{% endif %}
"""

@app.route('/', methods=['GET', 'POST'])
def login():
    message = ""

    if request.method == 'POST':
        payload = {
            'grant_type': 'password',
            'client_id': CLIENT_ID,
            'client_secret': CLIENT_SECRET,
            'username': USERNAME,
            'password': PASSWORD + SECURITY_TOKEN
        }

        response = requests.post(LOGIN_URL, data=payload)

        if response.status_code == 200:
            message = "✅ Login exitoso en Salesforce"
        else:
            message = "❌ Error: " + str(response.json())

    return render_template_string(login_page, message=message)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)



# python app.py
