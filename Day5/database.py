import sqlite3

conn = sqlite3.connect("db1.db")
# sql = """
# CREATE TABLE emp(
# id integer primary key autoincrement,
# name varchar(50),
# mob varchar(20),
# city varchar(20)
# )
# """
# sql = "Insert into emp(id,name,mob,city) values(655,'Vikas',967657565,'jaipur')"

# sql = 'select * from emp'


# data = conn.execute(sql)


# conn.commit()
# for i in data:
#     print(i)
# conn.close()

import sqlite3

conn = sqlite3.connect("db1.db")

sql = "delete from emp where id=655"

conn.execute(sql)

conn.commit()

print("Data Deleted Successfully")

conn.close()