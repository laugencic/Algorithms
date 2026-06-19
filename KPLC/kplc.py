import sqlite3
import random
import string
import datetime
import secrets
import hashlib

from numpy import concat

with sqlite3.connect("data.db")as conn:
    cursor=conn.cursor()

    cursor.executescript("""
        CREATE TABLE IF NOT EXISTS Meters(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    meter INTEGER
                    );
        
        CREATE TABLE IF NOT EXISTS Transactions(
                    id INTEGER PRIMARY KEY,
                    meter INTEGER,
                    amount INTEGER,
                    time TIMESTAMP,
                    Token INTEGER

                    )
    """)

nums=[]

#generating random 11 digit meters
for i in range(20):
    meter=''.join(str(random.randint(1,9))for i in range(11))
    nums.append(meter)

with sqlite3.connect("data.db")as conn:
    cursor=conn.cursor()

    for meter in nums:
        cursor.execute("INSERT INTO Meters (meter) VALUES(?)",(meter,))

#product key

low=string.ascii_lowercase
up=string.ascii_uppercase
numbers=string.digits
syms=string.punctuation
col=low+up+numbers+syms

# key=''.join(secrets.choice(col) for i in range(30))
# print(key)


m1='34896514911'
m2='53261187651'
m3="78156791655"


#checking validity of a meter number 
def meter_checker():
    while True:
        try:
            meter=int(input("Enter meter number...."))
            meter=str(meter)

            with sqlite3.connect("data.db")as conn:
                cursor=conn.cursor()

                cursor.execute("SELECT meter from Meters where meter =?",(meter,))
                response=cursor.fetchone()

                if response is None:
                    print("This meter number does not exist")

                else:
                    break
        
        except ValueError:
            print("Enter a valid meter number")

    return meter


def token_amount():
    while True:
        try:
            amount=int(input("Enter amount..."))

            if amount<25:
                print("Amount must be 25 and above")
            
            else:
                break

        except ValueError:
            print("Enter a valid amount")

    return amount


def token_creation():        
    meter=meter_checker()
    amount=token_amount()
    amount=str(amount)
    p_time=str(datetime.datetime.now().replace(microsecond=0))
    
    with sqlite3.connect("data.db")as conn:
        cursor=conn.cursor()

        cursor.execute("INSERT INTO Transactions (meter,amount,time) VALUES(?,?,?)",(meter,amount,p_time))
        t_id=str(cursor.lastrowid)
        
        key='$Yl0rJ[/f1;U@><pR1DMWifgLP5Ua%'
        data=meter+key+t_id+amount+p_time

        data=data.encode()
        enc=hashlib.sha256(data).hexdigest()
        hash_int=int(enc,16)

        token=str(hash_int)[:20]

        cursor.execute("UPDATE Transactions SET Token =? WHERE id=?",(token,t_id))
        conn.commit()
        
    
    print(token)
token_creation()

