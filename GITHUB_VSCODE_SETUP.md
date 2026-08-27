# Upload the Package to GitHub Through VS Code

## 1. Open the project folder

1. Extract `SilverTrust_AI_Consulting_Dual_Role_Walid_Barakat.zip`.
2. Open Visual Studio Code.
3. Select **File > Open Folder**.
4. Choose `SilverTrust_AI_Consulting_Dual_Role_Walid_Barakat`.

## 2. Check the website locally

The full report is the root `index.html` file.

Option A:

1. Open `index.html` in VS Code.
2. Right-click inside the editor.
3. Select **Open with Live Server** if the Live Server extension is installed.

Option B:

1. Locate `index.html` in Finder or File Explorer.
2. Double-click it to open it in a browser.

No external JavaScript, CSS, font or image dependency is required.

## 3. Create the Git repository

Open **Terminal > New Terminal** in VS Code and run:

```bash
git init
git add .
git commit -m "Add SilverTrust dual-role consulting report"
git branch -M main
```

## 4. Create the GitHub repository

1. Sign in at [GitHub](https://github.com/).
2. Select **New repository**.
3. Use a name such as `silvertrust-ai-consulting-dual-role`.
4. Do not add another README, `.gitignore` or license because the package already contains project files.
5. Create the repository.

## 5. Connect VS Code and push

Replace `YOUR-USERNAME` with the GitHub account name:

```bash
git remote add origin https://github.com/YOUR-USERNAME/silvertrust-ai-consulting-dual-role.git
git push -u origin main
```

You can also use the VS Code **Source Control** panel and select **Publish Branch**.

## 6. Publish the interactive report with GitHub Pages

1. Open the repository on GitHub.
2. Select **Settings > Pages**.
3. Under **Build and deployment**, select **Deploy from a branch**.
4. Choose the `main` branch and the `/ (root)` folder.
5. Select **Save**.
6. Wait for the deployment to finish.

The public address normally follows this pattern:

```text
https://YOUR-USERNAME.github.io/silvertrust-ai-consulting-dual-role/
```

## 7. Update the repository later

After changing a file in VS Code, run:

```bash
git add .
git commit -m "Update SilverTrust report"
git push
```

## Important confidentiality check

The long interactive report contains a confidential preparation section. Content hidden by an HTML button remains visible in the page source. Review the report before publishing a public repository.

