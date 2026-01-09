import sqlite3 as sql

conn = sql.connect("C:\\Users\\škola\\DataGripProjects\\databazy\\studenti.sqlite")

# 1. Vytvorenie kurzora na vykonávanie príkazov
cursor = conn.cursor()

velkost_nohy = cursor.execute("SELECT * FROM studenti WHERE 41 <= noha AND noha <= 43 ")
priezvisko_na_Y = cursor.execute("SELECT * FROM studenti WHERE priezvisko LIKE 'Y%'")
farba_oci = cursor.execute("SELECT t1.meno, t2.farba from studenti as t1 inner join oci as t2 on(t1.oci = t2.id_oci)")

data = cursor.fetchall()
for riadok in data:
    print(riadok)