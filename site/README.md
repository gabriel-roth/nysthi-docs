# Building the site

The website is the `docs` folder. Part of it is built from the pages in `modules`.

```
pip install -r site/requirements.txt
python3 site/build.py
```

Run it after any edit, and commit what it changes. `python3 site/build.py --check` writes nothing, and fails if something is out of date.

If it finds a mistake, such as a broken link or a missing picture, it lists the problems and writes nothing.

## Edit these

| File | Contents |
|---|---|
| `modules/*.md` | The module pages, including each module's name and tags |
| `modules/images/*.png` | The panel pictures |
| `README.md` | The site's About page, apart from the module list |
| `site/catalog.json` | The order of the modules, with each one's section, family, short description, and extra search words |
| `docs/index.html` | The page itself: styles, search, and how each graph is drawn |
| `docs/graphs.json` | The measurements behind the graphs |

## Don't edit these

They're overwritten by the build: `docs/docs.json`, `docs/index.json`, `docs/pics-*.json`, `site/pictures.json`, the module list in `README.md`, and everything in `TAGS.md` below its introduction.

## Marks in the module pages

- `<!-- graph: name -->` shows a graph. The name must be in both `docs/index.html` and `docs/graphs.json`.
- `<!-- fold -->` on the line before a table hides it behind "Show as a table."
- `<!-- bugs ... -->` is a private note. It's left out of the site, but anyone can read it in the repository.

## Adding a module

Add its page and picture to `modules`, and a line for it in `site/catalog.json`. The build then points out the places in `docs/index.html` that give the number of modules.
