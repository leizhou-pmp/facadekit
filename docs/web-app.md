# Running and deploying the FacadeKit web app

FacadeKit includes a Streamlit browser interface. There are two ways to use it:

- **Public web app:** deploy once to Streamlit Community Cloud, then open its URL in a browser. No local Python installation is needed for normal users.
- **Local app:** run it on your own computer for private or development use.

## Deploy a public web app

The repository includes a root-level `requirements.txt` and Streamlit configuration
for deployment.

1. Open [Streamlit Community Cloud](https://share.streamlit.io/) and sign in with GitHub.
2. Select **Create app**.
3. Choose repository `leizhou-pmp/facadekit`, branch `main`, and entrypoint file `app.py`.
4. Optionally set an app subdomain, such as `facadekit`, if it is available.
5. Select **Deploy**. Streamlit builds the environment from `requirements.txt`.
6. When deployment completes, open the generated `*.streamlit.app` URL. Bookmark it and use it like any normal website.

The first deployment is performed by the repository owner or a user with sufficient
repository permissions. After deployment, pushes to the selected GitHub branch are
automatically reflected in the deployed app. See the
[official deployment guide](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy).

## Local use

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\\Scripts\\Activate.ps1
python -m pip install -e ".[app,pdf]"
streamlit run app.py
```

Streamlit prints a local URL, normally `http://localhost:8501`.

## Available tools

The main app tabs include:

1. **Wind pressure:** basic velocity pressure, net facade pressure, panel resultant,
   and mullion tributary-width line load from user-entered values.
2. **Mullion beam:** simply supported or cantilever beam analysis using a solid
   rectangular or RHS idealisation.
3. **Continuous beam:** two to five spans in the current UI, with span-specific
   full-span and partial-span distributed loads plus point loads.
4. **Section properties:** geometric properties for a solid rectangle or RHS.

The left navigation also contains:

- **Transom:** pressure-to-line-load conversion, elastic beam demand checks and PDF export.
- **Load combinations:** user-defined factors applied to user-entered scalar effects.
- **Report builder:** generate a PDF record from verified input and result data.
- **Aluminium materials:** lookup of selected extrusion mechanical properties.

## Privacy and operational limitations

A public Community Cloud app can be opened by anyone who has its URL. This alpha
version has no user login, project-level access control, or secure project database.
Do not enter confidential client information, unpublished project data, personal
information, or sensitive engineering documents. Generated files and session data
should not be treated as a permanent project archive. Download and store required
records in an approved location.

The UI does not determine regional wind speeds, terrain factors, pressure coefficients,
alloy design strengths, local buckling, connection capacity, or standard-specific
ULS/SLS combinations.

Beam loads are treated as downward magnitudes in the beam solvers. Opposite wind
directions should be analysed as separate cases. The continuous beam solver assumes
constant EI, rigid continuity and vertical support restraints at every support.
See the individual calculation notes for further assumptions.

A report is only a formatted record of supplied information; it is not an independent
calculation check or certification. Do not treat a displayed status, colour or value
as approval for construction. The responsible engineer must independently review
the design basis, inputs, load cases, section properties, material properties and
results.
