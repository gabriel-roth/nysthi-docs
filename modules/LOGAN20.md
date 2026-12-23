# LOGAN20 logger

**Tags:** [Recording](../TAGS.md#recording), [Utility](../TAGS.md#utility)

LOGAN20 logs up to 20 voltages to a CSV file, at a fixed rate or once per trigger. You can open the file in a spreadsheet, or play it back as voltages with [02NAGOL](02NAGOL.md).

![LOGAN20 logger panel](images/LOGAN20.png)

*The first four inputs have been given titles, which become the column headings in the file.*

## Basic use

1. Patch the signals, starting from input 1, and type a title for each one.
2. Choose **CHOOSE destination file...** from the menu and pick a folder and name.
3. Press **START** to log and **STOP** to finish.

## Controls

| Control | Function |
|---|---|
| **START** | Starts logging. Pressing it again stops. The jack does the same with a trigger. |
| **STOP** | Stops logging. The jack does the same with a trigger. |
| Display | Logging time. |
| **TRIG TO LOG** | When patched, each trigger logs one row, and the logging frequency in the menu is ignored. |
| **LOG VALUES** 1–20 | The voltages to log, each with a title field. Only the first channel of a polyphonic cable is logged. |

## The file

```
ticks,msecs,kick env,filter LFO
10,0.208333,1.23457,-2
20,0.416667,1.24012,-1.99
```

`ticks` is the number of samples since START, and `msecs` is the time in milliseconds. The other columns are in volts, with six significant digits.

The file has a column for each input up to the highest one patched when logging starts. Unpatched inputs in between leave empty cells. If you patch a higher input during a log, it isn't included.

Log files go only to the folder and name you choose. With **AUTO ENUMERATE SAVES** on (the default), they're called `log.000.csv`, `log.001.csv`, and so on. With it off, every START asks for a name, even if you've already chosen one.

**An existing file with the same name is overwritten without warning** as soon as logging starts. Numbering starts from 000 again each time you choose a file, and the file name isn't saved in the patch. Choosing `log` again in a new session replaces the old `log.000.csv`. Use a new name for each session.

If you delete or initialize the module during a log, the file is closed properly.

## Menu

| Item | Function |
|---|---|
| **CHOOSE destination file...** | Sets the folder and name. |
| **AUTO ENUMERATE SAVES** | Numbers the files. |
| **LOGGING FREQUENCY** | Logs every sample, or every 10 (default), 100, 1000, or 10000 samples. |
| **LOGGING SEPARATOR** | The character between columns: `,` (default), `.`, `;`, `\|`, tab, `&`, `!`, or `?`. |

At 48 kHz, logging every 100 samples gives 480 rows per second. Logging one input on every sample writes about 0.75 MB per second.

<!-- bugs
## Bugs

- **The `.` separator makes the file unreadable, because the numbers contain decimal points.** Use any other separator.
- **Commas are removed from titles, but the other separators aren't.** If you use `;` as the separator, for example, don't type it in a title.
-->

## Gotchas

- **START, STOP, and TRIG TO LOG don't respond to a second trigger until the voltage has returned to 0 V.** A signal that rests slightly above 0 V only works once.
- **After 1000 seconds, `msecs` is written in the form `1.00026e+06`, with a resolution of 10 ms.** Use `ticks` for accurate times in long logs.
- **Logs made on every sample or every 10 samples play back too slowly in 02NAGOL.** Use 100 or more if you plan to replay the file.

[LOGAN20 logger in the VCV Library](https://library.vcvrack.com/NYSTHI/LOGAN20)
