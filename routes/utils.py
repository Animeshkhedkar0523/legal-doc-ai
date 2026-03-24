"""Utility routes for health checks and information"""
from flask import Blueprint, jsonify
from config import Config

util_blueprint = Blueprint('utils', __name__, url_prefix='/api/utils')

@util_blueprint.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'Legal Buddy API'
    }), 200

@util_blueprint.route('/config', methods=['GET'])
def get_config():
    """Get public configuration"""
    return jsonify({
        'max_file_size_mb': Config.MAX_CONTENT_LENGTH / (1024 * 1024),
        'supported_formats': list(Config.ALLOWED_EXTENSIONS),
        'model': Config.GEMINI_MODEL
    }), 200

@util_blueprint.route('/info', methods=['GET'])
def get_info():
    """Get service information"""
    return jsonify({
        'name': 'Legal Buddy',
        'version': '1.0.0',
        'description': 'AI-powered legal document analysis and Q&A platform',
        'features': [
            'Document Upload & Processing',
            'AI-powered Summary Generation',
            'Risk Analysis',
            'Legal Term Explanations',
            'Interactive Q&A',
            'Action Items Generation'
        ]
    }), 200
