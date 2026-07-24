def find_multiple_orfs(dna_sequence):
    """
    Scans the entire DNA sequence to find and translate all valid Open Reading Frames (ORFs)
    starting with ATG, and returns a list of all translated peptides.
    """
    # Full standard genetic code dictionary (all 64 codons)     
    codon_table = {
        'AUU': 'I', 'AUC': 'I', 'AUA': 'I', 'AUG': 'M',
        'ACU': 'T', 'ACC': 'T', 'ACA': 'T', 'ACG': 'T',
        'AAU': 'N', 'AAC': 'N', 'AAA': 'K', 'AAG': 'K',
        'AGU': 'S', 'AGC': 'S', 'AGA': 'R', 'AGG': 'R',
        'GUU': 'V', 'GUC': 'V', 'GUA': 'V', 'GUG': 'V',
        'GCU': 'A', 'GCC': 'A', 'GCA': 'A', 'GCG': 'A',
        'GAU': 'D', 'GAC': 'D', 'GAA': 'E', 'GAG': 'E',
        'GGU': 'G', 'GGC': 'G', 'GGA': 'G', 'GGG': 'G',
        'UUU': 'F', 'UUC': 'F', 'UUA': 'L', 'UUG': 'L',
        'UCU': 'S', 'UCC': 'S', 'UCA': 'S', 'UCG': 'S',
        'UAU': 'Y', 'UAC': 'Y', 'UAA': 'STOP', 'UAG': 'STOP',
        'UGU': 'C', 'UGC': 'C', 'UGA': 'STOP', 'UGG': 'W',
        'CUU': 'L', 'CUC': 'L', 'CUA': 'L', 'CUG': 'L',
        'CCU': 'P', 'CCC': 'P', 'CCA': 'P', 'CCG': 'P',
        'CAU': 'H', 'CAC': 'H', 'CAA': 'Q', 'CAG': 'Q',
        'CGU': 'R', 'CGC': 'R', 'CGA': 'R', 'CGG': 'R'
    }
    
    peptides_list = []
    current_index = 0
    sequence_length = len(dna_sequence)
    
    # Track position and look for ATG throughout the entire genome
    while current_index < sequence_length - 2:
        # Check if we found a start codon
        if dna_sequence[current_index:current_index+3] == "ATG":
            peptide_seq = ""
            orf_ended = False
            
            # Translate from this specific ATG onwards
            for i in range(current_index, sequence_length, 3):
                codon_dna = dna_sequence[i:i+3]
                
                if len(codon_dna) == 3:
                    codon_mrna = codon_dna.replace('T', 'U')
                    amino_acid = codon_table.get(codon_mrna, "X")
                    
                    if amino_acid == "STOP":
                        orf_ended = True
                        # Move our main counter to the position after the STOP codon
                        current_index = i + 3
                        break
                    peptide_seq += amino_acid
            
            # Only save the peptide if it successfully reached a STOP codon
            if orf_ended and len(peptide_seq) > 0:
                peptides_list.append(peptide_seq)
                
            # Security fallback: if a frame doesn't hit a STOP, break the inner loop 
            # and let the main counter advance to avoid infinite loops
            if not orf_ended:
                current_index += 1
        else:
            # If no ATG is found at this exact nucleotide, advance 1 position and check again
            current_index += 1
            
    return peptides_list


def read_fasta(file_path):
    """
    Reads a FASTA file, extracts the header, and joins the sequence lines.
    """
    with open(file_path, "r") as file:
        header = file.readline().strip()
        genome_seq = ""
        for line in file:
            genome_seq += line.strip()
    return header, genome_seq


def save_peptides_to_file(peptides_list, file_path="ebola_results.txt"):
    """
    Takes the list of translated peptides and saves them all
    into a clean, structured text file.
    """
    with open(file_path, "w") as file:
        file.write("=" * 60 + "\n")
        file.write("COMPREHENSIVE TRANSLATION REPORT - MULTI-ORF PIPELINE\n")
        file.write("=" * 60 + "\n")
        file.write(f"Total Proteins/Peptides Extracted: {len(peptides_list)}\n\n")

        for index, peptide in enumerate(peptides_list):
            file.write(f">Peptide_{index +1} | Lenght: {len(peptide)} aa\n")
            file.write(f"{peptide}\n\n")