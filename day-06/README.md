# Day 6: Sorting

What I built: ...

What it printed: ...

What I learned: ...

![output](output_day6.png)

> How: open Day 6 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day6.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Merge sort: split, sort, merge, O(n log n)
- The merge also counts inversions
- sorted() with a key

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-dsa-placements` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-dsa-placements.git` (first time only), then `%cd cbc-internship-dsa-placements` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-06` (it is fine if it is already there).
3. Make the file `day-06/sorting.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-06/sorting.py`. Colab: start a new cell with the line `%%writefile day-06/sorting.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-06/sorting.py`. Colab: `!python day-06/sorting.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day6.png`.
6. First try each of the 4 problems yourself in day-06/sorting.py, then run it: the judge runs 25 hidden cases per problem.
7. If a problem FAILS, read its first wrong case, fix it and run again. Then compare with the full script.
8. Write in README the time and space (big O) of one problem in your own words.
9. Finish `day-06/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day6.png` and add the line `![output](output_day6.png)`.
10. Save it on GitHub: `git add .` then `git commit -m "Day 6: Sorting"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
11. Open https://github.com/<your-username>/cbc-internship-dsa-placements/tree/main/day-06 and check your files are there. Copy that address, paste it in the Day 6 box below and press Send. Day 7 opens at once.
12. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-dsa-placements` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Write merge sort and use it 3 ways.

## Run
```
python day-06/sorting.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
