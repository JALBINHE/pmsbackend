from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt
from app.models.salary import Salary

salary_bp = Blueprint('salary', __name__)

@salary_bp.route('/salary/configs', methods=['GET'])
@jwt_required()
def get_salary_configs():
    claims = get_jwt()
    if claims.get('role') not in ['admin', 'marketing_head', 'team_lead']:
        return jsonify({"error": "Unauthorized"}), 403
    
    configs = Salary.get_configs()
    return jsonify(configs), 200

@salary_bp.route('/salary/configs', methods=['POST'])
@jwt_required()
def update_salary_config():
    claims = get_jwt()
    if claims.get('role') not in ['admin', 'marketing_head']:
        return jsonify({"error": "Unauthorized"}), 403
    
    data = request.json
    user_id = data.get('user_id')
    base_salary = data.get('base_salary', 0)
    allowance = data.get('allowance', 0)

    if not user_id:
        return jsonify({"error": "user_id is required"}), 400
    
    Salary.update_config(user_id, base_salary, allowance)
    return jsonify({"message": "Salary configuration updated"}), 200

@salary_bp.route('/salary/pay', methods=['POST'])
@jwt_required()
def pay_salary():
    claims = get_jwt()
    if claims.get('role') not in ['admin', 'marketing_head']:
        return jsonify({"error": "Unauthorized"}), 403
    
    data = request.json
    user_id = data.get('user_id')
    amount = data.get('amount')
    allowance = data.get('allowance', 0)
    month = data.get('month')
    year = data.get('year')

    if not all([user_id, amount, month, year]):
        return jsonify({"error": "Missing required fields"}), 400
    
    payment_id = Salary.record_payment(user_id, amount, allowance, month, year)
    return jsonify({"message": "Salary payment recorded", "id": payment_id}), 201

@salary_bp.route('/salary/history', methods=['GET'])
@jwt_required()
def get_salary_history():
    claims = get_jwt()
    if claims.get('role') not in ['admin', 'marketing_head', 'team_lead']:
        return jsonify({"error": "Unauthorized"}), 403
    
    history = Salary.get_history()
    return jsonify(history), 200

@salary_bp.route('/salary/stats', methods=['GET'])
@jwt_required()
def get_salary_stats():
    # Admin & Marketing head common stats
    stats = Salary.get_stats()
    return jsonify(stats), 200

@salary_bp.route('/salary/calculate', methods=['GET'])
@jwt_required()
def calculate_expected_salary():
    user_id = request.args.get('user_id')
    month = request.args.get('month')
    year = request.args.get('year')
    
    if not all([user_id, month, year]):
        return jsonify({"error": "Missing user_id, month, or year"}), 400
        
    result = Salary.calculate_expected_salary(user_id, month, year)
    return jsonify(result), 200
