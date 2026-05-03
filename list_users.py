import MySQLdb

def main():
    conn = MySQLdb.connect(
        host="localhost",
        user="root",
        passwd="Info@123",
        db="nirvana_restaurant",
    )
    cur = conn.cursor()
    cur.execute("SELECT user_id, name, email, phone FROM users")
    rows = cur.fetchall()
    print("Users:")
    for row in rows:
        print(row)
    conn.close()


if __name__ == "__main__":
    main()

