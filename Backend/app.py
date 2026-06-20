from flask import Flask, jsonify, request
from flask_cors import CORS
from models import *
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity


app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///placement_portal.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'ppa_jwt_secret_key' 


CORS(app)

db.init_app(app)

jwt = JWTManager(app)

@app.route('/api/student/register', methods=['POST'])
def register_student():
    data = request.get_json()

    if not data or not data.get('phone'):
        return jsonify({'message': 'Phone number is required!', 'status': 'error'}), 400
    
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'message': 'Username already exists!', 'status': 'error'}), 400
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'message': 'Email already exists!', 'status': 'error'}), 400
    try:
        user = User(
            username=data['username'],
            email=data['email'],
            password=generate_password_hash(data['password']),
            role='student'
        )
        db.session.add(user)
        db.session.flush()

        student=StudentProfile(
            user_id=user.id,
            full_name=data['fullName'],
            phone=data.get('phone'),
        )
        db.session.add(student)
        db.session.commit()

    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Registration failed!', 'status': 'error', 'error': str(e)}), 500

    return jsonify({'message': 'Student registered successfully!', 'status': 'success'})

@app.route('/api/company/register', methods=['POST'])
def register_company():
    data = request.get_json()
    
    
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'message': 'Username already exists!', 'status': 'error'}), 400
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'message': 'Email already exists!', 'status': 'error'}), 400
    try:
        user = User(
            username=data['username'],
            email=data['email'],
            password=generate_password_hash(data['password']),
            role='company'
        )
        db.session.add(user)
        db.session.flush()

        company=CompanyProfile(
            user_id=user.id,
            company_name=data['CompanyName'],
            website=data.get('website'),
            hr_contact=data.get('phone'),
        )
        db.session.add(company)
        db.session.commit()

    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Registration failed!', 'status': 'error', 'error': str(e)}), 500

    return jsonify({'message': 'Company registered successfully!', 'status': 'success'})

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(username=data['username']).first()

    if user and check_password_hash(user.password, data['password']):
        access_token = create_access_token(identity=user.id)
        return jsonify({'message': 'Login successful!', 'data': {'access_token': access_token, 'username': user.username, 'email': user.email, 'role': user.role}}), 200
    else:
        return jsonify({'message': 'Invalid username or password!', 'status': 'error'}), 401

if __name__ == '__main__':
        with app.app_context():
            db.create_all()
            if not User.query.filter_by(username='admin').first():
                admin = User(username='admin', email='admin@gmail.com', password=generate_password_hash('admin123'), role='admin')
                db.session.add(admin)
                db.session.commit()
        app.run(debug=True)