import socket
import pickle

def run_node():
    host = '127.0.0.1'
    port = 65432
    try:
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #Simulira distribuirani sustav: 3 procesa komuniciraju preko localhosta (127.0.0.1) i porta 65432.
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((host, port))
        server_socket.listen(5)
        print(f"--- Node pokrenut na {host}:{port}. Čekam klijente... ---")
        
        # PRIMJER 1 
        # pickle.dumps() / pickle.loads() - Pretvara ključeve i šifrate u bajtove za slanje preko socketa
        conn, addr = server_socket.accept()
        print(f"Spojen klijent za Primjer 1: {addr}")
        data = conn.recv(8192)
        if data:
            received_list = pickle.loads(data)
            print("Primljena 2 šifrata. Računam zbroj...") #Server zbraja šifrirane vrijednosti bez uvida u stvarne brojeve
            res_enc = received_list[0] + received_list[1]
            conn.send(pickle.dumps(res_enc))
        conn.close()

        # PRIMJER 2
        print("\n--- Primjer 2: Čekam dva klijenta ---")
        conn1, addr1 = server_socket.accept()
        print(f"Klijent 1 spojen ({addr1})")
        enc_a = pickle.loads(conn1.recv(8192))

        conn2, addr2 = server_socket.accept()
        print(f"Klijent 2 spojen ({addr2})")
        enc_b = pickle.loads(conn2.recv(8192))

        print("Zbrajam podatke oba klijenta...")
        total_sum_enc = enc_a + enc_b
        
        conn1.send(pickle.dumps(total_sum_enc))
        conn2.send(pickle.dumps(total_sum_enc))
        
        conn1.close()
        conn2.close()
        print("Zadatak završen. Gasim node.")
    except Exception as e:
        print(f"GREŠKA NA NODE-u: {e}")
    finally:
        server_socket.close()

if __name__ == "__main__":
    run_node()