"""U.S. metro and remote healthcare staffing pages (NATIONAL_METROS_v1, 2026-11-30).

Same 15 metros as stafffinancial.com/accounting-recruiters/ and lawstaffgroup.net, plus a remote
page. build_pages.py renders each at healthcare-staffing-<slug>.html (for example
healthcare-staffing-dallas-tx.html, healthcare-staffing-remote.html).

MedPoint recruits from Atlanta. In these metros it runs Direct Hire and retained searches. It places
temps only where it can run payroll and only clinicians who hold a license valid in that state, so
every page says to ask first. Same copy rules as atlanta_areas.py: no client or employer names
(hospitals included), no numbers we cannot back up, "Direct Hire" never "permanent", video intros
are optional, HTML with "&amp;" for ampersands, no em dashes, every page written from scratch.

Fields: the AREAS fields from atlanta_areas.py (city, desc, hero, lede, market, roles, notes, faq,
nearby) plus
  slug      "dallas-tx" (or "remote")
  place     "Dallas, TX" (or "Remote (U.S.)")
  state     "Texas" (or "United States")
  region    "national" or "remote"
  kicker    a short label above the first heading, such as "North Texas" or "Nationwide"
  rules_h2  heading for the licensing and hiring-rules section
  rules     2-4 sentences: nurse and clinician licensing in that state (compact or not, as the
            sources state), plus pay-range or other hiring rules from Staff Financial's copy,
            ending with how MedPoint handles it
"""


def all_metros() -> list:
    import importlib
    order = ["new-york-ny", "los-angeles-ca", "chicago-il", "dallas-tx", "houston-tx", "austin-tx", "phoenix-az",
             "nashville-tn", "charlotte-nc", "denver-co", "seattle-wa", "san-francisco-ca", "washington-dc",
             "boston-ma", "miami-fl", "remote"]
    found = {}
    for mod in ("national_metros_a", "national_metros_b"):
        for m in importlib.import_module(mod).METROS:
            if m["slug"] in found:
                raise SystemExit(f"{m['slug']} is defined twice")
            found[m["slug"]] = m
    missing = [s for s in order if s not in found]
    extra = [s for s in found if s not in order]
    if missing or extra:
        raise SystemExit(f"metro data mismatch: missing {missing}, unexpected {extra}")
    return [found[s] for s in order]
