# Setup Guide: Publishing and Maintaining Your GitHub Profile

This folder holds your complete GitHub profile README in a cream, terracotta and sage theme. This guide explains how to publish it, how the live stats work, and how to update it later.

---

## 1. What's in this folder

```
GitHub-Profile/
├── README.md                       ← the profile page GitHub displays
├── SETUP_GUIDE.md                  ← this guide
├── assets/
│   ├── github-banner.svg           ← hero banner
│   ├── header-*.svg                ← section titles (About, Tech Stack, …)
│   ├── project-*.svg               ← the four featured project cards
│   ├── btn-*.svg                   ← Connect buttons (GitHub, Portfolio, LinkedIn, Email)
│   ├── footer.svg                  ← closing banner
│   └── stats/                      ← live stats cards, refreshed automatically
│       ├── stats.svg
│       ├── streak.svg
│       ├── top-langs.svg
│       └── contributions.svg
├── scripts/
│   └── update_stats.py             ← downloads and checks the stats cards
└── .github/workflows/
    └── update-stats.yml            ← runs the script every day
```

Everything in `assets/` (apart from `assets/stats/`) is an original SVG drawing in your palette. All of them use system fonts, so they render the same everywhere without loading web fonts.

---

## 2. Publish the profile

GitHub shows a README on your profile page when it sits in a **public repository whose name matches your username**. You already have one: **`thirumalai11/thirumalai11`**.

### Option A: Git command line

```bash
# 1. Clone your existing profile repository somewhere outside this folder
git clone https://github.com/thirumalai11/thirumalai11.git
cd thirumalai11

# 2. Copy everything from this folder into it, including the hidden .github folder
#    (replace the path with wherever this GitHub-Profile folder lives)
cp -r "/d/My projects/GitHub-Profile/." .

# 3. Commit and push
git add .
git commit -m "Redesign GitHub profile"
git push
```

> If the repository's default branch is `master` rather than `main`, change `branches: [main]` in `.github/workflows/update-stats.yml` to `branches: [master]`.

### Option B: GitHub website only

1. Open `https://github.com/thirumalai11/thirumalai11`.
2. Choose **Add file → Upload files**.
3. Drag in `README.md`, `SETUP_GUIDE.md` and the `assets` and `scripts` folders, then commit.
4. The website upload skips hidden folders, so create the workflow by hand: choose **Add file → Create new file**, name it `.github/workflows/update-stats.yml`, paste in the contents of that file, and commit.

Then open `https://github.com/thirumalai11` to see the new profile.

---

## 3. Turn on the automatic stats refresh

The workflow needs permission to commit the refreshed cards:

1. In the `thirumalai11/thirumalai11` repository, go to **Settings → Actions → General**.
2. Under **Workflow permissions**, select **Read and write permissions** and click **Save**.
3. Go to the **Actions** tab, open **Update profile stats**, and click **Run workflow** to test it.

From then on it runs every day at 03:17 UTC.

### How the stats work (and why they never show a broken image)

Every number on the profile is real data from your GitHub account. Nothing is typed in by hand.

| Card | Source |
| --- | --- |
| GitHub Stats | [github-readme-stats](https://github.com/anuraghazra/github-readme-stats) |
| Most Used Languages | [github-readme-stats](https://github.com/anuraghazra/github-readme-stats) |
| Contribution Streak | [github-readme-streak-stats](https://github.com/DenverCoder1/github-readme-streak-stats) |
| Contribution Graph | [ghchart](https://ghchart.rshah.org/), wrapped in a themed card by the script |

Free public stats services are sometimes rate-limited or offline, and linking to them directly can leave a broken image or an error card on your profile. So the cards are **cached in this repository** instead:

1. Every day, `scripts/update_stats.py` downloads each card.
2. It checks the response: it must be HTTP 200, a complete SVG, and free of error text such as "Something went wrong".
3. If a check fails, the **previous good copy is kept**, so the page still shows valid, recent data.
4. The workflow commits a card only when it has actually changed.

The cards in `assets/stats/` already contain real data fetched on 29 November 2026, so the profile looks complete the moment you push.

You can also refresh them manually:

```bash
python scripts/update_stats.py
```

### Good to know

- **Most Used Languages currently shows "No languages data."** That's accurate: your public repositories don't contain code GitHub can classify yet. It fills in automatically once you push public repositories with code. If you'd rather hide the card until then, delete the `<p align="center">` block that contains `top-langs.svg` in `README.md`.
- **Commit counts** on the stats card cover the last year of public activity. Private contributions are only counted if you turn on **Settings → Public profile → Include private contributions on my profile**.
- I intended to use the **github-readme-activity-graph** service for the contribution graph, but it returned HTTP 402 (unavailable) during setup, so **ghchart** is used instead.

---

## 4. Fill in the placeholders

Search `README.md` for `TODO`. Each placeholder is inside an HTML comment, so nothing broken or half-finished appears on your profile until you fill it in.

### LinkedIn and Email buttons

In the **Connect With Me** section you'll find:

```html
<!-- TODO(linkedin): replace YOUR-LINKEDIN-ID, then delete this comment's
     opening and closing markers so the button shows.
&nbsp;
<a href="https://www.linkedin.com/in/YOUR-LINKEDIN-ID/"><img src="./assets/btn-linkedin.svg" height="52" alt="LinkedIn" /></a>
-->
```

1. Replace `YOUR-LINKEDIN-ID` with your real LinkedIn ID.
2. Delete the `<!-- TODO(linkedin): …` lines and the closing `-->`, leaving only `&nbsp;` and the `<a …>` line.

Do the same for the Email button, replacing `YOUR-EMAIL@example.com`.

### Project links

No repository or demo URLs were invented, so the project cards currently aren't clickable. When a project has a public link, wrap its image in an anchor tag:

```html
<!-- before -->
<img src="./assets/project-qnms.svg" width="100%" alt="Q-NMS: …" />

<!-- after -->
<a href="https://your-real-project-url"><img src="./assets/project-qnms.svg" width="100%" alt="Q-NMS: …" /></a>
```

---

## 5. Customising later

### Edit text in the SVGs

The SVG files are plain text. Open one in VS Code and edit the words inside `<text>` elements. For example, to change a project description, edit the `<text>` lines in `assets/project-*.svg` and the matching `<desc>` line.

- Each project description has room for two lines of about 42 characters.
- The `alt` text in `README.md` should match whatever the card says.

### Add a fifth project

Copy one of the `project-*.svg` files, edit its title, description and tech pills, and add a new table row in the **Featured Projects** section of `README.md`.

### Add or remove a technology

Each icon in the **Tech Stack** table is one `<td>` cell:

```html
<td align="center" width="96"><img src="https://skillicons.dev/icons?i=docker" width="48" height="48" alt="Docker" /><br /><sub><b>Docker</b></sub></td>
```

Available icon IDs are listed at <https://skillicons.dev>. Keep about seven cells per row so the table stays a comfortable width.

### Palette reference

| Role | Colour |
| --- | --- |
| Background (cream) | `#F4F0E8` |
| Primary accent (terracotta) | `#D97757` |
| Secondary accent (sage) | `#244C46` |
| Card background | `#FFFFFF` |
| Text | `#25332D` |
| Soft border | `#E8D8C5` |

The stats cards' colours are set at the top of `scripts/update_stats.py`.

---

## 6. Design and compatibility notes

- **GitHub-safe:** only Markdown and the HTML that GitHub allows (`<p align>`, `<table>`, `<img>`, `<a>`, `<sub>`, `<b>`). No JavaScript, no custom CSS, no GIFs.
- **Readable in dark mode:** the design is light-themed, and every SVG has its own solid background, so it stays legible for visitors who use GitHub's dark mode.
- **Mobile:** banners, headers and project cards scale with `width="100%"`. On narrow screens GitHub lets wide tables scroll sideways.
- **Accessibility:** every image has descriptive `alt` text, and every local SVG includes a `<title>` and, where useful, a `<desc>`.
- **Honest data:** there are no hard-coded commit, repository or follower counts anywhere. All numbers come from GitHub through the stats services.

---

## 7. Troubleshooting

| Problem | Fix |
| --- | --- |
| Profile README doesn't appear | The repository must be named exactly `thirumalai11` and be **public**, and the file must be `README.md` at the root. |
| Workflow fails with "Permission denied" on push | Turn on **Read and write permissions** (section 3). |
| Workflow log says "kept previous copy" | A stats service was down. Nothing to do: the next daily run will retry. |
| Workflow fails with "NO COPY AVAILABLE" | Only happens if a card file was deleted and the service is also down. Run the workflow again later. |
| An SVG change doesn't show up | GitHub caches images for a few minutes. Hard-refresh the page (Ctrl + F5). |
| Workflow stops running | GitHub pauses scheduled workflows after 60 days without repository activity. Re-enable it from the **Actions** tab. |
