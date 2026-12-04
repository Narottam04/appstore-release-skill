# Task: sort app store screenshot shots into audience folders

Working folder: `D:/android-app-dev/1-APP-CHECKLIST-SKILLS/app-store-screenshots/inspiration/library`

1. Read `TAXONOMY.md` in the working folder. It defines the folders under `by-audience/` and the sorting rules. Rule 0 (what kind of image it is) comes first.
2. Your batch is the list of filenames in `_work/run-20261204-1225/batch-00.txt`. Every file is in `_unique/`.
3. For EACH file in your batch, one by one:
   - Open and actually look at the image `_unique/<file>`. Never guess from the filename, it is often a random hash and can be misleading. Read the captions and UI in the image.
   - If `_work/run-20261204-1225/hints.csv` exists, it lists the original post text for some files (`file,hint`). Use it only as a hint, for example for the app name. The image decides.
   - Decide: what kind of image it is (TAXONOMY rule 0), the app name if visible (else `unknown`), a one-line summary, one primary folder, and 0 to 2 "also" folders (only strong second fits, and only for finished screenshot sets).
   - Copy (do not move) `_unique/<file>` into `by-audience/<primary>/` and into each `by-audience/<also>/`.
4. Write your results to `_work/run-20261204-1225/manifest-00.csv` as CSV with this header, one row per file in your batch, in batch order:
   `file,primary,also,app,summary`
   - `also` is the extra folders joined with `|` (empty if none).
   - Quote `app` and `summary` with double quotes. No commas inside unquoted fields.
5. Rules:
   - Only touch files in your batch. Do not move, rename, or delete anything in `_unique/` or `_source/`.
   - Do not create new category folders. If nothing fits, use `_needs-review`.
   - Every file in your batch must get a row and at least one copy.
6. When done, print `DONE <number of rows written>`.
