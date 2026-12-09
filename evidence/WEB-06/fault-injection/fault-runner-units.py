import subprocess, sys, shutil, json, os
root = "/home/user/website_ide"
env = dict(os.environ, PATH="/tmp/node26/node-v26.14.0-linux-x64/bin:" + os.environ["PATH"])
faults = [
  ("F1 stop does not terminate the busy worker", "packages/browser-runtime/src/client.ts",
   "    const onAbort = (): void => {\n      stop();", "    const onAbort = (): void => {\n      void stop;", "unit"),
  ("F2 handlers kept after a phase ends", "packages/browser-runtime/src/client.ts",
   "      worker.onmessage = null;\n      worker.onerror = null;\n      resolve(result);", "      resolve(result);", "unit"),
  ("F3 dispose does not stop the current run", "packages/browser-runtime/src/client.ts",
   "    this.#stop?.abort();\n    if (this.#compiler", "    if (this.#compiler", "unit"),
  ("F4 Stop button does nothing", "apps/ide/src/Workspace.tsx",
   "    stopRun.current?.abort();", "    void stopRun;", "e2e"),
  ("F5 a stopped build keeps its compiler worker", "packages/browser-runtime/src/client.ts",
   "    return phase<BuildEnd>(\n      compiler,\n      signal,\n      () => {\n        this.#endCompiler(compiler);\n      },",
   "    return phase<BuildEnd>(\n      compiler,\n      signal,\n      () => undefined,", "e2e"),
  ("F6 the program runs on the page's main thread", "packages/browser-runtime/src/client.ts",
   "    const runner = this.#createRunnerWorker();",
   "    const runner = this.#createRunnerWorker();\n    void import(\"./run.ts\").then((m) => m.runProgram(wasm));", "e2e"),
]
which = sys.argv[1:]
GREP = {"F4": "a program runs", "F5": "long build", "F6": "a program runs"}
results = []
for name, path, old, new, kind in faults:
    if which and name.split()[0] not in which: continue
    full = f"{root}/{path}"
    orig = open(full).read()
    assert old in orig, name
    open(full, "w").write(orig.replace(old, new, 1))
    try:
        if kind == "unit":
            cmd = "pnpm --filter @klisson/browser-runtime test 2>&1 | tail -40"
        else:
            cmd = ("pnpm --filter @klisson/ide build >/dev/null 2>&1 && cd apps/ide && "
                   "while pgrep -f '[v]ite preview' >/dev/null; do sleep 1; done; "
                   f"timeout 400 npx playwright test e2e/responsive.e2e.ts --project=chromium --timeout=60000 --reporter=line -g '{GREP[name.split()[0]]}' 2>&1 | tail -60; pkill -f 'vite preview' || true")
        out = subprocess.run(cmd, shell=True, cwd=root, env=env, capture_output=True, text=True).stdout
        caught = ("failed" in out) or ("✘" in out) or (" fail" in out.lower())
        results.append({"fault": name, "file": path, "check": kind, "caught": caught})
        open(f"/tmp/faults/{name.split()[0]}.log", "w").write(out)
        print(name, "CAUGHT" if caught else "MISSED", flush=True)
    finally:
        open(full, "w").write(orig)
json.dump(results, open("/tmp/faults/results-" + ("-".join(which) or "all") + ".json", "w"), indent=2)
