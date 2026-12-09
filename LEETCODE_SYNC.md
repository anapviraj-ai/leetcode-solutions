# LeetCode-to-GitHub Synchronization Guide (`Vrj_07` → `leetcode-solutions`)

## 1. Integration Evaluation

| Option | How It Works | Pros | Cons / Risks | Recommendation |
|---|---|---|---|---|
| **LeetHub v2 / 3.0** (`arunbhardwaj/LeetHub-2.0`, `raphaelheinz/LeetHub-3.0`) | Chrome extension runs locally in browser, detects `Accepted` status on `leetcode.com`, and pushes via GitHub API. | Automatic on accepted submit; open-source; client-side execution. | LeetCode DOM changes can temporarily break sync; OAuth may request broad `repo` scope. | **Primary** (install only from official Chrome Web Store; prefer fine-grained PAT if supported). |
| **Official LeetCode GraphQL API** (`https://leetcode.com/graphql`) | Public read-only queries for `matchedUser.submitStatsGlobal`. | Official public endpoint; no cookies or login needed. | Does **not** export your submission source code. | **Use for public stats refresh only.** |
| **Manual Git Workflow** (`new_solution.py` + `git`) | Scaffold problem folder locally, paste accepted code, add approach & complexity, commit & push. | Zero third-party permissions; clean topic folders; full control over filenames & notes. | Manual step after solving. | **Reliable fallback** and recommended for adding detailed notes. |

---

## 2. Setup Steps (LeetHub v2 / 3.0)

1. Create the public repository `anapviraj-ai/leetcode-solutions` on GitHub and push the contents of `practice/leetcode-solutions/`.
2. Install **LeetHub v2** (or **LeetHub 3.0**) from the official Chrome Web Store.
3. Inspect requested permissions (should only need `leetcode.com` host access and local storage).
4. Authorize GitHub:
   - If the extension supports a **Fine-Grained Personal Access Token**, create one restricted **only** to `anapviraj-ai/leetcode-solutions` with `Contents: Read and write` and a 90-day expiry.
   - Never commit or share the token.
5. Select existing repository: `anapviraj-ai/leetcode-solutions`.
6. **Test with one accepted submission:**
   - Solve a simple problem on `Vrj_07` (e.g., an Easy Array problem), confirm **Accepted**, and verify the commit appears in `anapviraj-ai/leetcode-solutions` without duplicate files or exposed secrets.

---

## 3. Manual Fallback Usage

Run from the root of `leetcode-solutions`:

```bash
python new_solution.py --topic Arrays --id 1 --title "Two Sum" --link "https://leetcode.com/problems/two-sum/" --lang python --difficulty Easy
```

This creates `Arrays/0001-two-sum/solution.py` and `Arrays/0001-two-sum/README.md` without overwriting existing files.
