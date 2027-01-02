def expand_overlays(page, library_id):
    """Open a library card's lazy-loaded Overlays section and wait for its controls."""
    placeholder = f'#library-form-container [data-library-lazy-section="overlays"][data-library-id="{library_id}"]'
    page.wait_for_selector(f'#library-form-container .library-settings-card[data-library-id="{library_id}"]', state="attached", timeout=15000)
    page.evaluate(
        """(selector) => {
          const el = document.querySelector(selector);
          if (!el) return;
          const section = el.closest('.accordion-collapse');
          section.classList.add('show');  // boards have no size while the section is closed
          if (el.dataset.lazyState !== 'loading') section.dispatchEvent(new Event('shown.bs.collapse', { bubbles: true }));
        }""",
        placeholder,
    )
    page.wait_for_function("(selector) => !document.querySelector(selector)", arg=placeholder, timeout=30000)
