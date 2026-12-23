# NYSTHIOMETER

**Tags:** [Blank](../TAGS.md#blank), [Utility](../TAGS.md#utility), [Visual](../TAGS.md#visual)

NYSTHIOMETER is a 1 HP panel with a meter that shows how much of the patch is made up of NYSTHI modules. Its menu changes the look of the whole plugin, and it can also unpack and repack Rack patch files.

![NYSTHIOMETER panel](images/NYSTHIOMETER.png)

*The bar rises as you add NYSTHI modules to the patch.*

The bar grows by one step for each HP of NYSTHI modules, and is full at 330 HP. The module has no knobs or jacks.

## Themes

| Menu item | Function |
|---|---|
| **Use DEFAULT NYSTHI THEME** | The standard panels. |
| **USERS THEMES** | Lists the themes in the plugin's `res_users` folder. Two dark themes are included, `spectromas_dark_01` and `spectromas_darknight_02`. |

The choice applies to every NYSTHI module in every patch, because it's stored in the plugin's folder and not in the patch. Panels are drawn when a module is created, so reopen the patch to change the modules that are already in it.

## Unpacking and packing patch files

A `.vcv` patch is a compressed folder, which holds the patch as text along with any files that its modules have stored. To edit the contents by hand:

1. Make a copy of the patch and change its extension from `.vcv` to `.vcvx`.
2. Drag the file onto NYSTHIOMETER. It's replaced by a folder with the same name.
3. Edit the files in the folder.
4. Drag the folder onto NYSTHIOMETER. It's packed into a `.vcv` file beside it, which you can open in Rack.

**Packing deletes the folder** and overwrites any `.vcv` file with the same name, both without asking. Unpacking replaces the `.vcvx` file, so work on a copy.

<!-- bugs
## Bugs

- **If a folder with the name of the new `.vcv` file already exists, packing fails with an error that can crash Rack.** Move or rename that folder first.
-->

## Gotchas

- **Drag one file or folder at a time.** If you drag several, nothing happens.
- **Dropping a file that still ends in `.vcv` opens it in Rack instead of unpacking it.**

[NYSTHIOMETER in the VCV Library](https://library.vcvrack.com/NYSTHI/NYSTHIOMETER)
