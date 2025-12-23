import mysql.connector as db
from datetime import datetime
con=db.connect(user='root',password='jay@2002',host='localhost',database='jayanth')

cur=con.cursor()
print('*'*10,' BANK MANAGEMENT SYSTEM','*'*10)
print('WELCOME TO  BANK MANAGEMENT SYSTEM')
print('1.USER LOGIN')
print('2.ADMIN LOGIN')
while True:
    log=input('DO YOU WANT LOGIN: ')
    if log == 'yes':
        ch=int(input('for USER LOGIN enter (1) / for ADMIN LOGIN enter(2): '))
        if ch ==1:
            print('1.REGISTER(if you dont have an account then register)')
            print('2.LOG IN(if you have an account log in)')
            u_ch=int(input('for REGISTER enter (1) or for LOG IN enter (2): '))
            if u_ch == 1:
                print('*'*10,'REGISTRATION FORM','*'*10)
                name=input('ENTER YOUR NAME: ')
                acc_type=input('ENTER ACCOUNT TYPE: ')
                ammount=float(input('ENTER DEPOSIT AMMOUNT: '))
                pin=int(input('CREATE A FOUR DIGIT PIN: '))
                cur.execute('insert into users(name,acc_type,ammount,pin) values (%s,%s,%s,%s)',(name,acc_type,ammount,pin))
                con.commit()            
                print('YOUR ACCOUNT WAS CREATED SUCESSFULLY')
                cur.execute('select last_insert_id()')
                acc_no=cur.fetchone()[0]
                print('YOUR ACCOUNT NUMBER: ',acc_no)

                       
            elif u_ch == 2:
                    acc=int(input('ENTER YOUR ACCOUNT NUMBER: '))
                    pn=int(input('ENTER YOUR PIN: '))
                    cur.execute('select * from users where acc_no=%s and pin=%s',(acc,pn))
                    user=cur.fetchone()
                    if user:
                        print('LOGIN SUCESSFULLY')
                        print('*'*10,'CHOOSE YOUR OPTIONS','*'*10)
                        print('1.VIEW ACCOUNT DETAILS')
                        print('2.DEBIT AMMOUNT')
                        print('3.CREDIT AMMOUNT')
                        print('4.PIN CHANGE')
                        print('5.STATEMENTS')
                        opt=int(input('CHOOSE YOUR OPTION: '))
                        if opt == 1:
                            print('****ACCOUNT DETAILS****')   
                            print(user)
                            cur.execute('insert into transactions(acc_no,action_type,ammount,date) values(%s,%s,%s,%s)',(user[0],'view account',ammount,datetime.now()))
                            con.commit()
                        elif opt == 2:
                            print('****DEBIT****')
                            d_ammount=float(input('ENTER THE DEBIT AMMOUNT: '))
                            if user[3]>=d_ammount:
                             total_balance = user[3]-d_ammount
                             cur.execute('update users set ammount=%s where acc_no=%s',(total_balance,user[0]))
                             cur.execute('insert into transactions(acc_no,action_type,ammount,date) values(%s,%s,%s,%s)',(user[0],'debit',d_ammount,datetime.now()))
                             con.commit()
                             print('AMMOUNT DEBITED SUCESSFULLY')
                             print('AMMOUNT = ',user[3])
                             print('DEBITED AMMOUNT = ',d_ammount)
                             print('TOTAL BALANCE = ',total_balance)
                            else:
                                print('INSUFFICIENT FUNDS')
                        elif opt == 3:
                            print('****CREDIT****')
                            c_ammount = float(input('ENTER THE CREDIT AMMOUNT = '))
                            total_balance = user[3]+c_ammount
                            cur.execute('update users set ammount=%s where acc_no=%s',(total_balance,user[0]))
                            cur.execute('insert into transactions(acc_no,action_type,ammount,date) values(%s,%s,%s,%s)',(user[0],'credit',c_ammount,datetime.now()))
                            con.commit()
                            print('AMMOUNT CREDITED SUCESSFULLY')
                            print('AMMOUNT = ',user[3])
                            print('CREDIT AMMOUNT = ',c_ammount)
                            print('TOTAL BALANCE = ',total_balance)
                        elif opt == 4:
                            print('*****PIN CHANGE*****')
                            new_pin = int(input('ENTER YOUR NEW PIN = '))
                            cur.execute('update users set pin=%s where acc_no=%s',(new_pin,user[0]))
                            cur.execute('insert into transactions(acc_no,action_type,ammount,date) values(%s,%s,%s,%s)',(user[0],'pin change',user[3],datetime.now()))
                            con.commit()
                            print('PIN CHANGED SUCESSFULLY')
                            print('YOUR NEW PIN: ',new_pin)
                        elif opt == 5:
                            print('*****STATEMENTS*****')
                            start_date=input('ENTER START DATE(YYYY-MM-DD): ')
                            end_date=input('ENTER END DATE)YYYY-MM-DD) : ')
                            cur.execute('select * from transactions where acc_no=%s and date between %s and %s',(user[0],start_date,end_date))
                            for row in cur.fetchall():
                                print(row[0],row[1],row[2],row[3],row[4])
                        else:
                            print('INVALID OPTION')
                             
                            
                              
                              
                                        
                    else: 
                        print('ENTERED WRONG CREDENTIALS')
                                 
                            
        elif ch == 2:
            ad_id = input('ENTER YOUR ADMIN ID: ')
            psw = input('ENTER YOUR PASSWORD: ')
            cur.execute('select*from admin where admin_id=%s and password=%s',(ad_id,psw))
            if cur.fetchone():
               print('LOGGED IN SUCESSFULLY')
               print('CHOOSE YOUR OPTION')
               print('1.VIEW ALL USERS')
               print('2.VIEW COMPLETE ACCOUNT DETAILS OF A USER')
               print('3.VEIW COMPLETE TRANSACTIONS OF A USER')
               print('4.VEIW TRANSACTIONS OF A PARTICULAR DAY')
               ad_opt = int(input('ENTER YOUR OPTION: '))
               if ad_opt == 1:
                   print('*****ALL USERS DETAILS*****')
                   cur.execute('select * from users')
                   data = cur.fetchall()
                   print(data)
                
               elif ad_opt == 2:
                   ac = input('ENTER THE ACCOUNT NUMBER')
                   cur.execute('select * from users where acc_no=%s',(ac,))
                   data=cur.fetchone()
                   print('*****ACCOUNT DETAILS OF THE USER*****')
                   print(data)
               elif ad_opt == 3:
                   t_ac = input('ENTER THE ACCOUNT NUMBER: ')
                   cur.execute('select * from transactions where acc_no=%s',(t_ac,))
                   print('*****TRANSACTIONS OF THE USER*****')
                   for row in cur.fetchall():
                    print(row)
               elif ad_opt == 4:
                   ac = input('ENETER THE ACCOUNT NUMBER: ')
                   date = input('ENTER THE DATE (YYYY-MM-DD): ')
                   cur.execute('select * from transactions where acc_no=%s and date(date)=%s',(ac,date))
                   print('*****TRANSACTIONS OF',date,'*****')
                   for row in cur.fetchall():
                    print(row)
                         
               else:
                   print('INVALID OPTION')
                   
               
            
                               
        else:
            print('WRONG CREDENTIALS')

            
    else:
        print('**********THANK YOU VISIT AGAIN**********')
        break
    

cur.close()                
con.close()
