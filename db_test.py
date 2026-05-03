import MySQLdb

def main():
    print("Attempting MySQL connection with current app settings...")
    try:
        conn = MySQLdb.connect(
            host="localhost",
            user="root",
            passwd="Info@123",
            db="nirvana_restaurant",
            connect_timeout=5,
        )
        print("Connected successfully.")
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM users")
        count = cur.fetchone()[0]
        print("Current users count:", count)
        conn.close()
    except Exception as e:
        print("Connection or query failed:", repr(e))


if __name__ == "__main__":
    main()

