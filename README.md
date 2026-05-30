# Genomic ML Pipeline: Taxonomic Classification

## Deskripsi
Proyek *Machine Learning* berbasis Python untuk mengklasifikasikan spesies bakteri (*Escherichia coli* vs *Salmonella enterica*) berdasarkan data DNA sekuensing (gen rpoB) menggunakan arsitektur K-mers dan Random Forest.

## Alur Sistem (Pipeline)
1. **Automated Data Ingestion:** Menarik dataset DNA secara langsung dari server NCBI publik menggunakan *API request* (Biopython Entrez).
2. **Feature Extraction:** Memecah *raw* teks nukleotida (ATGC) menjadi sinyal matematis menggunakan metode *K-mers* (k=4).
3. **Model Training & Evaluation:** Melatih algoritma klasifikasi *Random Forest* dan mengevaluasi akurasinya dalam mendeteksi perbedaan arsitektur genetik yang halus.

## Tech Stack
* Python 3
* Biopython (NCBI API Integration)
* Scikit-learn (Machine Learning & Vectorization)
* Pandas & Numpy