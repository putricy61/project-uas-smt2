import produk

def admin():
    while True:
        print('\n Produk yang kamu punya adalah: ', produk.produk)
        print('''\n 
            =====MENU=====
            1. Tambah produk
            2. Hapus produk
            3. Edit harga produk 
            4. Keluar dari halaman admin
            ============== \n''')
        menu = int(input('\n Masukan menu: '))
        if menu == 1:
            tambah_produk()
        elif menu == 2:
            hapus_produk()
        elif menu == 3:
            edit_produk()
        elif menu == 4:
            print('''\n
                Anda memilih menu keluar dari halaman admin
                Sampai Jumpa!
                ===========================================
                \n''')
            break
        else:
            print('''\n
                Menu yang anda masukan tidak sesuai
                Silahkan masukan menu yang sesuai!
                \n''')
            
            
def tambah_produk():
    print('''\n
            Anda memilih menu untuk menambah produk baru
            Silahkan menambahkan produk baru!
            Jika tidak ada yang ingin ditambahkan, ketik 'cukup'
            \n''')
    while True:
        nama_produk=input('Masukan nama produk baru: ')
        if nama_produk == 'cukup':
            print('''\n
                Anda memilih keluar dari menu menambah produk baru
                \n''')
            break
        else:
            harga_produk=input('Masukan harga produk baru: ')
            produk.produk[nama_produk] = harga_produk                       
            print('\n Berhasil menambah produk! \n Produk mu sekarang adalah: \n', produk.produk, '\n' )
            
            
def hapus_produk():
    print('''\n
        Anda memilih menu untuk menghapus produk
        Silahkan hapus produk!
        Jika tidak ada yang ingin dihapus, ketik 'cukup'
        \n''')
    while True:
        nama_produk = input('Masukan nama produk yang akan dihapus ')
        if nama_produk == 'cukup':
            print('''\n
                Anda memilih keluar dari menu menghapus produk
                \n''')
            break
        if nama_produk in produk.produk:
            produk.produk.pop(nama_produk)
            print('\n Berhasil menghapus produk! \n Produk mu sekarang adalah: \n', produk.produk, '\n')
        else:
            print('''\n 
                Nama produk yang dimasukan tidak ada, 
                coba masukan dengan benar: \n''')
            

def edit_produk():
    print('''\n
        Anda memilih menu untuk meng-update harga produk
        Silahkan update harga produk!
        Jika tidak ada yang ingin di-update, ketik 'cukup'
        \n''')
    while True:
        nama_produk = input('Masukan nama produk yg harganya akan di-update: ')
        if nama_produk == 'cukup':
            print('''\n
                Anda memilih keluar dari menu update produk
                \n''')
            break
        if nama_produk in produk.produk:
            harga_produk = input('Masukan harga produk baru: ')
            produk.produk[nama_produk] = harga_produk
            print('\n Berhasil meng-update harga produk! \n Produk mu sekarang adalah: \n', produk.produk, '\n')
        else:
            print('''\n 
            Nama produk yang dimasukan tidak ada, 
            coba masukan dengan benar: \n''')
            