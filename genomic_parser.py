from Bio import SeqIO
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import numpy as np

# Fungsi untuk memuat file FASTA dan memberikan label
def load_and_label_data(filepath, label):
    sequences = []
    labels = []
    for record in SeqIO.parse(filepath, "fasta"):
        sequences.append(str(record.seq))
        labels.append(label)
    return sequences, labels

print("--- Fase 1: Data Loading & Labeling ---")
# Label 0 untuk E. coli, Label 1 untuk Salmonella
ecoli_seqs, ecoli_labels = load_and_label_data("ecoli_dataset.fasta", 0)
salmonella_seqs, salmonella_labels = load_and_label_data("salmonella_dataset.fasta", 1)

# Menggabungkan dataset
all_sequences = ecoli_seqs + salmonella_seqs
all_labels = ecoli_labels + salmonella_labels

print(f"Total sampel E. coli    : {len(ecoli_seqs)}")
print(f"Total sampel Salmonella : {len(salmonella_seqs)}")
print(f"Total Dataset Terkumpul : {len(all_sequences)} gen\n")

print("--- Fase 2: K-mers Feature Extraction (k=4) ---")
def get_kmers_string(sequence, k=4):
    return " ".join([sequence[x:x+k].lower() for x in range(len(sequence) - k + 1)])

kmers_dataset = [get_kmers_string(seq) for seq in all_sequences]

# Mengubah teks menjadi matriks frekuensi
cv = CountVectorizer()
X = cv.fit_transform(kmers_dataset)
y = np.array(all_labels)

print(f"Bentuk Matriks Fitur (X) : {X.shape}\n")

print("--- Fase 3: AI Training & Evaluation ---")
# Membagi 75% data untuk Training, 25% untuk Testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
print("Sedang melatih algoritma pada data biologis asli...")
model.fit(X_train, y_train)

predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print("\n--- HASIL KLASIFIKASI TAXONOMIC ---")
print(f"Akurasi Model AI : {accuracy * 100:.2f}%\n")
print("Detail Performa Evaluasi:")
print(classification_report(y_test, predictions, target_names=["E. coli", "Salmonella"]))