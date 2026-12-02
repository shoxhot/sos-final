def tampil(papan):
    print()
    for baris in range(3):
        teks = ""
        for kolom in range(3):
            i = baris * 3 + kolom
            if papan[i] == " ":
                teks = teks + " " + str(i + 1) + "  "
            else:
                teks = teks + " " + emoji[papan[i]] + " "
            if kolom < 2:
                teks = teks + "|"
        print(teks)
        if baris < 2:
            print("----+----+----")
    print()