import keranjang
import produk

def customer(username):
    print('=============')
    print('\n Selamat datang: ', username)
    print('\n Isi keranjang mu sekarang adalah: \n', keranjang.keranjang)
    print('''\n 
        =====MENU=====
        1. Lihat produk di Toko 
        2. Masukan produk ke keranjang
        3. Lihat Keranjang
        4. Keluar dari halaman Toko DIAGON ALLEY 
        ============== \n''')
    while True:
        menu_customer = int(input('\n Masukan menu: '))
        if menu_customer == 1:
            print('\n')
            print('Produk yang tersedia di DIAGON ALLEY adalah: \n', produk.produk)
            print('''\n
                  Ingin menambahkan produk ke keranjang?
                  silahkan pilih menu 2''')
        elif menu_customer == 2:
            tambah_keranjang()
        elif menu_customer == 3:
            lihat_keranjang_transaksi()
        elif menu_customer == 4:
            print('''\n
                  Anda memilih menu keluar dari halaman customer
                  Sampai Jumpa!
                  ===========================================\n''')
            break
        else:
            print('''\n
                  Menu yang anda masukan tidak sesuai
                  Silahkan masukan menu yang sesuai!
                  \n''')
            
def tambah_keranjang():
    print('\n')
    print('Produk yang tersedia di DIAGON ALLEY adalah: \n', produk.produk)
    print('''\n
        Anda memilih menu untuk menambahkan produk ke dalam keranjang
        Silahkan masukan nama produk yang ingin dimasukan ke dalam keranjang!
        Jika tidak ada yang ingin ditambahkan lagi, ketik 'cukup'
        \n''')
    while True:
        nama_produk=input('\n Masukan nama produk: ')
        if nama_produk == 'cukup':
            print('''\n
                Anda memilih keluar dari menu menambahkan produk ke dalam keranjang
                \n''')
            break    
        if nama_produk in produk.produk:
            harga_produk = produk.produk[nama_produk]
            keranjang.keranjang[nama_produk]= harga_produk
            print('\n Berhasil menambahkan produk ke keranjang! \n Isi keranjang anda saat ini: ', keranjang.keranjang)
        else:
            print('''\n 
                Nama produk yang dimasukan tidak ada, 
                coba masukan dengan benar: \n''')
        
        
def lihat_keranjang_transaksi():
    print('\n')
    print('Isi keranjang mu saat ini adalah: \n', keranjang.keranjang)
    print('\n ingin melakukan transaksi pembayaran produk di keranjang? \n')
    transaksi = input('yes or no? ')
    if transaksi == 'yes':  
        while True:
            print('Isi keranjang mu saat ini adalah: \n', keranjang.keranjang,)
            print('\n=================')    
            nama = input('masukan nama barang: ')
            
            if nama in keranjang.keranjang:
                harga = int(input('masukan harga: '))
                jumlah = int(input('masukan jumlah: '))
                total = harga * jumlah
                
                text = f'''
                === TRANSAKSI ===
                nama: {nama}
                harga: {harga}
                jumlah: {jumlah}
                total: {total}

                    '''
                
                buat_file = open(r'C:\Users\putri\Documents\Smt 2\Pemograman Dasar\Final\penjualan.txt', 'a')

                buat_file.write(text)

                buat_file.close()
                print('\n====Berhasil melakukan transaksi====\n==Silahkan melakukan pembayaran via Transfer Bank!==\n\n')
            elif nama == 'cukup':
                break
            
            else: 
                print('masukan nama dan harga produk yang sudah ada di keranjang mu\n')
    else:
        print('transaksi dibatalkan\n')