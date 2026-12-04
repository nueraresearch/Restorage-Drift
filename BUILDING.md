# Building the paper

The released files are built from the two markdown sources; nothing in them is hand-edited.
This records the toolchain, how to install it on a machine without a package manager, and the
commands that rebuild the four built files.

## What it needs

| piece | version used | why |
| :---- | :---- | :---- |
| pandoc | 3.14 (static, linux-amd64) | markdown to PDF and DOCX |
| pdfTeX | TeX Live 2026, via TinyTeX | the PDFs' engine, and the Latin Modern fonts the figures use |
| Python | 3.12 with Pillow, python-docx, pypdf | figures, DOCX table geometry, page counts |

## Installing it without apt

`apt` is not usable on every machine this is built on; the two static installs and a venv are.
All of it needs the network, none of it needs root.

```sh
# pandoc: the static release binary
mkdir -p ~/.local/bin
url=$(curl -fsSL https://api.github.com/repos/jgm/pandoc/releases/latest \
      | grep -o 'https://[^"]*linux-amd64\.tar\.gz' | head -1)
curl -fsSL "$url" -o /tmp/pandoc.tgz && tar xzf /tmp/pandoc.tgz -C /tmp
cp /tmp/pandoc-*/bin/pandoc ~/.local/bin/

# TeX: TinyTeX, which links its binaries into ~/.local/bin itself
wget -qO- "https://yihui.org/tinytex/install-bin-unix.sh" | sh
tlmgr install caption needspace microtype parskip upquote etoolbox soul

# python packages: pip refuses to write to the system environment (PEP 668), so use a venv
python3 -m venv --system-site-packages ~/.venvs/docs
~/.venvs/docs/bin/pip install pillow python-docx pypdf
```

The venv keeps `pypdf` from the system where it is already installed and adds the two the
build needs. TinyTeX ships `float`, `lmodern` and `booktabs`; `caption` is what stops the
first compile, and the rest are pandoc's default template's.

## Rebuilding

```sh
export PATH="$HOME/.local/bin:$PATH"          # pandoc, pdflatex, kpsewhich, tlmgr
~/.venvs/docs/bin/python build.py             # figures, both PDFs, then the quoted-count check
~/.venvs/docs/bin/python make_docx.py         # the two DOCX companions
```

`build.py` pins `SOURCE_DATE_EPOCH` for the child processes and rewrites each PDF's trailer
`/ID` from a digest of the finished file, so two builds of the same sources are byte-identical;
`make_docx.py` pins the zip timestamps and the `core.xml` dates for the same reason. It prints
each PDF's page count, and both of its checker passes carry `--build`: a rebuild changes the four
binaries and the tree being prepared has no tag yet, so a build checks the documents against
their arithmetic and quoted counts and leaves the deposit to the release check.

The figures look for Latin Modern through `kpsewhich`; `LM_FONT_DIR` overrides that lookup on a
machine with no TeX on `PATH`. `figures/make_figures.py` also tries to import
`figures/make_preview.py` for a PNG contact sheet, which this repository does not ship, so that
step reports itself skipped and the figures are still written.

## Checking a build

```sh
export PATH="$HOME/.local/bin:$PATH"
~/.venvs/docs/bin/python check_thresholds.py --build      # documents only; no deposit or tag needed
~/.venvs/docs/bin/python tests/mutation_check.py          # needs the plain checker, so run it after the tag
```

Without `--build` the checker holds the four binaries to the sizes and SHA-256s `DEPOSIT.md`
records, and every listed file to the tag that record names, so it fails after a rebuild until
the deposit is regenerated for the new tag. That is the intended order: build, update the
counts and labels the build moved, tag, then regenerate the inventory with
`python check_thresholds.py --inventory v1.2.1`.
