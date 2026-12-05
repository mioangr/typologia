# AI memory

## Project and writing preferences

- The project is a Greek-language educational formula book built with Quarto; edit `.qmd` source files rather than generated output.
- Keep explanations concise, organize content by topic, and avoid repeating equivalent formulas.
- Use clear, consistent sign conventions and include SI units when listing physical quantities.
- For motion summary tables, use four columns: description, symbol, equations/explanations, and SI units.
- Keep this file current when new preferences or recurring build lessons emerge.

## Build lessons

- GitHub Actions renders the books to PDF with Quarto and XeLaTeX, so validate source for both HTML and PDF output when possible.
- Keep LaTeX-only commands such as `\mathrm` inside valid math delimiters. Use `$...$` for inline math and `$$...$$` for display math in Quarto Markdown; never leave math commands in ordinary prose.
- Before committing, run the Physics render locally when Quarto is available and check for unwrapped LaTeX commands if the PDF build fails.
