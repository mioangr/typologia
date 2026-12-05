# AI memory

## Project and writing preferences

- The project is a Greek-language educational formula book built with Quarto; edit `.qmd` source files rather than generated output.
- Keep explanations concise, organize content by topic, and avoid repeating equivalent formulas.
- Use clear, consistent sign conventions and include SI units when listing physical quantities.
- For motion summary tables, use four columns: description, symbol, equations/explanations, and SI units.
- Center the symbol and SI-units columns in motion tables.
- In Quarto Markdown pipe-table cells rendered to HTML, use `<br/>` for intentional line breaks; ordinary source newlines do not reliably create separate lines in a cell.
- Start each motion page with a “How do we identify this motion?” prompt and practical criteria a student can check.
- When defining collisions, state momentum conservation once before the table; distinguish inelastic from plastic collisions (the latter leave the bodies joined) and give kinetic-energy behavior in its own column without repeating it in definitions.
- Keep this file current when new preferences or recurring build lessons emerge.

## Build lessons

- GitHub Actions renders the books to PDF with Quarto and XeLaTeX, so validate source for both HTML and PDF output when possible.
- Keep LaTeX-only commands such as `\mathrm` inside valid math delimiters. Use `$...$` for inline math and `$$...$$` for display math in Quarto Markdown; never leave math commands in ordinary prose.
- Before committing, run the Physics render locally when Quarto is available and check for unwrapped LaTeX commands if the PDF build fails.
