# Ship your first model: the ML DevOps routine

By the end of today your model is a web page anyone can open on a phone.
Then you learn the routine that keeps it working.

## The routine: seven levels, one line each

Each level fixes a problem the level before it cannot.

| Level | Problem it fixes | What you do in this project | Done when |
|---|---|---|---|
| 1. Git | "It worked yesterday, what changed?" | Commit code, data, model and `metrics.json` together | Every change has a commit message |
| 2. CI/CD | A bad change goes live | GitHub runs `train.py` + `pytest` on every push; the app redeploys from `main` | Green tick on the Actions tab |
| 3. Docker | "Works on my laptop, crashes in the cloud" | `make_requirements.py` pins versions; the `Dockerfile` boxes code + libraries + model; CI publishes the box | Your box runs on a computer that is not yours (Part F) |
| 4. Setup in a file | Nobody remembers the clicks | Every setting lives in `config.py`; the deploy clicks are written below | A classmate could redeploy from this README alone |
| 5. Keep it alive | The app falls over at 3 a.m. | Streamlit Community Cloud runs the app for you; after 12 hours with no visitors it sleeps, and the next visitor wakes it | (Big companies use Kubernetes for this) |
| 6. Watch it | Trouble you never see | `python monitor.py`: drift check + share of unsure predictions | You run it, and read it, every time new data arrives |
| 7. Quality budget | When to stop and fix | `QUALITY_TARGET` in `config.py`; `monitor.py` says BUDGET LEFT or BUDGET SPENT | Budget spent = no new features until retrained |

## What is in this folder

| File | Job |
|---|---|
| `config.py` | Every setting. To use your own data, change only this file |
| `train.py` | Trains the model, saves `model.joblib` and `metrics.json` |
| `streamlit_app.py` | The web page (sliders are made from your data automatically) |
| `test_app.py` | The checks: model loads, meets the quality target, no NaN, page works |
| `monitor.py` | Watches for drift and decides: keep shipping or fix first |
| `make_requirements.py` | Writes `requirements.txt` from the versions on your laptop |
| `.github/workflows/ci.yml` | Tells GitHub to train and test on every push, then publish the Docker image |
| `Dockerfile` | The recipe for the box: Python 3.11 + your libraries + your model |
| `.devcontainer/devcontainer.json` | Gives your Codespace Python 3.11 and Docker |

## Part A: deploy it (no laptop setup needed)

1. Open the starter repository on GitHub:
   <https://github.com/rejusam/ml-mvp-starter>. Click **Use this template**, then
   **Create a new repository**. Name it `my-first-model`. Keep it **Public**.
2. Go to <https://share.streamlit.io> and sign in with GitHub.
3. Click **Create app**, then **Yup, I have an app**.
4. Fill in:
   - Repository: `your-github-name/my-first-model`
   - Branch: `main`
   - Main file path: `streamlit_app.py`
   - App URL: pick a short name you are happy to put on your CV
5. Click **Advanced settings**, set **Python version** to **3.11** (the
   version our course uses), click **Save**.
6. Click **Deploy**. Wait a few minutes. Open the link on your phone.
7. Paste your link in Slack.

These are the only clicks. They are written here so nobody has to remember
them (Level 4).

## Part B: watch Level 2 work

1. In your repository on GitHub, open `streamlit_app.py`, click the pencil.
2. Change the title line to your own title. Click **Commit changes**.
3. Open the **Actions** tab and click the newest run. Watch the `check` job
   turn into a green tick (about 40 seconds). The `image` job after it builds
   your Docker box and takes about 7 minutes: let it run.
   (If GitHub asks you to enable workflows, click the button.)
4. Refresh your app. Your new title is live.

## Part C: break it on purpose

1. Open `config.py`, click the pencil.
2. Delete three of the four lines in `FEATURES`, keep only `"body_mass_g",`.
3. Commit. Watch the `check` job on the Actions tab.
4. You will see a red cross: `assert 0.767 >= 0.9`. The quality gate caught a
   weaker model.
5. Put the three lines back and commit. Green again.

Honest note: Streamlit Cloud redeploys on every push to `main`, it does not
wait for the green tick. That is why professionals never push straight to
`main`. See Part E.

## Part D: on your laptop, with your own data

```
git clone https://github.com/your-github-name/my-first-model.git
cd my-first-model
conda activate dsai
pip install streamlit
```

Then, every time you change anything, run the routine in this order:

```
python make_requirements.py     # Level 3: pin your versions
python train.py                 # train, save model + report card
pytest -q                       # Level 2: all checks must pass
python monitor.py               # Level 6 + 7: read the decision
streamlit run streamlit_app.py  # look at it yourself
git add .
git commit -m "What I changed and why"
git push                        # Level 1 + 2: CI runs, app updates
```

To use your own data: put the CSV in this folder and change `DATA_FILE`,
`FEATURES` (numeric columns only) and `TARGET` in `config.py`. In
`monitor.py`, change `body_mass_g` to one of your own columns.

Only use data that is public and has no names or personal details: this
repository and the app are public. Never put passwords or keys in any file
here.

## Part E: the professional move (when you are ready)

Work on a branch, so only green code reaches the live app:

```
git switch -c new-idea
# change things, run the routine
git push -u origin new-idea
```

On GitHub, open a **pull request**. Merge it only when the tick is green.
The live app follows `main`, so it only ever gets checked code.

## Part F: put it in a box (Docker)

A Docker **image** is the box: Python + your libraries + your model, frozen.
A **container** is that box running. A **registry** is a shelf where boxes
wait to be used. Build once, run anywhere.

### F1. Build and run the box (in your browser, nothing to install)

1. In your repository on GitHub: **Code**, then the **Codespaces** tab,
   then **Create codespace on main**. Wait for the editor to open (a few
   minutes the first time).
2. In its terminal (bottom of the screen), type:

```
docker build -t my-first-model .
docker run --rm -p 7860:7860 my-first-model
```

3. A pop-up offers **Open in Browser**. Click it: your app, running in a
   container. (No pop-up? Open the **Ports** tab, find 7860, click the globe.)
4. Press `Ctrl+C` in the terminal to stop the container.
5. When finished, close the tab. Codespaces stop by themselves after a while
   of no use; the free monthly allowance needs no credit card.

Have Docker Desktop on your laptop? The same two commands work there; open
<http://localhost:7860>.

### F2. Put the box on a shelf (the registry)

You already did. Every green push to `main` makes GitHub build your box and
publish it as `ghcr.io/your-github-name/my-first-model`. See it on your
repository's main page under **Packages**.

Anyone with Docker can now run your model with one line (use lower case):

```
docker run --rm -p 7860:7860 ghcr.io/your-github-name/my-first-model:latest
```

Your box is ready about 7 minutes after a green push (the `image` job).
If it asks for a login: open the package, **Package settings**,
**Change visibility**, **Public**.

Each box is also tagged with its commit number, so you can always run an
older version: that is Level 1 and Level 3 working together.

### F3. Run the box in the cloud (Hugging Face Spaces, free)

1. Make a free account at <https://huggingface.co>.
2. **New Space**. Name: `my-first-model`. SDK: **Docker**, template
   **Blank**. Hardware: the free CPU. Visibility: **Public**. Create.
3. **Files**, **Add file**, **Upload files**. Upload these 7 files from your
   repository: `Dockerfile`, `requirements.txt`, `config.py`,
   `streamlit_app.py`, `penguins_size.csv`, `model.joblib`, `metrics.json`.
   Do not upload the repository's `README.md`: the Space has its own, and
   Hugging Face reads its settings from it. Commit.
4. The Space builds your Dockerfile (watch **Logs**), then shows your app at
   a public address (Hugging Face uses port 7860 by default, the same as
   our Dockerfile). Post it in Slack next to your Streamlit one.

Same box, third computer. That is the whole point of Level 3.

### F4. The same box on AWS (stretch, only with your own free account)

Big companies keep the box in their cloud's registry (AWS ECR) and run it
with a service such as AWS Lambda. The course repository walks through it:
`modules/10-genai-deployment-and-mlops/aws-lambda/README.md`, steps 0 to 10.
Do step 10 (take it down) the same day, so nothing keeps running.

## My quality budget (fill this in)

- My model predicts: ______________________
- It must score at least: ______ on the test set (`QUALITY_TARGET`)
- I re-run `monitor.py` when: ______________________
- If the budget is spent, I will: ______________________
