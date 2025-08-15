# PhotoCopy Pro - Document Photocopy & Delivery Service

A modern web application built with Python Flask for managing document photocopy orders and delivery services. Users can upload documents, specify delivery addresses, and track their orders in real-time.

## Features

### 🚀 Core Functionality
- **Document Upload**: Support for PDF, images, and document files (max 16MB)
- **Order Management**: Complete order lifecycle from submission to delivery
- **Address Management**: Comprehensive delivery address collection
- **Order Tracking**: Real-time order status updates and tracking
- **Responsive Design**: Modern, mobile-friendly user interface

### 🎨 User Experience
- **Drag & Drop**: Intuitive file upload with drag and drop support
- **Modern UI**: Beautiful gradient design with glassmorphism effects
- **Real-time Updates**: Live order status tracking
- **Mobile Responsive**: Optimized for all device sizes

### 🔧 Technical Features
- **File Validation**: Secure file type and size validation
- **Unique Order IDs**: Auto-generated order tracking numbers
- **Session Management**: Secure user session handling
- **API Endpoints**: RESTful API for order tracking

## Tech Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Styling**: Custom CSS with modern design patterns
- **Icons**: Font Awesome 6.0
- **File Handling**: Werkzeug for secure file uploads
- **Data Storage**: In-memory storage (configurable for production)

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd photocopy-pro
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
python app.py
```

The application will start on `http://localhost:5000`

## Project Structure

```
photocopy-pro/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── templates/            # HTML templates
│   ├── base.html         # Base template with navigation
│   ├── index.html        # Home page
│   ├── upload.html       # Document upload form
│   ├── order_status.html # Order details and status
│   ├── track_order.html  # Order tracking interface
│   └── all_orders.html   # Admin view of all orders
└── uploads/              # Document storage directory (auto-created)
```

## Usage Guide

### For Customers

1. **Home Page**: Navigate to the homepage to learn about services
2. **Upload Document**: Click "Upload Document Now" to submit a new order
3. **Fill Form**: Complete the form with your details and document
4. **Submit Order**: Upload your document and submit the order
5. **Track Order**: Use the order ID to track your order status

### For Administrators

1. **View All Orders**: Navigate to "All Orders" to see all submissions
2. **Update Status**: Click "Update Status" to change order status
3. **Order Details**: View complete order information and customer details
4. **Status Management**: Update order status through the modal interface

## API Endpoints

### Order Tracking
- `GET /api/track/<order_id>` - Get order details by ID
- Returns JSON with order information or error message

### Order Management
- `GET /` - Home page
- `GET /upload` - Document upload form
- `POST /upload` - Submit new order
- `GET /order/<order_id>` - View order status
- `GET /track` - Order tracking interface
- `GET /orders` - View all orders (admin)

## File Upload Support

### Supported Formats
- **Documents**: PDF, DOC, DOCX
- **Images**: PNG, JPG, JPEG
- **Maximum Size**: 16MB per file

### Security Features
- File type validation
- Secure filename handling
- Size limit enforcement
- Unique file naming

## Configuration

### Environment Variables
The application can be configured using environment variables:

```bash
# Flask configuration
export FLASK_ENV=development
export FLASK_DEBUG=1

# Application settings
export SECRET_KEY=your-secret-key-here
export MAX_FILE_SIZE=16777216  # 16MB in bytes
```

### Production Deployment
For production deployment, consider:

1. **Database Integration**: Replace in-memory storage with PostgreSQL/MySQL
2. **File Storage**: Use cloud storage (AWS S3, Google Cloud Storage)
3. **Authentication**: Implement user authentication and authorization
4. **HTTPS**: Enable SSL/TLS encryption
5. **Load Balancing**: Use Gunicorn or uWSGI with Nginx

## Customization

### Styling
- Modify CSS variables in `templates/base.html`
- Update color schemes and gradients
- Customize button styles and animations

### Functionality
- Add new order statuses in `app.py`
- Implement email notifications
- Add payment processing integration
- Create customer dashboard

## Troubleshooting

### Common Issues

1. **Port Already in Use**
   ```bash
   # Change port in app.py
   app.run(debug=True, host='0.0.0.0', port=5001)
   ```

2. **File Upload Errors**
   - Check file size limits
   - Verify file format support
   - Ensure uploads directory has write permissions

3. **Template Errors**
   - Verify all template files are in `templates/` directory
   - Check Jinja2 syntax in HTML files

### Debug Mode
Enable debug mode for development:
```python
app.run(debug=True)
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions:
- Email: support@photocopypro.com
- Phone: +1 (555) 123-4567
- Business Hours: Monday - Friday, 9:00 AM - 6:00 PM

## Future Enhancements

- [ ] User authentication and accounts
- [ ] Email notifications
- [ ] Payment processing
- [ ] Advanced order analytics
- [ ] Mobile app development
- [ ] Multi-language support
- [ ] API rate limiting
- [ ] Order history and reordering
- [ ] Bulk order processing
- [ ] Delivery time estimation

---

**PhotoCopy Pro** - Making document photocopy and delivery simple, secure, and efficient.
