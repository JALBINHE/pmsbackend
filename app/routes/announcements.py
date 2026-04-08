from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from app.utils.database import get_db_connection
from app.models.notification import Notification
from datetime import datetime

announcements_bp = Blueprint('announcements', __name__)

@announcements_bp.route('/announcements', methods=['GET'])
@jwt_required()
def get_announcements():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
        SELECT a.*, u.name as sender_name, u.role as sender_role,
               (SELECT COUNT(*) FROM announcement_comments WHERE announcement_id = a.id) as comment_count
        FROM announcements a
        JOIN users u ON a.created_by = u.id
        ORDER BY a.created_at DESC
    ''')
    announcements = cursor.fetchall() or []
    cursor.close(); conn.close()
    return jsonify(announcements), 200

@announcements_bp.route('/announcements', methods=['POST'])
@jwt_required()
def create_announcement():
    user_id = int(get_jwt_identity())
    claims = get_jwt()
    # Support multiple leadership roles for announcements
    if claims.get('role') not in ['admin', 'marketing_head', 'team_lead']:
        return jsonify({'error': 'Only leadership can create announcements'}), 403
        
    data = request.get_json()
    title = data.get('title')
    content = data.get('content')
    
    if not title or not content:
        return jsonify({'error': 'Title and content are required'}), 400
        
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute('INSERT INTO announcements (title, content, created_by) VALUES (%s, %s, %s)', (title, content, user_id))
        ann_id = cursor.lastrowid
        conn.commit()
        
        # Notify EVERYONE except the sender
        cursor.execute('SELECT id FROM users WHERE id != %s', (user_id,))
        users = cursor.fetchall()
        for u in users:
            Notification.push(u[0], 'announcement', '📢 Official Announcement', f"New announcement: {title}", '/dashboard/announcements')
            
        cursor.close(); conn.close()
        return jsonify({'message': 'Announcement created', 'id': ann_id}), 201
    except Exception as e:
        conn.rollback(); cursor.close(); conn.close()
        return jsonify({'error': str(e)}), 500

@announcements_bp.route('/announcements/<int:ann_id>', methods=['PUT', 'DELETE'])
@jwt_required()
def manage_announcement(ann_id):
    claims = get_jwt()
    if claims.get('role') not in ['admin', 'marketing_head', 'team_lead']:
        return jsonify({'error': 'Unauthorized'}), 403
        
    conn = get_db_connection()
    cursor = conn.cursor()
    
    if request.method == 'DELETE':
        cursor.execute('DELETE FROM announcements WHERE id = %s', (ann_id,))
        conn.commit(); cursor.close(); conn.close()
        return jsonify({'message': 'Announcement deleted'}), 200
        
    data = request.get_json()
    cursor.execute('UPDATE announcements SET title = %s, content = %s WHERE id = %s', (data.get('title'), data.get('content'), ann_id))
    conn.commit(); cursor.close(); conn.close()
    return jsonify({'message': 'Announcement updated'}), 200

@announcements_bp.route('/announcements/<int:ann_id>/comments', methods=['GET', 'POST'])
@jwt_required()
def manage_comments(ann_id):
    user_id = int(get_jwt_identity())
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    if request.method == 'POST':
        data = request.get_json()
        content = data.get('content')
        if not content: return jsonify({'error': 'Comment content required'}), 400
        cursor.execute('INSERT INTO announcement_comments (announcement_id, user_id, content) VALUES (%s, %s, %s)', (ann_id, user_id, content))
        conn.commit(); cursor.close(); conn.close()
        return jsonify({'message': 'Comment added'}), 201
        
    cursor.execute('''
        SELECT c.*, u.name as user_name, u.role as user_role
        FROM announcement_comments c
        JOIN users u ON c.user_id = u.id
        WHERE c.announcement_id = %s
        ORDER BY c.created_at ASC
    ''', (ann_id,))
    comments = cursor.fetchall() or []
    cursor.close(); conn.close()
    return jsonify(comments), 200
