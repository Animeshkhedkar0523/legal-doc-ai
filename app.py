"""Main Flask application for Legal Buddy API"""
import os
import sys
from flask import Flask, jsonify, render_template
from flask_cors import CORS
from config import config

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(__file__))

def create_app(env='development'):
    """Application factory"""
    app = Flask(__name__, 
                template_folder='../frontend/templates',
                static_folder='../frontend/static')
    
    # Load configuration
    app.config.from_object(config[env])
    
    # Enable CORS for all routes
    CORS(app)
    
    # Create necessary directories
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs(app.config['TEMP_FOLDER'], exist_ok=True)
    
    # Register blueprints
    from routes.documents import doc_blueprint
    from routes.utils import util_blueprint
    
    app.register_blueprint(doc_blueprint)
    app.register_blueprint(util_blueprint)
    
    # Frontend routes
    @app.route('/')
    def index():
        """Main dashboard page"""
        return render_template('index.html')
    
    @app.route('/upload')
    def upload_page():
        """Upload page"""
        return render_template('upload.html')
    
    @app.route('/document/<doc_id>')
    def document_page(doc_id):
        """Document analysis page"""
        return render_template('document.html')
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error': 'Resource not found'}), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({'error': 'Internal server error'}), 500
    
    @app.errorhandler(413)
    def file_too_large(error):
        max_size_mb = app.config['MAX_CONTENT_LENGTH'] / (1024 * 1024)
        return jsonify({'error': f'File too large. Maximum size: {max_size_mb}MB'}), 413
    
    return app

if __name__ == '__main__':
    # Get environment from env variable, default to development
    env = os.getenv('FLASK_ENV', 'development')
    app = create_app(env)
    
    # Run the app
    debug = env == 'development'
    app.run(host='0.0.0.0', port=5000, debug=debug)
