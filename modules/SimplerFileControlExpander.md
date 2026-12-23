# SimplerFileControlExpander

**Tags:** [Expander](../TAGS.md#expander), [Sampler](../TAGS.md#sampler)

SimplerFileControlExpander is a 1 HP expander that changes the sample in [complexSimpler](complexSimpler.md) or [slimSimpler](slimSimpler.md) by trigger or CV. It chooses among the audio files in the same folder as the loaded one.

Place it directly to the right of the sampler and load any file from the folder into the sampler. It has no effect on the other NYSTHI samplers.

![SimplerFileControlExpander panel](images/SimplerFileControlExpander.png)

*The panel has no lights to show whether it's connected.*

## Controls

| Control | Function |
|---|---|
| **PREV SAMPLE** (button and jack) | Loads the previous file. The first file wraps around to the last. |
| **NEXT SAMPLE** (button and jack) | Loads the next file. The last file wraps around to the first. |
| **CV SAMPLE** | Selects a file by voltage, one file per semitone. 0 V (C4) is the first file, C♯4 the second, and so on. Lower voltages select the first file, and voltages past the end select the last. |
| **RANDOM SAMPLE** (button and jack) | Loads a random file. It can pick the current file again. |

Files are in alphabetical order, ignoring case. Numbers are compared one character at a time, so `kick10` comes before `kick2`; name the files `kick02` and `kick10` to keep them in order. Subfolders aren't included.

The sampler's menu settings decide what happens at a change. With **Reset Playhead When Changing Sample** on, the new file starts from its beginning. With it off, the new file continues from the current position. A file over the **MAX IMPORTABLE FILE SIZE** isn't in the list.

## Gotchas

- **CV SAMPLE acts only when it moves to a different file.** PREV, NEXT, and RANDOM still work with a cable patched, and their choice stays until the CV changes.
- **Changing the file doesn't start a stopped sampler.** Trigger the sampler as well.
- **Files load in the background**, so a new sample arrives slightly after the trigger. If you change the file and start the sampler with the same trigger, you may hear the beginning of the old sample.

[SimplerFileControlExpander in the VCV Library](https://library.vcvrack.com/NYSTHI/SimplerFileControlExpander)
