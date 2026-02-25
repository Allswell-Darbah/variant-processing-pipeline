#!/usr/bin/env python3
"""
Generate a comprehensive PDF report for the COMPLETE_PIPELINE notebook.
"""

from fpdf import FPDF
import os

# Font paths
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
FONT_REGULAR = os.path.join(FONT_DIR, "DejaVuSans.ttf")
FONT_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
FONT_MONO = os.path.join(FONT_DIR, "DejaVuSansMono.ttf")

# Font family names used throughout
F = "DejaVu"       # sans-serif
FM = "DejaVuMono"  # monospace

BULLET = "\u2022"  # bullet character


class PipelineReport(FPDF):
    """Custom PDF class with headers/footers."""

    def _setup_fonts(self):
        self.add_font(F, "", FONT_REGULAR)
        self.add_font(F, "B", FONT_BOLD)
        self.add_font(FM, "", FONT_MONO)

    def header(self):
        self.set_font(F, "B", 9)
        self.set_text_color(100, 100, 100)
        self.cell(0, 6, "MYOT Complete Pipeline - Notebook Analysis Report", align="C")
        self.ln(4)
        self.set_draw_color(41, 128, 185)
        self.set_line_width(0.4)
        self.line(10, self.get_y(), self.w - 10, self.get_y())
        self.ln(4)

    def footer(self):
        self.set_y(-15)
        self.set_font(F, "", 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")

    # ── Helpers ──────────────────────────────────────────────────────────────
    def section_title(self, num, title):
        self.ln(4)
        self.set_fill_color(41, 128, 185)
        self.set_text_color(255, 255, 255)
        self.set_font(F, "B", 14)
        self.cell(0, 10, f"  {num}. {title}", fill=True, new_x="LMARGIN", new_y="NEXT")
        self.ln(3)
        self.set_text_color(0, 0, 0)

    def sub_title(self, title):
        self.ln(2)
        self.set_font(F, "B", 12)
        self.set_text_color(41, 128, 185)
        self.cell(0, 8, title, new_x="LMARGIN", new_y="NEXT")
        self.set_text_color(0, 0, 0)
        self.ln(1)

    def sub_sub_title(self, title):
        self.ln(2)
        self.set_font(F, "B", 10)
        self.set_text_color(80, 80, 80)
        self.cell(0, 7, title, new_x="LMARGIN", new_y="NEXT")
        self.set_text_color(0, 0, 0)
        self.ln(1)

    def body_text(self, txt):
        self.set_font(F, "", 10)
        self.multi_cell(0, 5.5, txt)
        self.ln(1)

    def bullet(self, txt, indent=10):
        self.set_font("Helvetica", "", 10)
        x = self.get_x()
        self.set_x(x + indent)
        self.cell(4, 5.5, chr(8226))  # bullet char
        self.multi_cell(0, 5.5, txt)
        self.ln(0.5)

    def bold_bullet(self, bold_part, normal_part, indent=10):
        x = self.get_x()
        self.set_x(x + indent)
        self.set_font("Helvetica", "", 10)
        self.cell(4, 5.5, chr(8226))
        self.set_font("Helvetica", "B", 10)
        self.write(5.5, bold_part)
        self.set_font("Helvetica", "", 10)
        self.write(5.5, normal_part)
        self.ln(6)

    def table_row(self, cols, widths, bold=False, fill=False):
        style = "B" if bold else ""
        self.set_font("Helvetica", style, 9)
        if fill:
            self.set_fill_color(230, 240, 250)
        h = 6
        for i, (col, w) in enumerate(zip(cols, widths)):
            self.cell(w, h, col, border=1, fill=fill)
        self.ln(h)

    def code_block(self, txt):
        self.set_font("Courier", "", 8.5)
        self.set_fill_color(245, 245, 245)
        self.set_draw_color(200, 200, 200)
        x = self.get_x()
        self.set_x(x + 5)
        self.multi_cell(self.w - 25, 4.8, txt, border=1, fill=True)
        self.ln(2)
        self.set_font("Helvetica", "", 10)


def build_pdf(output_path):
    pdf = PipelineReport()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()

    # ═══════════════════════════════════════════════════════════════════════
    # COVER
    # ═══════════════════════════════════════════════════════════════════════
    pdf.ln(25)
    pdf.set_font("Helvetica", "B", 28)
    pdf.set_text_color(41, 128, 185)
    pdf.cell(0, 15, "MYOT Complete Pipeline", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 16)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(0, 10, "Notebook Analysis Report", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(8)
    pdf.set_draw_color(41, 128, 185)
    pdf.set_line_width(0.6)
    pdf.line(60, pdf.get_y(), pdf.w - 60, pdf.get_y())
    pdf.ln(10)
    pdf.set_font("Helvetica", "", 11)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 7, "Notebook: COMPLETE_PIPELINE.ipynb", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 7, "Gene: MYOT (Myotilin)", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 7, "Date: February 2026", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 7, "Total Cells: 202", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(15)

    # Table of contents
    pdf.set_font("Helvetica", "B", 14)
    pdf.set_text_color(41, 128, 185)
    pdf.cell(0, 10, "Table of Contents", new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(0, 0, 0)
    pdf.set_font("Helvetica", "", 11)
    toc = [
        "1. Libraries, Imports & How to Run the Notebook",
        "    1.1 Required Third-Party Libraries",
        "    1.2 Required External Tools",
        "    1.3 Project-Specific Custom Modules",
        "    1.4 Python Standard Library Modules",
        "    1.5 How to Run This Notebook",
        "2. Detailed Pipeline-by-Pipeline Explanation",
        "    2.1 Pipeline 1: BLAST Search & Analysis",
        "    2.2 Pipeline 2: Taxonomy Categorization",
        "    2.3 Pipeline 3: Extended Taxonomy & Common Names",
        "    2.4 Pipeline 4: MSA (Clustal Omega) & Conservation",
        "    2.5 Pipeline 5: gnomAD Variant Analysis",
        "    2.6 Pipeline 6: ClinVar Clinical Variant Analysis",
        "3. Complete Pipeline Summary",
    ]
    for item in toc:
        pdf.cell(0, 6, item, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)

    # ═══════════════════════════════════════════════════════════════════════
    # SECTION 1
    # ═══════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("1", "Libraries, Imports & How to Run the Notebook")

    # 1.1 ─────────────────────────────────────────────────────────────────
    pdf.sub_title("1.1 Required Third-Party Libraries (pip install)")

    libs = [
        ["pandas", "DataFrames, CSV I/O, data manipulation", "pip install pandas"],
        ["numpy", "Numerical arrays, math operations", "pip install numpy"],
        ["matplotlib", "All plotting (histograms, lollipops, scatter,\npie charts, heatmaps)", "pip install matplotlib"],
        ["seaborn", "Enhanced box plots, style presets", "pip install seaborn"],
        ["requests", "HTTP calls to gnomAD API, NCBI E-utilities,\nGBIF, ITIS, EOL APIs", "pip install requests"],
        ["biopython", "NCBI Taxonomy lookups via Bio.Entrez\n(esearch / efetch)", "pip install biopython"],
        ["IPython", "display(), HTML(), Image() for inline\nnotebook rendering", "Bundled with Jupyter"],
    ]
    w = [30, 75, 85]
    pdf.table_row(["Library", "Purpose", "Install Command"], w, bold=True, fill=True)
    for row in libs:
        pdf.table_row(row, w)

    # 1.2 ─────────────────────────────────────────────────────────────────
    pdf.sub_title("1.2 Required External Tools (System-Level)")

    pdf.body_text(
        "Clustal Omega (clustalo) - Required for Multiple Sequence Alignment.\n"
        "Install via: conda install -c bioconda clustalo\n"
        "Or download from http://www.clustal.org/omega/"
    )

    # 1.3 ─────────────────────────────────────────────────────────────────
    pdf.sub_title("1.3 Project-Specific Custom Modules")

    pdf.body_text(
        "These are imported from a local src/ directory and must be present on the system:"
    )
    modules = [
        ("sequence.input_handler.SequenceInputHandler", " - Validates input protein sequences"),
        ("blast.blast_runner.BlastRunner / BlastHit", " - Runs NCBI BLAST (remote or local)"),
        ("blast.results_processor.BlastResultsProcessor", " - Processes raw BLAST results into statistics"),
        ("reporting.blast_reporter.BlastReporter", " - Generates reports/visualizations from BLAST"),
        ("alignment.msa_runner.MSARunner", " - Manages MSA tool selection and execution"),
    ]
    for bold, normal in modules:
        pdf.bold_bullet(bold, normal)

    # 1.4 ─────────────────────────────────────────────────────────────────
    pdf.sub_title("1.4 Python Standard Library Modules Used")

    pdf.body_text(
        "argparse, sys, os, json, csv, pathlib.Path, datetime, time, re, logging, "
        "typing (Optional, Union, List, Dict), concurrent.futures.ThreadPoolExecutor, "
        "collections.Counter, collections.defaultdict, subprocess, shutil, "
        "xml.etree.ElementTree"
    )

    # 1.5 ─────────────────────────────────────────────────────────────────
    pdf.sub_title("1.5 How to Run This Notebook")

    steps = [
        ("Step 1 - Install dependencies: ",
         "pip install pandas numpy matplotlib seaborn requests biopython\n"
         "Also install Clustal Omega via conda or manual download."),
        ("Step 2 - Custom modules: ",
         "Ensure the custom src/ modules exist at the path referenced in the notebook, "
         "or adjust sys.path.insert(0, ...) to your local project structure."),
        ("Step 3 - Open the notebook: ",
         "Open COMPLETE_PIPELINE.ipynb in Jupyter Lab/Notebook or VSCode."),
        ("Step 4 - Run cells sequentially: ",
         "Section 1 (Cells 1-3): Load ALL libraries, BLAST data, plotting config.\n"
         "Section 2: Define ALL functions (BLAST, taxonomy, categorization, MSA, plotting).\n"
         "Section 3: Execute the BLAST pipeline (takes 30-60 minutes for remote NCBI BLAST).\n"
         "Section 4: Display BLAST distribution plots.\n"
         "Section 5: Extended taxonomy retrieval from NCBI.\n"
         "Sections 6+: GBIF common name fill, MSA/Conservation, gnomAD, ClinVar."),
        ("Step 5 - Internet required: ",
         "The notebook calls NCBI BLAST, NCBI Taxonomy, gnomAD GraphQL API, "
         "ClinVar E-utilities, GBIF, ITIS, and EOL APIs live."),
        ("Step 6 - Gene customization: ",
         "Hardcoded for MYOT (Myotilin). Change GENE_NAME, QUERY_SEQUENCE, and "
         "MYOT_CANONICAL_SEQUENCE to analyze a different gene."),
    ]
    for bold, normal in steps:
        pdf.bold_bullet(bold, normal)

    # ═══════════════════════════════════════════════════════════════════════
    # SECTION 2
    # ═══════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("2", "Detailed Pipeline-by-Pipeline Explanation")

    # 2.1 ─────────────────────────────────────────────────────────────────
    pdf.sub_title("2.1 Pipeline 1: BLAST Search & Analysis")

    pdf.sub_sub_title("How It Starts")
    pdf.body_text(
        "The AllsWellBlast class is instantiated and run_analysis() is called with the following "
        "arguments: gene=MYOT, database=nr (NCBI non-redundant), max_hits=2000, evalue=0.001. "
        "It can operate in three input modes: raw sequence string, FASTA file, or cached JSON."
    )

    pdf.sub_sub_title("How It Works (Step by Step)")
    steps = [
        ("1. Input Validation: ", "SequenceInputHandler validates the protein sequence "
         "(40 amino acids of the MYOT motif)."),
        ("2. BLAST Execution: ", "BlastRunner.run_blast() sends the protein query to NCBI's "
         "remote BLASTp against the nr database with word_size=3 and evalue=0.001."),
        ("3. Results Processing: ", "BlastResultsProcessor calculates statistics (identity, "
         "coverage, e-value, bit score) for each hit."),
        ("4. Report Generation: ", "BlastReporter generates initial distribution plots "
         "(identity, e-value, coverage histograms)."),
    ]
    for bold, normal in steps:
        pdf.bold_bullet(bold, normal)

    pdf.sub_sub_title("Filtering Criteria")
    pdf.bullet("E-value cutoff: <= 0.001 (applied during BLAST and again for quality filtering)")
    pdf.bullet("Identity cutoff: >= 30%")
    pdf.bullet("Coverage cutoff: >= 50%")

    pdf.sub_sub_title("Data Saved")
    pdf.bullet("blast_output.json - All raw BLAST hits with metadata (accession, organism, "
               "evalue, identity, coverage, bit_score, sequences)")
    pdf.bullet("BLAST distribution plots (identity, e-value, coverage PNGs)")

    pdf.sub_sub_title("Plots Generated from BLAST Data")
    pdf.body_text(
        "The function create_blast_hit_distribution_and_category_plots() converts BLAST hits "
        "into a DataFrame with columns: accession, organism, common_name, Animal_Category, "
        "coverage, percent_identity, evalue, bit_score. Each organism is categorized using "
        "categorize_organism_strict(). Then the following plots are created:"
    )

    blast_plots = [
        ["4 Histograms", "Coverage, Percent Identity, E-value (-log10),\nBit Score with transparent 'All hits' overlay +\nper-category colored overlays"],
        ["3 Pie Charts", "Species composition within e-value regions,\nidentity regions, and coverage regions"],
        ["2 Box Plots", "Coverage and Identity distributions grouped\nby Animal Category"],
        ["2 Scatter Plots", "Coverage vs Identity, Coverage vs E-value\n(log scale) colored by Animal Category"],
    ]
    w2 = [40, 150]
    pdf.table_row(["Plot Type", "Description"], w2, bold=True, fill=True)
    for row in blast_plots:
        pdf.table_row(row, w2)

    # 2.2 ─────────────────────────────────────────────────────────────────
    pdf.add_page()
    pdf.sub_title("2.2 Pipeline 2: Taxonomy Categorization (3-Stage Strict)")

    pdf.sub_sub_title("How It Works")
    pdf.body_text(
        "Every BLAST hit organism is classified into one of 10 categories: Birds, Amphibians, "
        "Reptiles, Marsupials, Monotremes, Equids, Primates, Fishes, Invertebrates, Placental. "
        "There is NO 'Other' category - unresolvable organisms are marked 'Unresolved'."
    )

    pdf.sub_sub_title("3-Stage Classification Strategy")

    pdf.bold_bullet("Stage 1 - Manual Overrides: ",
                    "Special organisms like 'uncultured', 'synthetic', 'cloning vector' "
                    "are immediately flagged as Unresolved.")
    pdf.bold_bullet("Stage 2 - Hand-Curated Genus Lists: ",
                    "~400+ genera are hard-coded across the 10 categories. If the genus "
                    "(first word of scientific name, lowercased) matches any list, it is "
                    "instantly assigned. This is fast and authoritative.")
    pdf.bold_bullet("Stage 3 - NCBI Taxonomy Fallback: ",
                    "For unknown genera, the notebook queries NCBI E-utilities "
                    "(esearch.fcgi -> efetch.fcgi) to retrieve the full taxonomic lineage. "
                    "The lineage is parsed for known clades: 'Aves' -> Birds, 'Mammalia' + "
                    "'Eutheria' -> Placental, 'Primates' -> Primates, 'Actinopterygii' -> "
                    "Fishes, 'Arthropoda' -> Invertebrates, etc. If the lineage is insufficient, "
                    "the organism is marked Unresolved.")

    pdf.sub_sub_title("The 10 Animal Categories")
    cats = ["Birds", "Amphibians", "Reptiles", "Marsupials", "Monotremes",
            "Equids", "Primates", "Fishes", "Invertebrates", "Placental"]
    for c in cats:
        pdf.bullet(c)

    pdf.sub_sub_title("Data Saved")
    pdf.bullet("blast_category_assignments.csv - organism, genus, final_category, source_of_assignment")
    pdf.bullet("blast_unresolved_taxa.csv - audit file for unresolved organisms")
    pdf.bullet("ncbi_taxonomy_cache.json - on-disk cache to avoid re-querying NCBI across runs")

    # 2.3 ─────────────────────────────────────────────────────────────────
    pdf.sub_title("2.3 Pipeline 3: Extended Taxonomy & Common Name Resolution")

    pdf.sub_sub_title("How It Works")
    pdf.body_text(
        "Iterates over all unique organisms from BLAST hits and queries NCBI Taxonomy for "
        "each one (esearch + efetch). Extracts: TaxID, common name (GenbankCommonName), "
        "kingdom, phylum, class, infraclass, order, family."
    )

    pdf.sub_sub_title("Multi-Source Common Name Resolution")
    pdf.body_text(
        "For species missing common names, a multi-source resolution function queries "
        "4 APIs IN PARALLEL using ThreadPoolExecutor (max_workers=4):"
    )
    pdf.bold_bullet("1. NCBI Taxonomy ", "(highest priority) - GenbankCommonName or CommonName")
    pdf.bold_bullet("2. GBIF ", "(Global Biodiversity Information Facility) - vernacularNames endpoint")
    pdf.bold_bullet("3. ITIS ", "(Integrated Taxonomic Information System) - getCommonNamesFromTSN")
    pdf.bold_bullet("4. EOL ", "(Encyclopedia of Life) - vernacularNames from page endpoint")

    pdf.body_text(
        "Selection Algorithm: If only one source returns a name, use it. Otherwise, use "
        "priority order (NCBI > GBIF > ITIS > EOL). For ties, use majority voting with "
        "priority-based tie-breaking. Returns 'N/A' if all sources fail."
    )

    pdf.sub_sub_title("Data Saved")
    pdf.bullet("Taxonomy/blast_hits_taxonomy.csv - Full taxonomy for every BLAST hit including "
               "species_name, common_name, tax_id, kingdom, phylum, class, infraclass, order, "
               "family, evalue, bit_score, identity, coverage, and all sequence fields")

    # 2.4 ─────────────────────────────────────────────────────────────────
    pdf.add_page()
    pdf.sub_title("2.4 Pipeline 4: Multiple Sequence Alignment & Conservation")

    pdf.sub_sub_title("How It Works")
    steps = [
        ("1. FASTA Creation: ", "create_fasta_from_hits() writes BLAST hit sequences to FASTA "
         "format with headers: >organism|common_name|category|evalue=X|bitscore=Y|coverage=Z|identity=W"),
        ("2. Clustal Omega Execution: ", "Runs: clustalo -i input.fasta -o output.aln "
         "--guidetree-out tree.dnd --distmat-out distmat.txt --full --percent-id --force"),
        ("3. Alignment Parsing: ", "The aligned FASTA is parsed, and each sequence is mapped "
         "to its Animal Category via the same categorize_organism() function."),
        ("4. Conservation Calculation: ", "Per-position conservation is computed using Clustal "
         "Omega's method: fully conserved (*), strongly conserved (:), weakly conserved (.). "
         "Gaps are preserved but excluded from conservation statistics."),
        ("5. Species Representative HTML: ", "Groups by species name, selects the best "
         "representative per species using sort key: lowest E-value -> highest coverage -> "
         "highest identity -> highest bit score. Generates an interactive HTML alignment "
         "visualization with ClustalX amino acid coloring scheme."),
    ]
    for bold, normal in steps:
        pdf.bold_bullet(bold, normal)

    pdf.sub_sub_title("Data Saved")
    pdf.bullet("MSA_Clustering/MYOT_alignment.fasta - Aligned sequences")
    pdf.bullet("MSA_Clustering/MYOT_guidetree.dnd - Phylogenetic guide tree")
    pdf.bullet("MSA_Clustering/MYOT_distmat.txt - Distance matrix")
    pdf.bullet("HTML alignment visualizations (per-category and all-hits)")

    pdf.sub_sub_title("Plots Generated")
    pdf.bullet("Conservation landscape grids (per Animal Category)")
    pdf.bullet("Conservation overlay plots (all categories superimposed)")
    pdf.bullet("Species representative HTML alignment with ClustalX coloring")

    # 2.5 ─────────────────────────────────────────────────────────────────
    pdf.add_page()
    pdf.sub_title("2.5 Pipeline 5: gnomAD Variant Analysis")

    pdf.sub_sub_title("How It Starts")
    pdf.body_text(
        "Auto-detects GENE_NAME (defaults to 'MYOT'). Sets output directory to gnomAD/. "
        "Connects to the gnomAD GraphQL API at https://gnomad.broadinstitute.org/api."
    )

    pdf.sub_sub_title("Step-by-Step Process")

    pdf.bold_bullet("Cell 2 - API Helper: ",
                    "Defines run_gnomad_query() which sends GraphQL POST requests "
                    "to the gnomAD API with 120-second timeout.")

    pdf.bold_bullet("Cell 3 - Gene Coordinates: ",
                    "Queries gnomAD for gene metadata using GraphQL query GeneInfo. "
                    "Returns Ensembl gene ID, MANE Select transcript ID, and "
                    "chromosomal coordinates (chrom, start, stop).")

    pdf.bold_bullet("Cell 4 - Fetch ALL Variants: ",
                    "Queries gnomAD v4.1 (gnomad_r4 dataset) for ALL variants in the "
                    "gene. Returns: variant_id, hgvsc, hgvsp, consequence, transcript_id, "
                    "genome {ac, an}, exome {ac, an}.")

    pdf.sub_sub_title("gnomAD Filtering Process (2-Pass)")

    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 7, "Pass 1 - Reference Allele Numbers:", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 10)
    pdf.bullet("Collects all genome.an and exome.an values from variants that have them")
    pdf.bullet("Computes MEDIAN AN for each dataset as reference")
    pdf.bullet("Used when a variant has null for genome/exome data (meaning the cohort was "
               "sequenced but AC=0 for that variant)")

    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 7, "Pass 2 - Build Records & Apply Filter:", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 10)
    pdf.body_text("For EVERY variant from the API, the pipeline computes:")
    pdf.bullet("joint_ac = genome_ac + exome_ac (using 0 if null)")
    pdf.bullet("joint_an = genome_an + exome_an (using median reference AN if null)")
    pdf.bullet("joint_af = joint_ac / joint_an")
    pdf.bullet("protein_pos = extracted from HGVSp using regex [A-Za-z](\\d+)")

    pdf.body_text("RAW list: All variants are stored (no filtering).")
    pdf.body_text("FILTERED list: A variant passes the filter if ALL of the following are true:")
    pdf.bullet("Consequence is one of: missense_variant, stop_gained, stop_lost, "
               "frameshift_variant, splice_acceptor_variant, splice_donor_variant, start_lost, "
               "protein_altering_variant, inframe_insertion, inframe_deletion")
    pdf.bullet("transcript_id matches the canonical/MANE Select transcript")
    pdf.bullet("protein_pos is valid (not None)")

    pdf.sub_sub_title("Motif Region Definition")
    pdf.bullet("Motif region: protein positions 212-252")
    pdf.bullet("Threonine of interest: position 232 (motif position 21)")

    pdf.sub_sub_title("Data Saved")
    gnomad_data = [
        ["MYOT_gnomad_raw_variants\n.json / .csv", "ALL variants (every consequence type,\nevery transcript)"],
        ["MYOT_gnomad_filtered_variants\n.json / .csv", "Only protein-altering variants on\ncanonical transcript with valid\nprotein position"],
    ]
    w3 = [65, 125]
    pdf.table_row(["File", "Content"], w3, bold=True, fill=True)
    for row in gnomad_data:
        pdf.table_row(row, w3)

    pdf.sub_sub_title("AF Tier Color Scheme (Used Across All gnomAD Plots)")
    af_tiers = [
        ["Ultra-rare (AF < 1e-5)", "Red (#d62728)"],
        ["Very rare (1e-5 to 1e-4)", "Orange (#ff7f0e)"],
        ["Rare (1e-4 to 0.001)", "Yellow (#e6c619)"],
        ["Low frequency (0.001 to 0.01)", "Green (#2ca02c)"],
        ["Common (AF > 0.01)", "Blue (#1f77b4)"],
    ]
    w4 = [85, 55]
    pdf.table_row(["Tier", "Color"], w4, bold=True, fill=True)
    for row in af_tiers:
        pdf.table_row(row, w4)

    pdf.sub_sub_title("Plots Generated")
    gnomad_plots = [
        ["Lollipop (Raw vs Filtered)", "AF by protein position, colored by AF tier,\nThr232 highlighted. Y-axis log scale."],
        ["Scatter Dot+Line\n(Raw vs Filtered)", "AF as connected dots along protein position.\nMotif region yellow shading, Thr232 highlighted."],
        ["AF Histogram\n(Raw vs Filtered)", "Distribution of log10(AF). Each bar colored\nby AF tier. Count labels on bars."],
        ["Consequence Breakdown\n(Raw vs Filtered)", "Horizontal bar chart counting variants per\nconsequence type."],
        ["Consequence Pie\n(Raw vs Filtered)", "Top 7 consequence types as proportional\npie chart."],
        ["Motif Region Scatter\n(Raw vs Filtered)", "Zoomed to positions 212-252. AF tier coloring,\nThr232 annotated with arrow and star."],
        ["Threonine Position Table", "Tabular printout of all variants at position\n232 with variant_id, HGVSp, consequence,\nAC, AN, AF."],
    ]
    w5 = [55, 135]
    pdf.table_row(["Plot", "Description"], w5, bold=True, fill=True)
    for row in gnomad_plots:
        pdf.table_row(row, w5)

    # 2.6 ─────────────────────────────────────────────────────────────────
    pdf.add_page()
    pdf.sub_title("2.6 Pipeline 6: ClinVar Clinical Variant Analysis")

    pdf.sub_sub_title("How It Starts")
    pdf.body_text(
        "Auto-detects GENE_NAME (defaults to 'MYOT'). Sets transcript = NM_006790.3, "
        "motif region = 212-252, Threonine position = 232."
    )

    pdf.sub_sub_title("Step-by-Step Process")

    pdf.bold_bullet("HGVS Parsing: ", "extract_protein_position_from_hgvs() handles multiple "
                    "ClinVar name formats:\n"
                    "  p.Thr232Ile -> 232\n"
                    "  NP_006781.1:p.Thr232Ile -> 232\n"
                    "  NM_006790.3(MYOT):c.694A>G (p.Thr232Ala) -> 232")

    pdf.bold_bullet("Fetch ClinVar from NCBI: ", "fetch_clinvar_variants_ncbi() performs:\n"
                    "  1) esearch.fcgi?db=clinvar&term=MYOT[GENE]&retmax=10000 -> gets all variant IDs\n"
                    "  2) esummary.fcgi in batches of 200 -> gets title, classification, review_status\n"
                    "  3) Extracts HGVSp from NCBI title format using regex\n"
                    "  4) Parses germline_classification.description")

    pdf.sub_sub_title("ClinVar Filtering Process")

    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 7, "Classification into 4 Categories:", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 10)
    pdf.bullet("Pathogenic: contains 'pathogenic' AND does NOT contain 'benign'")
    pdf.bullet("Benign: contains 'benign'")
    pdf.bullet("VUS: contains 'uncertain' or 'vus'")
    pdf.bullet("Other: everything else")

    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 7, "Motif Region Filter:", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 10)
    pdf.bullet("Keeps only variants where MOTIF_START (212) <= position <= MOTIF_END (252)")

    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 7, "Position-Level Aggregation:", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 10)
    pdf.bullet("For each position 212-252, counts pathogenic, benign, VUS, and other variants")

    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 7, "Position Interpretation Rules:", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 10)
    pdf.bullet("clinically_significant: >= 1 pathogenic variant at that position")
    pdf.bullet("likely_tolerant: benign > 0 AND VUS = 0")
    pdf.bullet("uncertain: VUS > 0 AND benign = 0")
    pdf.bullet("mixed: both benign and VUS present")
    pdf.bullet("no_data: no variants at that position")

    pdf.sub_sub_title("Data Saved")
    clinvar_data = [
        ["clinvar_variants.json", "Raw JSON from NCBI API (all variants\nfor MYOT gene)"],
        ["MYOT_clinvar_all_variants.csv", "All parsed variants with position, name,\nclassification, category"],
        ["MYOT_clinvar_motif_variants.csv", "Only variants in motif region 212-252"],
        ["MYOT_clinvar_position_summary.csv", "Position-level aggregation (pathogenic_count,\nbenign_count, vus_count, interpretation)"],
        ["MYOT_clinvar_report.txt", "Human-readable summary report"],
    ]
    w6 = [70, 120]
    pdf.table_row(["File", "Content"], w6, bold=True, fill=True)
    for row in clinvar_data:
        pdf.table_row(row, w6)

    pdf.sub_sub_title("Plots Generated")
    clinvar_plots = [
        ["Variant Distribution\n(Stacked Bar)", "Positions 212-252 on x-axis, stacked bars\nof pathogenic (red), benign (green), VUS\n(yellow). Thr232 marked with purple line."],
        ["Classification Pie", "Pie chart of position interpretations\n(clinically_significant, likely_tolerant,\nuncertain, mixed, no_data)."],
        ["Summary Dashboard\n(12-panel)", "2 rows (Raw vs Motif-filtered), each with\n6 panels: pie, histogram, bar chart, lollipop,\nbox plot, heatmap."],
        ["All Variants T/S\nHighlighted (Full)", "Lollipop of ALL ClinVar variants across full\nprotein with Thr positions (gold stars) and\nSer positions highlighted separately."],
        ["All Variants T/S\nHighlighted (Motif)", "Same as above but zoomed to motif region\n212-252 with individual position ticks."],
    ]
    w7 = [55, 135]
    pdf.table_row(["Plot", "Description"], w7, bold=True, fill=True)
    for row in clinvar_plots:
        pdf.table_row(row, w7)

    # ═══════════════════════════════════════════════════════════════════════
    # SECTION 3 - SUMMARY
    # ═══════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("3", "Complete Pipeline Summary")

    pdf.body_text(
        "This notebook implements a 7-stage integrated bioinformatics pipeline for analyzing "
        "the MYOT (Myotilin) gene, specifically focused on a protein motif region (positions "
        "212-252) containing a threonine of interest at position 232."
    )

    stages = [
        ("Stage 1 - BLAST Search: ",
         "Runs remote NCBI BLASTp of the MYOT motif against the nr database (up to 2000 hits, "
         "E-value <= 0.001). Saves raw results as JSON."),

        ("Stage 2 - Taxonomy Categorization: ",
         "Every BLAST hit organism is classified into one of 10 animal categories (Birds, "
         "Amphibians, Reptiles, Marsupials, Monotremes, Equids, Primates, Fishes, Invertebrates, "
         "Placental) using a 3-stage strategy: manual overrides -> hand-curated genus lists -> "
         "NCBI Taxonomy API fallback. No 'Other' category exists; unresolvable organisms are "
         "audited separately."),

        ("Stage 3 - Extended Taxonomy & Common Names: ",
         "Retrieves full NCBI taxonomy (kingdom through family) and resolves common names from "
         "4 parallel API sources (NCBI, GBIF, ITIS, EOL) with priority-based voting."),

        ("Stage 4 - BLAST Visualization: ",
         "Generates ~11 publication-quality plots (histograms, pie charts, box plots, scatter "
         "plots) of BLAST hit distributions, all colored by Animal Category."),

        ("Stage 5 - Multiple Sequence Alignment & Conservation: ",
         "Runs Clustal Omega on BLAST hit sequences, computes per-position conservation, "
         "generates HTML alignment visualizations with ClustalX amino acid coloring, and "
         "produces conservation landscape plots per animal category."),

        ("Stage 6 - gnomAD Population Variant Analysis: ",
         "Queries the gnomAD v4.1 GraphQL API for all variants in MYOT, computes joint allele "
         "frequencies (genome + exome), filters to protein-altering variants on the canonical "
         "transcript, and generates 7 plot types (lollipops, scatter, histograms, consequence "
         "breakdowns, motif zoom-ins) with AF tier coloring."),

        ("Stage 7 - ClinVar Clinical Variant Analysis: ",
         "Fetches all ClinVar variants for MYOT from NCBI E-utilities, classifies them "
         "(pathogenic/benign/VUS/other), aggregates by protein position in the motif region, "
         "interprets clinical significance per position, and generates 5 plot types (stacked "
         "bars, pie charts, 12-panel dashboards, T/S highlighted lollipops)."),
    ]
    for bold, normal in stages:
        pdf.bold_bullet(bold, normal)

    pdf.ln(5)
    pdf.sub_sub_title("Key Outputs")
    pdf.body_text(
        "The pipeline produces a comprehensive directory structure with:"
    )
    pdf.bullet("JSON and CSV data files for every stage")
    pdf.bullet("PNG plots at 150-300 DPI (publication quality)")
    pdf.bullet("HTML alignment visualizations with interactive amino acid coloring")
    pdf.bullet("Audit CSVs for unresolved taxonomy and category assignments")
    pdf.bullet("Human-readable text reports for ClinVar analysis")

    pdf.ln(3)
    pdf.sub_sub_title("Output Directory Structure")
    pdf.code_block(
        "COMPLETED_PIPELINE_02_11_2026/\n"
        "  Blast_Analysis/\n"
        "    blast_output.json\n"
        "    blast_hit_plots/          (11 PNG plots)\n"
        "    Taxonomy/\n"
        "      blast_hits_taxonomy.csv\n"
        "  blast_results_by_category/  (per-category folders)\n"
        "  MSA_Clustering/\n"
        "    MYOT_alignment.fasta\n"
        "    MYOT_guidetree.dnd\n"
        "    MYOT_distmat.txt\n"
        "    all_html_alignments/      (HTML files)\n"
        "  Conservation_Landscapes/\n"
        "    all_categories_conservation_grid.png\n"
        "    all_categories_conservation_overlay.png\n"
        "  gnomAD/\n"
        "    MYOT_gnomad_raw_variants.json / .csv\n"
        "    MYOT_gnomad_filtered_variants.json / .csv\n"
        "    (7 PNG plots)\n"
        "  ClinVar_Analysis/\n"
        "    clinvar_variants.json\n"
        "    data/   (3 CSV files)\n"
        "    plots/  (5 PNG plots)\n"
        "    reports/MYOT_clinvar_report.txt\n"
        "  checkpoints/               (4-stage resumption)"
    )

    pdf.ln(5)
    pdf.set_font("Helvetica", "I", 10)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 7, "All outputs are centered on understanding evolutionary conservation and",
             align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 7, "clinical variant landscape of the MYOT protein motif.",
             align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(0, 0, 0)

    # ── Save ─────────────────────────────────────────────────────────────
    pdf.output(output_path)
    return output_path


if __name__ == "__main__":
    out = "/home/allswell/Downloads/COMPLETED_PIPELINE_02_11_2026/MYOT_Pipeline_Analysis_Report.pdf"
    build_pdf(out)
    print(f"PDF generated: {out}")
    print(f"Size: {os.path.getsize(out) / 1024:.1f} KB")
