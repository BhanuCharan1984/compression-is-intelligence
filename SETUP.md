# Setup (about 15 minutes, do it first)

You will work in **your own private copy** of this repo. It stays linked to the course repo, so every Monday you pull the new week with one command.

## 1. Make your private copy

You can't fork a public repo privately, so do this instead:

1. On GitHub, create a **new private repository** called `compression-is-intelligence`. Leave it empty: no README, no .gitignore, no licence.
2. Then, in a terminal:
   ```bash
   git clone https://github.com/theharshupatil/compression-is-intelligence.git
   cd compression-is-intelligence
   git remote rename origin upstream                         # the course repo
   git remote add origin https://github.com/<you>/compression-is-intelligence.git
   git push -u origin main                                   # your private copy
   ```
3. On GitHub: **Settings → Collaborators → Add people → `theharshupatil`**. I can't see your work without this.

Every Monday, when a new week drops:
```bash
git pull upstream main
git push
```

The course only ever *adds* new folders, so this never conflicts with your work, as long as you keep your own files where the READMEs tell you (`LAB_NOTE.md`, `my_work/`).

## 2. Python environment

You need Python **3.10 or newer**.

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab                        # or open the folder in VS Code
```

The Week 1 core notebook uses only the standard library. The expeditions use `numpy` and `matplotlib`.
`.venv/` and `data/` are gitignored, so you won't commit them by accident.

### Prefer Google Colab?

Colab works for everything until Week 3 needs a GPU, at which point you'll want it anyway. In the first cell of a new Colab notebook:

```python
# A GitHub personal access token (fine-grained, read/write to this one repo) lets Colab clone your private copy.
from getpass import getpass
token = getpass("GitHub token: ")
!git clone https://{token}@github.com/<you>/compression-is-intelligence.git
%cd compression-is-intelligence
```

Then open `week1/starter.ipynb` from the Colab file browser. To save your work back, use `!git add … && git commit -m … && git push` from a cell, or download the notebook and push it from your laptop.

## 3. Git survival kit

The only commands you need this month:

```bash
git status                          # what changed?
git add week1/starter.ipynb         # stage a file
git commit -m "week1: huffman passes"
git push                            # upload to your private repo
git pull upstream main              # get the new week
git rev-parse HEAD                  # the commit hash you submit
```

Commit early and often. A commit history that tells the story of your work is something interviewers actually look at.

New to git? Watch the [Missing Semester git lecture](https://missing.csail.mit.edu/2026/version-control/) (1 hour). It is the best hour you will spend this month.

## 4. Check everything works

```bash
jupyter nbconvert --to notebook --execute week1/starter.ipynb --output /tmp/check.ipynb
```

It *should* fail at Part 1 with `NotImplementedError`. That means everything is installed and waiting for you. 🙂
