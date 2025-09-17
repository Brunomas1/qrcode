import qrcode
import base64
import os
import time
import uuid
import threading
from io import BytesIO
from flask import Flask, render_template, request, send_from_directory, url_for, session, redirect
from PIL import Image, UnidentifiedImageError
from flask_babel import Babel, _, get_locale

app = Flask(__name__)

app.secret_key = 'I7EvKDvVO8TjJMUm9PMMyjUABVGW7clF' # Chave de segurança (gerar uma nova)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 2 * 1024 * 1024

app.config['BABEL_DEFAULT_LOCALE'] = 'pt_BR'
app.config['BABEL_DEFAULT_TIMEZONE'] = 'UTC'

def my_get_locale():
    supported_langs = ['pt_BR', 'en', 'es']
    best_match = request.accept_languages.best_match(supported_langs)
    return best_match or 'en'

babel = Babel()

babel.init_app(app, locale_selector=my_get_locale)

@app.context_processor
def inject_locale():
    return dict(get_locale=get_locale)

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def remove_file_after_delay(filepath, delay):
    time.sleep(delay)
    try:
        os.remove(filepath)
        print(f"Arquivo removido: {filepath}")
    except OSError as e:
        print(f"Erro ao remover o arquivo {filepath}: {e}")

def generate_qr_code(data):
    img = qrcode.make(data)
    buf = BytesIO()
    img.save(buf)
    buf.seek(0)
    return base64.b64encode(buf.getvalue()).decode('utf-8')

@app.route('/')
def index():
    qr_code_data = session.pop('qr_code_data', None)
    error_message = session.pop('error_message', None)
    
    return render_template('index.html', qr_code_data=qr_code_data, error_message=error_message)

@app.route('/gerar', methods=['POST'])
def gerar():
    mode = request.form.get('mode')

    if mode == 'text':
        data = request.form.get('data')
        if data:
            session['qr_code_data'] = generate_qr_code(data)
        else:
            session['error_message'] = _("Por favor, insira um texto ou URL.")

    elif mode == 'wifi':
        ssid = request.form.get('ssid')
        password = request.form.get('password')
        security = request.form.get('security')
        
        if ssid:
            wifi_string = f'WIFI:T:{security};S:{ssid};P:{password};;'
            session['qr_code_data'] = generate_qr_code(wifi_string)
        else:
            session['error_message'] = _("O nome da rede (SSID) é obrigatório.")

    elif mode == 'image':
        if 'image' not in request.files or not request.files['image'].filename:
            session['error_message'] = _("Nenhum arquivo selecionado. Por favor, escolha uma imagem.")
            return redirect(url_for('index'))

        file = request.files['image']

        try:
            img = Image.open(file)
            img.verify()
            allowed_formats = ['JPEG', 'PNG', 'GIF']
            if img.format.upper() not in allowed_formats:
                 session['error_message'] = _("Formato de imagem não suportado. Use JPEG, PNG, GIF.")
                 return redirect(url_for('index'))
            file.seek(0)
        except UnidentifiedImageError:
            session['error_message'] = _("O arquivo enviado não é uma imagem válida.")
            return redirect(url_for('index'))
        
        filename = str(uuid.uuid4()) + os.path.splitext(file.filename)[1]
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        image_url = url_for('uploaded_file', filename=filename, _external=True)
        session['qr_code_data'] = generate_qr_code(image_url)

        remover_thread = threading.Thread(target=remove_file_after_delay, args=(filepath, 600))
        remover_thread.start()

    return redirect(url_for('index'))

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(debug=True)