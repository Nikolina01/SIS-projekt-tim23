import socket
import pickle
import os
from phe import paillier

def run_client1():
    host = '127.0.0.1'
    port = 65432
    try:
        print("[Klijent 1] Generiram ključeve...")
        pub_key, priv_key = paillier.generate_paillier_keypair() #generira ključeve (privatni ostaje lokalno)
        
        # Slanje javnog ključa u datoteku za Klijenta 2
        with open("pubkey.pickle", "wb") as f:
            pickle.dump(pub_key, f)

        # PRIMJER 1
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((host, port))
        a, b = 7, 3
        print(f"[Klijent 1] Primjer 1: Šaljem {a} i {b}")
        enc_data = [pub_key.encrypt(a), pub_key.encrypt(b)]
        s.send(pickle.dumps(enc_data))
        
        res_enc = pickle.loads(s.recv(8192))
        print(f"[Klijent 1] Dešifrirani rezultat (Primjer 1): {priv_key.decrypt(res_enc)}")
        s.close()

        input("\n--- PRITISNI ENTER ZA POKRETANJE PRIMJERA 2 (Zajednički rad) ---")

        # PRIMJER 2
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((host, port))
        val = 8
        print(f"[Klijent 1] Primjer 2: Šaljem svoj broj {val}")
        s.send(pickle.dumps(pub_key.encrypt(val)))
        
        res_enc = pickle.loads(s.recv(8192))
        print(f"[Klijent 1] Konačni zajednički rezultat: {priv_key.decrypt(res_enc)}") #samo client1 može dešifrirati rezultat
        s.close()
    except Exception as e:
        print(f"GREŠKA NA KLIJENTU 1: {e}")

if __name__ == "__main__":
    run_client1()