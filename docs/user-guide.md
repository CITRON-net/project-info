# A first session with Klisson

This is a walkthrough of the planned experience. Students should be able to finish the browser walkthrough on a classroom computer without installing a compiler or creating an account. The first version is planned for the two latest versions of Chrome, Edge, Firefox and Safari, and Firefox ESR, on a computer with at least 4 GB of RAM. Phones and tablets are not supported at first. The desktop IDE is planned for Windows 11 and 10, recent macOS on Apple silicon, and Ubuntu LTS and Debian.

## Write and run a program

1. Open the browser IDE, create a project and choose **C** or **C++**. A project uses one language, and a C project downloads only what C needs. Select a language standard offered for the current target. A class using C17 should be able to keep that choice when reopening a project.
2. Open `main.c` for C or `main.cpp` for C++. In a normal project, write a complete program with a `main` function. A notebook has a different way to enter short snippets.
3. Choose **Run**. On the first browser run, the editor should explain the compiler download, show its progress and let you cancel. Subsequent runs should reuse a verified local copy when available.
4. Read the output below the editor. If a build fails, selecting a diagnostic should take you to the corresponding file and line. **Stop** should end a long run while keeping your edits.

For a first C program, try this and change the number of crates. With the initial values the output is `12 lemons`.

```c
#include <stdio.h>

int main(void)
{
    int crates = 3;
    printf("%d lemons\n", crates * 4);
    return 0;
}
```

For C++17, try `main.cpp` below. The compiler deduces the vector's element type from the three integers. The program prints `3 batches`.

```cpp
#include <iostream>
#include <vector>

int main()
{
    std::vector batches{4, 6, 8};
    std::cout << batches.size() << " batches\n";
}
```

The browser target runs on your computer inside the browser's sandbox. A desktop native project can use the compiler and libraries installed on that computer. The target and standard should always be visible beside Run. When a project needs a desktop-only library, Klisson should identify it and offer to export the project. [Execution targets and compatibility](architecture.md#execution-targets)

## Know where the work is saved

| Where you work | What “saved” should mean | How to take it elsewhere |
| --- | --- | --- |
| Browser draft | Klisson has written this revision into this browser profile on this device. | Export the project or download the `.ccnb`. Keep the downloaded file on a drive you control. |
| Browser with a chosen folder | Where supported, you grant access to one folder. Klisson confirms after the write succeeds. | Open that folder in the desktop IDE or copy it normally. If access expires, reconnect it or export the draft. |
| Desktop project | Source and notebook files are in the folder you chose. A recovery draft can also hold edits after a failed write. | Copy the folder, use version control or open the source in another editor. |

On a shared school computer, export before logging out. A different browser profile, private session, cleared site data or storage eviction can make a browser draft unavailable. To resume on another machine, import your export and check the project standard and input files before running. A future sync option would ask which projects to upload. [Browser storage and eviction](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria)

The programs you write are yours. Klisson's licences cover Klisson, not your work, and lesson examples you copy into your programs are MIT-0, so they add no conditions. [Licences and permissions](source-and-permissions.md)

## Try a notebook

Imagine a teacher hands you a `.ccnb` with four runnable cells. One includes `<stdio.h>`, one sets `int lemons = 3;`, one adds two, and one prints the count. Run the header and the starting value, then jump to the print cell. It should print `3`. Run the addition and print again to see `5`. The print cell's position on the page never moved.

The proposed **Restart and Run All** action gives teacher and learner the same starting point and executes in page order. A saved notebook contains the code and notes you can reopen. The live values belong to the current session. [Detailed walkthrough and example file](notebooks.md)

## Work on an Academy exercise

Open **Academy** on the website or the **Academy** tab on desktop. Explore the global pixel-art map or use the curriculum list. Select a chapter to zoom into its matching isometric area and choose an exercise; return to the map without losing your work. [World map](academy/world-map.md) A lesson introduces one concept, gives you a small example to change, then opens an exercise with sample input and expected output. Watch the chapter's French or English video in the same Academy view if you prefer a spoken explanation. Return to the written material or exercise without losing your draft; the written lesson remains usable without the video. Use **Run** to experiment and **Check** to compare your result with the exercise contract. A failed check should keep your code and show what differed.

The planned optional learning companion can offer help after an unsuccessful attempt, explain a compiler diagnostic, highlight a likely problem area or link back to a chapter. It should ask before revealing a hint, never write the answer and be fully disableable. Ordinary checks work independently. [Learning companion](academy/companion.md)

After the file-handling lessons, some challenges supply your own input file. Download it or open it in the exercise workspace. A classmate can use the same algorithm with different readings. Back up the exercise with its assigned file so you can resume on another computer. [Try the press-log brief](academy/press-log.md)

## When something goes wrong

| What you see | What to do in the proposed workspace |
| --- | --- |
| The compiler download was interrupted | Retry the download. Your source draft should still be available. |
| Your chosen standard or library is unavailable | Inspect the target's support details. Keep the requested setting, install a compatible desktop toolchain or explicitly choose another profile. |
| A cell uses a name the session does not know | Run the cell that declares it, or restart and run the notebook in order. |
| A folder write fails or another window has edited the same file | Keep a recovery copy, compare both versions and choose which to save. |

[Project overview](../README.md) · [Roadmap](roadmap.md)
