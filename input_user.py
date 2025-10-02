import owner
import admin
import customer
# def user():
#       while True:
          
#             print('''\n 
#                   Selamat datang di halaman toko DIAGON ALLEY
#                   Silahkan masukan Username dan Password anda!\n''')
#             username = input('Username: ')
#             password = input('Password: ')
#             return username, password
def coba():
    while True:
        print('''\n 
                  Selamat datang di halaman toko DIAGON ALLEY
                  Silahkan masukan Username dan Password anda!\n''')
        username = input('Username: ')
        password = input('Password: ')
        text = f'''
        === USER ===
        nama: {username}
        password: {password}
        '''
        buat_file = open(r'C:\Users\putri\Documents\Smt 2\Pemograman Dasar\Final\user.txt', 'a')

        buat_file.write(text)

        buat_file.close()
        return username, password
    



            


def user2():
      while True:
            username, password = coba()
            if username == 'owner' and password == 'owner':
                owner.owner()
            elif username == 'admin' and password == 'admin':
                  admin.admin()
            else:
                  customer.customer(username)

            
 