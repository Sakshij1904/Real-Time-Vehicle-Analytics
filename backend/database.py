import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    try:
        password = os.getenv("DB_PASSWORD")

        if not password:
            raise ValueError("Database password not found in .env")

        connection = psycopg2.connect(
            host="localhost",
            database="vehicle_analytics",
            user="postgres",
            password=password,
            port="5432",
            connect_timeout=5
        )

        return connection

    except Exception as e:
        print("Database Connection Error:", e)
        return None


def save_vehicle(vehicle_id, vehicle_type, color, direction):

    connection = get_connection()

    if connection:
        try:
            cursor = connection.cursor()

            query = """
                INSERT INTO vehicle_detections
                (vehicle_id, vehicle_type, color, direction)
                VALUES (%s, %s, %s, %s)
            """

            cursor.execute(
                query,
                (vehicle_id, vehicle_type, color, direction)
            )

            connection.commit()

            print("Vehicle Data Saved Successfully!")

            cursor.close()
            connection.close()

        except Exception as e:
            print("Data Insert Error:", e)
            connection.rollback()
            connection.close()


def get_all_vehicles():

    connection = get_connection()

    if connection:
        try:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT * FROM vehicle_detections ORDER BY id DESC"
            )

            records = cursor.fetchall()

            cursor.close()
            connection.close()

            return records

        except Exception as e:
            print("Data Fetch Error:", e)
            connection.close()
            return []


if __name__ == "__main__":

    vehicles = get_all_vehicles()

    print("Vehicle Records:", vehicles)