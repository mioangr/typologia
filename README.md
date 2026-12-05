# Τυπολόγιο Μαθηματικών και Φυσικής

Αρχικό project συγγραφής εκπαιδευτικού τυπολογίου με **Quarto + Markdown**, με στόχο την παραγωγή:

- PDF για εκτύπωση.
- Responsive HTML website για υπολογιστή, tablet και κινητό.

## Απαιτούμενα εργαλεία

- [Quarto](https://quarto.org/docs/get-started/)
- TinyTeX για την παραγωγή PDF με XeLaTeX
- [Python 3](https://www.python.org/) (για την αυτόματη παραγωγή διαγραμμάτων)
- VS Code με προαιρετικές επεκτάσεις Quarto και Python
- Git

## Τοπική παραγωγή

Από τον κεντρικό φάκελο του repository:

```bash
quarto install tinytex
python -m pip install -r requirements.txt
python python/diagrams/generate_unit_circle.py
quarto render .
quarto render Mathematics
quarto render Physics
```

Η εγκατάσταση του TinyTeX απαιτείται μία φορά για την παραγωγή PDF.
Το κεντρικό site και τα δύο βιβλία παράγονται στον φάκελο `_site/`. Τα βιβλία
Μαθηματικών και Φυσικής βρίσκονται αντίστοιχα στα `_site/mathematics/` και
`_site/physics/`.

Για παραγωγή μόνο μίας μορφής:

```bash
quarto render . --to html
quarto render Mathematics --to html
quarto render Mathematics --to pdf
quarto render Physics --to html
quarto render Physics --to pdf
```

## GitHub Pages

1. Δημιούργησε νέο repository στο GitHub και ανέβασε το περιεχόμενο αυτού του φακέλου.
2. Στο repository, άνοιξε **Settings → Pages**.
3. Στο **Build and deployment**, επίλεξε **GitHub Actions**.
4. Κάνε push στο branch `main`. Το workflow θα παράγει το βιβλίο και θα δημοσιεύει την HTML έκδοση.
5. Το PDF θα περιλαμβάνεται επίσης στα παραγόμενα αρχεία του site, εφόσον η παραγωγή PDF ολοκληρωθεί επιτυχώς.

Η διαθεσιμότητα του GitHub Pages για private repositories εξαρτάται από το πρόγραμμα και τις ρυθμίσεις του GitHub.

## Δομή

- `_quarto.yml` και `index.qmd`: κεντρική σελίδα με συνδέσμους προς τα δύο βιβλία.
- `Mathematics/_quarto.yml`: ρυθμίσεις βιβλίου Μαθηματικών.
- `Mathematics/index.qmd`: εισαγωγή και πρώτη σελίδα του βιβλίου Μαθηματικών.
- `Mathematics/HowToUse.qmd`: τελευταίο κεφάλαιο του βιβλίου Μαθηματικών.
- `Physics/_quarto.yml`: ρυθμίσεις βιβλίου Φυσικής.
- `Physics/index.qmd`: περιεχόμενα του βιβλίου Φυσικής.
- `Physics/HowToUse.qmd`: τελευταίο κεφάλαιο του βιβλίου Φυσικής.
- `Physics/`: κεφάλαια Φυσικής, μεταξύ των οποίων οι τέσσερις κινήσεις της
  κινηματικής.
- `Mathematics/`: θεματικά κεφάλαια Μαθηματικών.
- `metadata/concepts.yml`: δομημένα μεταδεδομένα εννοιών.
- `Figures/`: διανυσματικά σχήματα.
- `python/diagrams/`: κώδικας παραγωγής διαγραμμάτων.
- `styles/`: προσαρμογές εμφάνισης.
- `.github/workflows/publish.yml`: αυτόματη παραγωγή και δημοσίευση στο GitHub Pages.

## Αρχή συγγραφής

Τα `.qmd` είναι τα κύρια αρχεία συγγραφής. Δεν επεξεργαζόμαστε χειροκίνητα τα παραγόμενα HTML/PDF. Τα σχήματα μπορούν να είναι SVG και να παράγονται από Python όταν χρειάζεται ακρίβεια ή επαναληψιμότητα.

Οι τάξεις διδασκαλίας που εμφανίζονται στο πιλοτικό υλικό είναι ενδεικτικές και πρέπει να επαληθευτούν από τα επίσημα σχολικά βιβλία και προγράμματα σπουδών πριν θεωρηθούν οριστικές.
