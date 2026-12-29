# Update an existing PrivacyLab GitHub Pages repository

Release 0.10.0: English / Latin American Spanish

1. Download and extract the bilingual update ZIP. The update contains only changed and additional files and follows the existing repository layout.
2. Open the existing PrivacyLab repository. Use the same branch (main), and keep Settings → Pages configured to publish from /docs. Do not create another repository or delete the old lessons.
3. Upload the update's CONTENTS to the repository root. Ensure docs/index.html is at the existing path, not in an extra PrivacyLab or update folder. New Spanish notes belong at docs/read/es/, new templates at docs/resources/es/, and new JavaScript/data assets at docs/assets/. Replace matching files in the existing paths. If using GitHub's browser upload and directories are hard to preserve, upload in smaller batches inside the respective repository folders.
4. Include src/, scripts/, the updated workflow and documentation if you want the source and validation system to reflect this release. The static site itself needs the updated docs/ assets and Spanish resources. Hidden files such as .github/workflows/check.yml may need to be edited directly in GitHub if your upload workflow excludes them.
5. Commit to main. Check Actions for the Pages build and deployment. Once it completes, reload the existing public course URL. If cached, reload without the cache.
6. Test English / Español in the header, switch while reading a lesson, and confirm the URL retains its current hash. Try the quiz, flashcards, labs, final assessment and one capstone download in each language.
7. Share the existing home URL. Use ?lang=en or ?lang=es before a hash for a direct language link.

The full repository ZIP is also supplied if you need the entire source tree. Do not upload either ZIP file itself as website content.

# Local preparation

From the full extracted repository, run:

    python3 -m http.server 8000 --directory docs

Open http://localhost:8000/ in your browser. The course uses only local files, with no backend, API or translation service. The ZIP has passed content parity checks and DOM-substitute interaction tests; this is not an independent legal review, native-language review, or real-browser accessibility audit.
