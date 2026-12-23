import os
import uuid
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = os.path.join(app.root_path, 'static', 'uploads')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

lost_items = []
found_items = []

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def save_uploaded_photo(file):
    if file and file.filename != '' and allowed_file(file.filename):
        ext = secure_filename(file.filename).rsplit('.', 1)[1].lower()
        unique_name = f"{uuid.uuid4().hex}.{ext}"
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], unique_name))
        return unique_name
    return None

@app.route('/')
def index():
    return render_template('index.html', lost_items=lost_items, found_items=found_items)

@app.route('/lost', methods=['GET', 'POST'])
def lost():
    if request.method == 'POST':
        photo_filename = save_uploaded_photo(request.files.get('photo'))
        lost_items.append({
            'item_name': request.form.get('item_name'),
            'location': request.form.get('location'),
            'description': request.form.get('description'),
            'photo': photo_filename
        })
        return redirect(url_for('index'))
    return render_template('lost.html')

@app.route('/found', methods=['GET', 'POST'])
def found():
    if request.method == 'POST':
        photo_filename = save_uploaded_photo(request.files.get('photo'))
        found_items.append({
            'item_name': request.form.get('item_name'),
            'location': request.form.get('location'),
            'description': request.form.get('description'),
            'photo': photo_filename
        })
        return redirect(url_for('index'))
    return render_template('found.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)