# Apps and Student Privacy

## App governance

Keep an **approved-app register**:

| Column | Example |
|---|---|
| App | Google Classroom |
| Audience / groups | Students - Classroom |
| Instructional owner | Grade 5 team |
| Age rating / under-13 use | 4+ / yes |
| Privacy review | Signed DPA (for example, Student Data Privacy Consortium), date |
| License | Apps and Books, device-based |
| Approved / review date | 2026-12 |

- Prefer **device-based Apps and Books licenses**, so no student Apple Accounts are needed.
- Review consumer apps (music, meditation, language, streaming) before allowing them on student devices. COPPA applies to apps collecting data from children under 13.
- Keep **front-office and staff apps** (texting, health, remote support) off student allowlists.

## FERPA

Staff devices that reach student records need a passcode, managed open-in, and no personal cloud backup. See [staff-restrictions.md](staff-restrictions.md).

## Minnesota: Minn. Stat. 13.32, subd. 13–14 (2022)

Applies to public schools in Minnesota, including charters, and their technology providers.

- **Subd. 14:** schools and technology providers may not electronically access or monitor a school-issued device's **location-tracking**, **audio/visual (camera, microphone)**, or **student interactions (keystrokes, web browsing)**, except:
  - a noncommercial educational purpose (instruction, technical support, exam proctoring) **with advance notice**
  - a judicial warrant
  - the device is reported missing or stolen
  - an imminent threat to life or safety (notice to the student or parent within 72 hours)
  - compliance with federal or state law
  - participation in federal or state funding programs such as E-Rate
- **Subd. 13:** technology-provider contracts need data safeguards, and parents must be notified of curriculum, testing and assessment technology providers.

**What this means for MDM configuration**
- Use **Lost Mode only for missing or stolen devices**. No routine location tracking.
- DNS or web filter **logging** and any **screen-viewing classroom tool** count as monitoring. Make sure the AUP or device agreement gives **advance notice**.
- Write down who can access location, logs or screens, when, and who approves it.

> Not legal advice. Confirm with the school's administration or counsel.

## Device disposal

Erase through MDM, release from ASM/ABM, remove from Mosyle, and record disposal (NIST SP 800-88).
