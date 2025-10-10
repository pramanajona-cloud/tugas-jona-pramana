list_kosong=[]
list_buah=['pisang','nanas','melon','durian']
list_nilai=[80,70,60,50]
list_jawaban=[150,33,33,'presiden soekarno',False]
print('list_kosong:',list_kosong)
print('list_buah:',list_buah)
print('list_nilai:',list_nilai)
print('list_jawaban:',list_jawaban)

print(list_buah[0:1])
print(list_buah[0:2])
print(list_buah[1:3])
print(list_buah[0:-1])
print(list_buah[-1:-3])
print(list_buah[-1:3])
print(list_buah[-3:-1])

#ubah data list pertama
list_buah[0]='jeruk'
print(list_buah)

#ubah data list terakhir
list_buah[-1]='mangga'
print(list_buah)

#ubah data dalam range
list_buah[1:3]=['naga','pepaya']
print(list_buah)

#tambah data di belakang list
list_buah.append('sirsak')
print(list_buah)

#tambah data di awal
list_buah.insert(0,'jambu')
print(list_buah)

#tambah data di indek mana pun dalam list
list_buah.insert(2,'manggis')
print(list_buah)