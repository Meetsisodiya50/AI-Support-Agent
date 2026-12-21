# Publication checklist

1. Verify the origin of the supplied source and the existing copyright attribution. Preserve the existing MIT notice; only add a copyright notice for contributions whose authorship and rights you can substantiate. Confirm redistribution rights for the course fixtures and catalog.
2. Keep the original complete archive and its 25 deployment evidence files private. Publish only fresh evidence from your own authorized account after redacting identifiers, customer data and any credentials.
3. Review the public candidate and ensure config.json is blank. From the repository root, run the local checks documented in README.md.
4. Create a private GitHub repository first. Upload the contents of the AI-Support-Agent folder, including the hidden .github directory and .gitignore, not this ZIP itself. Review all staged files. Do not upload the private bundle.
5. Confirm GitHub Actions succeeds, inspect dependency alerts and run a fresh AWS sandbox deployment using the architecture guide. Repeat all six historical scenarios plus failure paths. Do not use real payments or customer data.
6. Once publication rights and evidence ownership are confirmed, decide whether to make the repository public. Enable branch protection and private vulnerability reporting where available.

Do not present inherited implementation or historical test records as exclusively your own without substantiation. A portfolio can legitimately document an attributed adaptation and your own verified changes.

## Updating the existing repository
Back up the existing checkout. Copy the contents of this candidate into the checkout, including hidden paths. The existing `submission/` directory is not part of the public candidate. To retain it locally but remove it from the next commit, run `git rm -r --cached -- submission/` if tracked. A gitignore alone does not remove files already tracked, nor does this remove earlier versions from Git history. Inspect `git status` and the staged diff before pushing. If actual credentials were exposed, revoke/rotate them promptly and review GitHub sensitive-data-removal guidance.
