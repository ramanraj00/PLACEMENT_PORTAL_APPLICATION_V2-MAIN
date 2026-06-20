from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'user'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)  
    role = db.Column(db.String(20), nullable=False)     
    
    is_active = db.Column(db.Boolean, default=True)
    is_blacklisted = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    is_deleted = db.Column(db.Boolean, default=False)#New
    deleted_at = db.Column(db.DateTime, nullable=True)#New

    student_profile = db.relationship('StudentProfile', backref='user', uselist=False)
    company_profile = db.relationship('CompanyProfile', backref='user', uselist=False)


class StudentProfile(db.Model):
    __tablename__ = 'student_profile'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False, unique=True)
    
    full_name = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(50), nullable=True) 
    cgpa = db.Column(db.Float, nullable=True)            
    passing_year = db.Column(db.Integer, nullable=True) # 
    phone = db.Column(db.String(15), nullable=False)  
    resume_file = db.Column(db.String(255), nullable=True) 
    
    applications = db.relationship('Application', backref='student_profile')


class CompanyProfile(db.Model):
    __tablename__ = 'company_profile'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False, unique=True)
    company_name = db.Column(db.String(100), nullable=False)
    website = db.Column(db.String(255), nullable=True)
    hr_contact = db.Column(db.String(15), nullable=True)
    approval_status = db.Column(db.String(20), default='Pending')  
    
    drives = db.relationship('PlacementDrive', backref='company_profile')


class PlacementDrive(db.Model):
    __tablename__ = 'placement_drive'
    
    id = db.Column(db.Integer, primary_key=True)
    company_id = db.Column(db.Integer, db.ForeignKey('company_profile.id'), nullable=False)
    
    job_title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    salary = db.Column(db.String(50), nullable=True)
    location = db.Column(db.String(100), nullable=True)
    deadline = db.Column(db.DateTime, nullable=False)
    min_cgpa = db.Column(db.Float, default=0.0)#New
    allowed_branches = db.Column(db.String(255), default="All")#New
    allowed_year = db.Column(db.Integer, nullable=True)#New
    
    status = db.Column(db.String(20), default='Open')             
    approval_status = db.Column(db.String(20), default='Pending') 
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    applications = db.relationship('Application', backref='drive')


class Application(db.Model):
    __tablename__ = 'application'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student_profile.id'), nullable=False)
    drive_id = db.Column(db.Integer, db.ForeignKey('placement_drive.id'), nullable=False)
    applied_date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(30), default='Applied')  
    company_notes = db.Column(db.Text, nullable=True)
    