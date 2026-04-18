from flask import Blueprint, request, jsonify, session, render_template, redirect, url_for

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
def dashboard():
    """Render dashboard page"""
    if 'user' not in session:
        return redirect(url_for('index'))
    return render_template('dashboard.html')

@dashboard_bp.route('/user-info', methods=['GET'])
def get_user_info():
    """Get current user information"""
    if 'user' not in session:
        return jsonify({'success': False, 'message': 'Not authenticated'}), 401

    return jsonify({
        'success': True,
        'user': session['user']
    }), 200
