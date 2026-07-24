# Import the functions from the extractor module
from extractor import find_multiple_orfs, read_fasta, save_peptides_to_file

# 1. Read the Ebola data
fasta_file = "ebola.fasta"
header, genome_seq = read_fasta(fasta_file)

# 2. Process automatic multi-ORF scanning and translation
peptides_found = find_multiple_orfs(genome_seq)

# 3. Master report output
print("=" * 60)
print("AUTOMATED MULTI-ORF PIPELINE - GITHUB PORTAFOLIO STANDARDS")
print("=" * 60)
print(f"Organism:         {header[:50]}...")
print(f"Total Peptides Extracted:   {len(peptides_found)}")
print("=" * 60)

# Display the first 5 dicovered peptides as a preview
print("Preview of the first 5 extracted peptides:")
for index, peptide in enumerate(peptides_found[:5]):
    print(f"Peptide {index + 1}: {peptide[:53]}...")

# 4. Export full results to an external file
save_peptides_to_file(peptides_found)
print("=" * 60)
print("SUCCESS: Comprehensive results exported to 'ebola_results.txt")
print("=" * 60)