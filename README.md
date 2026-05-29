# Naukri Playwright Automation

## Setup

1. Clone this repository.
2. Create a folder named `Resume` in the project root.
3. Place your resume file inside the `Resume` folder.
4. Open `main.py` and update the `RESUME_FILE` constant:

```python
RESUME_FILE = "Resume\\<your resume filename>.pdf"
```

Replace `<your resume filename>.pdf` with the actual file name.

## First Run

1. Run `savedata.py`.
2. Log in to your Naukri account when prompted.
3. This saves your login details locally in the `naukri_profile` folder.

## Running the Automation

Run `main.py` whenever you want to execute the resume upload automation.

## Notes

- `savedata.py` saves your login/session data locally to `naukri_profile`.
- `main.py` uploads the resume from the `Resume` folder.
- You can customize file name formatting and headless mode in `main.py`.
