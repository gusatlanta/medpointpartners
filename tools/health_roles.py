"""Healthcare positions MedPoint places: one page per role (POSITIONS_WE_PLACE_v1, 2026-11-30).

Gus asked for MedPoint to get what NorthPoint got: say plainly which positions MedPoint places,
with an SEO page for each. The list comes from the site's own TITLE_GROUPS (services.html).
build_pages.py renders each role at <slug>-staffing.html.

Rules for this file (same as atlanta_areas.py): no client or employer names, no numbers we cannot
back up, "Direct Hire" never "permanent", video intros are optional. Accounting and finance roles
belong to Staff Financial. Body copy is HTML: write "&amp;" for an ampersand, no em dashes.
Write every role from scratch and keep shared wording between roles low.

Fields per role
  slug      "registered-nurse"           -> registered-nurse-staffing.html
  group     one of GROUPS' keys
  title     "Registered Nurse"           (singular, as in the H1)
  plural    "Registered Nurses"
  card      one line for the group grid (under 90 characters)
  desc      meta description, 120-158 characters
  hero      one or two sentences under the H1
  work      what the role does and where (3-4 sentences)
  screen    how MedPoint screens for it: licenses, certifications, EHR, settings, shifts (3-4 sentences)
  scope     the questions we ask the client before the search (3-4 sentences, questions are fine)
  terms     temp, temp-to-hire, Direct Hire or retained for this role (2-3 sentences)
  settings  4 short phrases: where this role works
  faq       three (question, answer) pairs specific to the role
  related   three other slugs
"""

GROUPS = {
    "nursing": "Nursing",
    "advanced": "Physicians &amp; Advanced Practice",
    "allied": "Allied Health &amp; Therapy",
    "office": "Medical Office &amp; Patient Access",
    "revenue": "Revenue Cycle &amp; Coding",
    "leadership": "Healthcare Leadership",
}

# Every slug, in display order. The writers fill in all but the example.
ORDER = [
    "registered-nurse", "licensed-practical-nurse", "certified-nursing-assistant", "nurse-manager", "director-of-nursing",
    "nurse-practitioner", "physician-assistant", "physician", "crna",
    "radiologic-technologist", "sonographer", "surgical-technologist", "phlebotomist", "respiratory-therapist",
    "physical-therapist", "occupational-therapist",
    "medical-assistant", "patient-access-representative", "prior-authorization-specialist", "credentialing-specialist",
    "medical-coder", "medical-biller", "revenue-cycle-manager",
    "practice-manager", "practice-administrator",
]

REGISTERED_NURSE = dict(
    slug="registered-nurse", group="nursing", title="Registered Nurse", plural="Registered Nurses",
    card="Clinic, procedure, infusion, case management and hospital RNs.",
    desc="Registered nurse staffing in Atlanta: clinic, procedure, infusion and hospital RNs for temp, temp-to-hire or Direct Hire. Screened and ready to interview.",
    hero="MedPoint Partners places registered nurses with Atlanta hospitals, physician practices, surgery centers and infusion clinics. Temp coverage for a leave, temp-to-hire, or a Direct Hire search for the long term.",
    work="An RN assesses patients, gives medications and treatments, educates patients and families, and coordinates care with physicians and the rest of the team. Outside the hospital, RNs run triage lines, start IVs in infusion suites, recover patients after procedures and manage chronic care for a practice's patient panel. A small practice often asks one RN to cover clinical work and supervise the medical assistants.",
    screen="We confirm an active Georgia or multistate compact license and the certifications the role needs, such as BLS, ACLS or PALS. We ask which settings and specialties the nurse has worked, which EHR they charted in, and how many patients they carried on a typical shift. For procedure and infusion roles we ask about sedation, recovery and IV starts, and every candidate's answers come with the résumé.",
    scope="Which specialty and setting is this, and which shift? Does the nurse supervise MAs or LPNs, or work alone with the providers? Is a specialty certification required, or will strong general experience do? What start date covers the gap you have now?",
    terms="RNs are placed temp, temp-to-hire or Direct Hire. A temp RN works on MedPoint's payroll with one invoice at an agreed bill rate, which keeps a leave or an open shift covered while you look for the right long-term hire.",
    settings=["Hospitals and health systems", "Physician and specialty practices", "Ambulatory surgery and infusion centers", "Home health and case management"],
    faq=[("Can you cover an RN during a leave?",
          "Yes. A temp RN can work for the length of the leave on MedPoint's payroll, and you get one invoice at a bill rate agreed up front."),
         ("Do you place RNs with a multistate license?",
          "Yes. Georgia is a compact state, and we confirm each nurse's license type and status before you interview."),
         ("Can a temp RN join our staff later?",
          "Yes. Temp-to-hire lets you see the nurse's work first, then move them to your payroll under a conversion agreed at the start.")],
    related=["licensed-practical-nurse", "nurse-manager", "nurse-practitioner"],
)


def all_roles() -> list:
    """Every role in ORDER. Parts written separately live in health_roles_a.py and health_roles_b.py."""
    import importlib
    found = {REGISTERED_NURSE["slug"]: REGISTERED_NURSE}
    for mod in ("health_roles_a", "health_roles_b"):
        for r in importlib.import_module(mod).ROLES:
            if r["slug"] in found:
                raise SystemExit(f"{r['slug']} is defined twice")
            found[r["slug"]] = r
    missing = [s for s in ORDER if s not in found]
    extra = [s for s in found if s not in ORDER]
    if missing or extra:
        raise SystemExit(f"role data mismatch: missing {missing}, unexpected {extra}")
    return [found[s] for s in ORDER]
