import socket
import pickle
import time
import os

def run_client2():
    host = '127.0.0.1'
    port = 65432
    try:
        print("[Klijent 2] Tražim javni ključ...")
        while not os.path.exists("pubkey.pickle"):
            print("Čekam da Klijent 1 generira ključ...")
            time.sleep(2)
            
        with open("pubkey.pickle", "rb") as f:
            pub_key = pickle.load(f)

        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((host, port))
        val = 12
        print(f"[Klijent 2] Šaljem svoj broj {val} šifriran tuđim ključem")
        s.send(pickle.dumps(pub_key.encrypt(val))) #Šifrira svoj broj javnim ključem client1 i šalje serveru
        
        data = s.recv(8192)
        print("[Klijent 2] Primio sam šifrirani rezultat od servera.")
        s.close()
    except Exception as e:
        print(f"GREŠKA NA KLIJENTU 2: {e}")

if __name__ == "__main__":
    run_client2()