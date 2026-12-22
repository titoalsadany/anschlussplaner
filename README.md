# Anschlussplaner

Explore how EV chargers, heat pumps and rooftop solar affect a low-voltage grid. Anschlussplaner runs in your browser, uses pandapower for the calculations and includes SimBench networks to try it on.

I’m Mohamed Khaled, an electrical engineering and information technology student at the University of Duisburg-Essen. I built this project to learn how connection planning works: where a grid reaches its limits, which changes help, and what they might cost.

You can add connection requests on a map, check them together, compare plans and save your decisions. The project keeps a history of each step, with PDF and Excel reports at the end.

## Run locally

Use Python 3.11–3.13; I recommend 3.12.

On Windows, download and extract the repository, then open PowerShell in the folder containing `start-windows.ps1`:

```powershell
powershell -ExecutionPolicy Bypass -File .\start-windows.ps1
```

The first run installs the dependencies and creates a local demo account: **tito / 12345**. Open the address printed by the launcher, usually http://127.0.0.1:8000.

On macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python scripts/add_user.py tito 12345
python -m uvicorn anschlussplaner.api:create_app --factory --host 127.0.0.1 --port 8000
```

Keep one server process running. Accounts and projects are stored in `data/studies.sqlite3`; stop the server before backing it up.

## Try a project

1. Choose **New project**, pick a network and review its load assumptions. **City today** is a good starting point.
2. Check **Original grid** and repair any existing voltage or loading problems.
3. Select a home on the map and choose **Add connection here**. Enter the requested power, then add a few more requests.
4. Click **Check all together**. If the requests cause problems, use **Solve these problems** to compare grid upgrades and flexible connection options.
5. Choose **Use this plan**, review the result and **Finalize** to download the PDF report, Excel workbook or saved project.

The planner handles up to **12 open requests at once**, with **120 requests per project**. Add larger lists in groups and check the combined result after each plan. Earlier decisions stay in the grid calculation, so a later request can affect them.

Use **Undo** or **Ctrl+Z** to undo an edit. **History** lets you revisit earlier versions, and **Reopen** lets you continue a finalised project.

The **Capacity** view estimates extra EV or solar capacity and can run a representative day study. **Grid data** shows the network model; **Evidence** contains the assumptions and checks. You can also import a supported pandapower JSON or Excel network.

[Setup, walkthrough and demo](docs/start-and-demo.md)

## Power BI

[Village report](https://github.com/titoalsadany/anschlussplaner/raw/refs/heads/main/powerbi/Anschlussplaner-Village.zip) · [All five demo projects](https://github.com/titoalsadany/anschlussplaner/raw/refs/heads/main/powerbi/Anschlussplaner-PowerBI.zip)

Extract the whole ZIP and open `Anschlussplaner.pbip` in Power BI Desktop. Click **Home → Refresh** on first open, then save. For the five-project report, select a project on each page. `START.html` provides a browser preview without Power BI.

The reports compare the added requests with the final plan. Refresh reloads the included snapshot; it does not run a new grid calculation.

## PowerFactory

Choose **Download → PowerFactory** from a saved project step to export the network and a native single-line diagram as DGS, along with pandapower results for comparison.

The minimal reference network has been imported and its load flow checked. Selected transformer, solar and fixed-tap cases have also been compared. Larger layouts and complete city comparisons are still being checked.

[Export guide](docs/native-powerfactory-diagram.md) · [Recorded comparisons](evidence/powerfactory-phase4-user-results.md)

## Scope

This is a student project under active development. It includes six SimBench snapshots and a small teaching network. These are benchmark models, not measured networks from a grid operator.

Results depend on the chosen loads, equipment and operating points. Costs are estimates, and the day study represents one day. The tool supports preliminary studies; connection approval and a full standards assessment still require a separate engineering review.

[Project overview](docs/project-overview.html) · [Research and results](docs/research-evidence.html) · [Architecture](docs/architecture.md) · [Current work](docs/development.md)

## Development

With the virtual environment active:

```bash
python -m pip install -c requirements-tested.txt -e '.[test]'
python -m pip check
python -m pytest
node tests/request_guidance.cjs
```

The last check needs Node.js. Tests cover calculations, saved projects, account ownership, exports and reference cases. See the [verification record](evidence/phase4-native-verification.md) for recorded results.

To report a problem, include the network, assumptions, steps and error message. Leave out private network data and account details.

SimBench data retains its own licence terms; see [third-party notices](THIRD_PARTY_NOTICES.md). No source-code reuse licence has been selected yet.
