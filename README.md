# Fatih Ekin Yılmaz - Sketchfab portfolio

This site shows the newest Sketchfab model, three random models, a shuffle button, and an automatic model count.

## Upload to GitHub

Upload **all** the files in this folder to the root of `FatihEkinYilmaz/fatihekinyilmaz.github.io`, including the hidden `.github/workflows/sync-sketchfab.yml` directory. Replace `index.html`, `styles.css` and `script.js`; keep the repository's existing `app-ads.txt` and `support.html` intact.

## Turn on the sync

In GitHub repository Settings > Actions > General, ensure Actions are allowed and Workflow permissions permits Read and write permissions. In Actions, select **Sync Sketchfab Models**, choose **Run workflow** once. Scheduled sync is configured for every six hours (schedules may occasionally be delayed). Check the workflow run for errors. The site updates after `models.json` is committed and Pages finishes deploying.

If Sketchfab blocks the public API or a workflow fails, the previously saved catalogue remains available. Current included catalogue has just the three known models until the first successful sync.
