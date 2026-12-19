"""Smoke-test: render every GoaBnB page with Streamlit's AppTest (no exceptions)."""
from streamlit.testing.v1 import AppTest

PAGES = [
    "app.py",
    "pages/1_search.py",
    "pages/2_listing_details.py",
    "pages/3_compare.py",
    "pages/4_trip_planner.py",
    "pages/5_checkout.py",
    "pages/6_payment.py",
    "pages/7_confirmation.py",
]


def main():
    failures = []
    for path in PAGES:
        try:
            at = AppTest.from_file(path, default_timeout=60)
            at.run()
            if at.exception:
                errs = [str(e.value) for e in at.exception]
                failures.append((path, errs))
                print("FAIL", path, errs)
            else:
                print("OK  ", path)
        except Exception as exc:  # noqa: BLE001
            failures.append((path, [repr(exc)]))
            print("ERR ", path, repr(exc))
    if failures:
        print(f"\n{len(failures)} page(s) failed")
        raise SystemExit(1)
    print("\nALL PAGES RENDER WITHOUT EXCEPTIONS")


if __name__ == "__main__":
    main()
