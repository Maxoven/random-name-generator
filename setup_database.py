#!/usr/bin/env python3
"""
Database setup script for Aiven PostgreSQL
This script creates the names table and populates it with sample data.
"""

import psycopg2
from psycopg2 import sql

# Database connection parameters
DB_CONFIG = {
    'host': 'pg-3c241857-maxvak12-867e.i.aivencloud.com',
    'port': 13837,
    'database': 'defaultdb',
    'user': 'avnadmin',
    'password': 'AVNS_PS0cT7HmCXugiWhxY8M',
    'sslmode': 'require'
}

def setup_database():
    """Create the names table and add sample data"""
    try:
        # Connect to the database
        print("Connecting to database...")
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()
        
        # Create the table
        print("Creating names table...")
        cur.execute("""
            CREATE TABLE IF NOT EXISTS names (
                id SERIAL PRIMARY KEY,
                first_name VARCHAR(100) NOT NULL,
                last_name VARCHAR(100) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)
        
        # Check if table already has data
        cur.execute("SELECT COUNT(*) FROM names;")
        count = cur.fetchone()[0]
        
        if count == 0:
            print("Adding sample data...")
            sample_names = [
                ('John', 'Smith'),
                ('Emma', 'Johnson'),
                ('Michael', 'Williams'),
                ('Sophia', 'Brown'),
                ('William', 'Jones'),
                ('Olivia', 'Garcia'),
                ('James', 'Miller'),
                ('Ava', 'Davis'),
                ('Robert', 'Rodriguez'),
                ('Isabella', 'Martinez')
            ]
            
            cur.executemany(
                "INSERT INTO names (first_name, last_name) VALUES (%s, %s);",
                sample_names
            )
            print(f"Added {len(sample_names)} sample names")
        else:
            print(f"Table already contains {count} records")
        
        # Commit changes
        conn.commit()
        
        # Display current data
        cur.execute("SELECT id, first_name, last_name FROM names ORDER BY id;")
        print("\nCurrent names in database:")
        for row in cur.fetchall():
            print(f"  {row[0]}: {row[1]} {row[2]}")
        
        cur.close()
        conn.close()
        print("\nDatabase setup complete!")
        
    except Exception as e:
        print(f"Error: {e}")
        return False
    
    return True

if __name__ == "__main__":
    setup_database()
