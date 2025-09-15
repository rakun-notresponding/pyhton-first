import time


def timer(waktu):
    t = 1
    time.time()
    count = 0
    while True:
        count += 1
        print(str(count))
        time.sleep(t)
        if count == waktu:
            break


print("ketik karakter untuk mulai")

perintah = input(">").lower()

while perintah != "":
    print("ketik mulai untuk memulai timer atau exit untuk keluar")
    perintah = input()

    if perintah == "mulai":

        timer(waktu=int(input("waktu>")))

    elif perintah == "exit":
        break
