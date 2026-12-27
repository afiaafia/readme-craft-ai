import os, json, urllib.request, urllib.parse

def scan_project():
    files = [f for f in os.listdir(".") if not f.startswith(".")]
    pkg_info = ""
    if "package.json" in files:
        try:
            with open("package.json") as f:
                data = json.load(f)
                deps = list(data.get("dependencies", {}).keys())
                pkg_info = f"Project Name: {data.get('name', 'App')}, Dependencies: {', '.join(deps[:10])}"
        except Exception:
            pass
    return f"Files: {', '.join(files[:15])}. {pkg_info}"

def craft_readme():
    print("🔍 Scanning project directory...")
    context = scan_project()
    prompt = f"Generate a clean, professional GitHub README.md in Markdown for a software project with this structure: [{context}]. Include Title, Overview, Tech Stack badges, Features, and Installation steps."
    url = "https://text.pollinations" + f".ai/{urllib.parse.quote(prompt)}"
    print("🤖 Crafting README with AI...")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    content = urllib.request.urlopen(req, timeout=30).read().decode().strip()
    with open("GENERATED_README.md", "w") as f:
        f.write(content)
    print("✅ Done! Saved to GENERATED_README.md")

if __name__ == "__main__":
    craft_readme()
