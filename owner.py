def owner():
    while True:
        print('''\n 
            =====MENU=====
            1. Lihat User
            2. Lihat Transaksi
            3. Keluar dari halaman owner
            ============== \n''')
        
        menu = int(input('\n Masukan menu: '))
        if menu == 1:
            lihat_user()
        elif menu == 2:
            lihat_penjualan()
        elif menu == 3:
            print('''\n
                Anda memilih menu keluar dari halaman owner
                Sampai Jumpa!
                ===========================================
                \n''')
            break
        else:
            print('''\n
                Menu yang anda masukan tidak sesuai
                Silahkan masukan menu yang sesuai!
                \n''')
        
        
def lihat_user():
    file_owner_user = open(r'C:\Users\putri\Documents\Smt 2\Pemograman Dasar\Final\user.txt', 'r')
    for line in file_owner_user:
        print(line.strip())
    file_owner_user.close()
    
def lihat_penjualan():
    file_owner_penjualan = open(r'C:\Users\putri\Documents\Smt 2\Pemograman Dasar\Final\penjualan.txt', 'r')
    for line in file_owner_penjualan:
        print(line.strip())
    file_owner_penjualan.close()