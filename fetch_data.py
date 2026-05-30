from Bio import Entrez
import time

Entrez.email = "alldymanurung25@gmail.com" 

def fetch_sequences(query, max_results, filename):
    print(f"Mengeksekusi query: {query}")
    try:
        handle = Entrez.esearch(db="nucleotide", term=query, retmax=max_results)
        record = Entrez.read(handle)
        handle.close()
        
        id_list = record["IdList"]
        print(f"Ditemukan {len(id_list)} ID. Memulai unduhan payload FASTA...")
        
        if not id_list:
            print("Tidak ada data ditemukan. Query terlalu kaku.\n")
            return

        # Mengunduh raw data
        fetch_handle = Entrez.efetch(db="nucleotide", id=id_list, rettype="fasta", retmode="text")
        data = fetch_handle.read()
        fetch_handle.close()
        
        with open(filename, "w") as f:
            f.write(data)
        print(f"Berhasil menyimpan ke {filename}\n")
        
    except Exception as e:
        print(f"Terjadi error API: {e}")

if __name__ == "__main__":
    print("--- Memulai Ekstraksi Data dari NCBI API ---")
    
    # Query untuk gen rpoB dari bakteri E. coli
    query_ecoli = '"Escherichia coli"[Organism] AND rpoB[Gene] AND 4000:4200[Sequence Length]'
    fetch_sequences(query_ecoli, 20, "ecoli_dataset.fasta")
    
    print("Menahan koneksi selama 3 detik untuk mencegah IP Ban...")
    time.sleep(3) 
    
    # Query untuk gen rpoB dari bakteri Salmonella
    query_salmonella = '"Salmonella enterica"[Organism] AND rpoB[Gene] AND 4000:4200[Sequence Length]'
    fetch_sequences(query_salmonella, 20, "salmonella_dataset.fasta")