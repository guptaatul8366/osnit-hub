
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager

# Database connection manager
db = SQLAlchemy()

# JWT authentication manager
jwt = JWTManager()

