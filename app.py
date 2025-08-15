from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from werkzeug.utils import secure_filename
import os
import uuid
from datetime import datetime
import json

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Allowed file extensions
ALLOWED_EXTENSIONS = {'pdf', 'png', 'jpg', 'jpeg', 'doc', 'docx'}

# In-memory storage for orders (in production, use a database)
orders = {}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['GET', 'POST'])
def upload_document():
    if request.method == 'POST':
        # Check if file was uploaded
        if 'document' not in request.files:
            flash('No file selected', 'error')
            return redirect(request.url)
        
        file = request.files['document']
        if file.filename == '':
            flash('No file selected', 'error')
            return redirect(request.url)
        
        if file and allowed_file(file.filename):
            # Generate unique filename
            filename = secure_filename(file.filename)
            unique_filename = f"{uuid.uuid4().hex}_{filename}"
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
            file.save(file_path)
            
            # Get form data
            customer_name = request.form.get('customer_name', '')
            customer_email = request.form.get('customer_email', '')
            customer_phone = request.form.get('customer_phone', '')
            delivery_address = request.form.get('delivery_address', '')
            city = request.form.get('city', '')
            postal_code = request.form.get('postal_code', '')
            copies = request.form.get('copies', 1)
            special_instructions = request.form.get('special_instructions', '')
            
            # Create order
            order_id = str(uuid.uuid4())[:8].upper()
            order = {
                'id': order_id,
                'filename': filename,
                'file_path': file_path,
                'customer_name': customer_name,
                'customer_email': customer_email,
                'customer_phone': customer_phone,
                'delivery_address': delivery_address,
                'city': city,
                'postal_code': postal_code,
                'copies': int(copies),
                'special_instructions': special_instructions,
                'status': 'pending',
                'created_at': datetime.now().isoformat(),
                'estimated_delivery': None
            }
            
            orders[order_id] = order
            
            flash(f'Order {order_id} created successfully! We will contact you soon.', 'success')
            return redirect(url_for('order_status', order_id=order_id))
        else:
            flash('Invalid file type. Please upload PDF, image, or document files.', 'error')
            return redirect(request.url)
    
    return render_template('upload.html')

@app.route('/order/<order_id>')
def order_status(order_id):
    order = orders.get(order_id)
    if order:
        return render_template('order_status.html', order=order)
    else:
        flash('Order not found', 'error')
        return redirect(url_for('index'))

@app.route('/track')
def track_order():
    return render_template('track_order.html')

@app.route('/api/track/<order_id>')
def api_track_order(order_id):
    order = orders.get(order_id)
    if order:
        return jsonify(order)
    else:
        return jsonify({'error': 'Order not found'}), 404

@app.route('/orders')
def all_orders():
    return render_template('all_orders.html', orders=orders)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=9000)
