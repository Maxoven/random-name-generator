#!/usr/bin/env python3
"""
Flask web application for random name generator
Connects to Aiven PostgreSQL database
"""

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import psycopg2
from psycopg2.extras import RealDictCursor
import random
import os

app = Flask(__name__, static_folder='.')
CORS(app)

# Database connection parameters
DB_CONFIG = {
    'host': 'pg-3c241857-maxvak12-867e.i.aivencloud.com',
    'port': 13837,
    'database': 'defaultdb',
    'user': 'avnadmin',
    'password': 'AVNS_x4dcuK3Wj0xqSmKlyUx',
    'sslmode': 'require'
}

def get_db_connection():
    """Create a database connection"""
    return psycopg2.connect(**DB_CONFIG)

@app.route('/')
def index():
    """Serve the main HTML page"""
    return send_from_directory('.', 'index.html')

@app.route('/api/random', methods=['GET'])
def get_random_name():
    """Get a random name from the database"""
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        # Get a random name
        cur.execute("""
            SELECT id, first_name, last_name 
            FROM names 
            ORDER BY RANDOM() 
            LIMIT 1;
        """)
        
        result = cur.fetchone()
        cur.close()
        conn.close()
        
        if result:
            return jsonify({
                'success': True,
                'data': dict(result)
            })
        else:
            return jsonify({
                'success': False,
                'message': 'No names found in database'
            }), 404
            
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

@app.route('/api/names', methods=['GET'])
def get_all_names():
    """Get all names from the database"""
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        cur.execute("""
            SELECT id, first_name, last_name, created_at 
            FROM names 
            ORDER BY id DESC;
        """)
        
        results = cur.fetchall()
        cur.close()
        conn.close()
        
        return jsonify({
            'success': True,
            'data': [dict(row) for row in results]
        })
            
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

@app.route('/api/names', methods=['POST'])
def add_name():
    """Add a new name to the database"""
    try:
        data = request.get_json()
        
        if not data or 'first_name' not in data or 'last_name' not in data:
            return jsonify({
                'success': False,
                'message': 'Missing required fields: first_name and last_name'
            }), 400
        
        first_name = data['first_name'].strip()
        last_name = data['last_name'].strip()
        
        if not first_name or not last_name:
            return jsonify({
                'success': False,
                'message': 'First name and last name cannot be empty'
            }), 400
        
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        cur.execute("""
            INSERT INTO names (first_name, last_name) 
            VALUES (%s, %s) 
            RETURNING id, first_name, last_name, created_at;
        """, (first_name, last_name))
        
        result = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': 'Name added successfully',
            'data': dict(result)
        }), 201
            
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Check database connection"""
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM names;")
        count = cur.fetchone()[0]
        cur.close()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': 'Database connection successful',
            'total_names': count
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

if __name__ == '__main__':
    print("Starting Flask server...")
    print("Visit http://localhost:4444 in your browser")
    app.run(debug=True, host='0.0.0.0', port=4444)
