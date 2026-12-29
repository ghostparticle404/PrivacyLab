# Contributing to PrivacyLab

1. Propose a change via a repository issue or pull request. State the lesson ID, legal source, rationale, and relevant effective date.
2. Edit the authored source table in `src/`. Keep stable lesson IDs and use original wording. Treat source text as a reference, not a question bank to copy.
3. Update the matching Spanish source record when English changes. Run all three build scripts and both validation scripts as listed in the README, plus the Node interaction tests. Commit regenerated artifacts. Keep question IDs and correct-option positions aligned.
4. Review the changed lesson in a browser and keyboard-test choices, feedback, focus, zoom/reflow, contrast, and screen-reader labels. Include a text-equivalent for new visuals and a keyboard alternative for any pointer interaction.
5. Use synthetic examples only. Review GDPR claims against EUR-Lex and applicable EDPB/regulator guidance; CCPA/CPRA against CalPrivacy and applicable regulations; PIPL against authoritative Chinese text and current rules. Document exceptions, uncertainty and jurisdictional distinctions. Check cross-border, children, breach timing and automated decisions carefully.
6. Never add unnecessary analytics, remote dependencies, real case data or account collection. Review content for accuracy and accessibility before merging.

Each lesson uses a hook, plain-language explanation, three key concepts, practical activity and example feedback, three knowledge checks, five flashcards, and legal references. Every module has 10 review items. The final bank uses five separate scenarios per module. The planning spreadsheet is a scope baseline, not the live site progress database.
