import psycopg2
from api_request import mock_fetch_data

# print (mock_fetch_data())

def connect_to_postgres():
    print("Connecting With PostgreSQL DataBase")
    try:
        conn = psycopg2.connect(
            host="localhost",
            port=5000,
            dbname="db",
            user="farhan",
            password="farhan"
        )
        return conn
    except psycopg2.Error as e:
        print(f"DataBase Connection Failed: {e}")
        raise


def creating_table(conn):
    print("Creating Table If Not Exists .")
    try:
        cursor = conn.cursor()
        cursor.execute("""
                CREATE SCHEMA IF NOT EXISTS dev;
                CREATE TABLE IF NOT EXISTS dev.raw_weather_data(
                       id SERIAL PRIMARY KEY,
                       city TEXT,
                       temperature FLOAT,
                       weather_description TEXT,
                       wind_speed FLOAT,
                       time TIMESTAMP,
                       inserted_at TIMESTAMP DEFAULT NOW(),
                       utc_offset TEXT
                          );
                       """)
        conn.commit()
        print("Table Is Created Successfully")
    except psycopg2.Error as e:
        print(f"Table Creation Failed: {e}")
        raise

def insert_data(conn, data):
    print("Inserting The Weather Data Into DataBase...")
    try:
        weather = data["current"]
        location = data["location"]
        cursor = conn.cursor()
        cursor.execute("""
                INSERT INTO dev.raw_weather_data(
                    city,
                    temperature, 
                    weather_description,
                    wind_speed,
                    time,
                    inserted_at,
                    utc_offset      
                    ) VALUES (%s, %s, %s, %s, %s, NOW(), %s)
                
                """,(
                    location['name'],
                    weather['temperature'],
                    weather['weather_descriptions'][0], 
                    weather['wind_speed'],
                    location['localtime'],
                    location['utc_offset']
                ))
        conn.commit()
        print("Data Successfully Inserted...")
    except psycopg2.Error as e:
        print(f"Error Inserting The Data Into DataBase : {e}")
        raise

def main():
    try:
        data = mock_fetch_data()
        conn = connect_to_postgres()
        creating_table(conn)
        insert_data(conn, data)
    except Exception as e:
        print(f"An Error Occur While Excuting :{e}")
    finally:
        if 'conn' in locals():
            conn.close()
            print("DataBase Connection Closed...")