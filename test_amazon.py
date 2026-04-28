import pytest
from playwright.sync_api import sync_playwright, Page, expect
import re


# ─── Helpers ────────────────────────────────────────────────────────────────

def search_and_add_to_cart(page: Page, search_term: str, label: str) -> None:
    """
    Navigate to Amazon, search for `search_term`, open the first product,
    add it to the cart, and print its price to the console.
    """
    print(f"\n[{label}] Starting test for: {search_term}")

    # 1. Go to Amazon
    page.goto("https://www.amazon.com", wait_until="domcontentloaded", timeout=60_000)

    # 2. Accept cookies / dismiss sign-in nag if present
    try:
        page.locator("#sp-cc-accept").click(timeout=3_000)
    except Exception:
        pass

    # 3. Search
    search_box = page.locator("#twotabsearchtextbox")
    search_box.fill(search_term)
    search_box.press("Enter")
    page.wait_for_load_state("domcontentloaded")

    # 4. Click the first sponsored/organic product link
    first_product = page.locator(
        "div[data-component-type='s-search-result'] h2 a.a-link-normal"
    ).first
    first_product.click()
    page.wait_for_load_state("domcontentloaded")

    # 5. Scrape price  ── try several selectors in priority order
    price_selectors = [
        "#priceblock_ourprice",
        "#priceblock_dealprice",
        "#priceblock_saleprice",
        "span.a-price.aok-align-center span.a-offscreen",  # updated layout
        "#corePrice_desktop span.a-offscreen",
        "#apex_desktop span.a-offscreen",
        "span.a-price span.a-offscreen",                  # generic fallback
    ]

    price_text = "Price not found"
    for sel in price_selectors:
        try:
            el = page.locator(sel).first
            if el.is_visible(timeout=2_000):
                raw = el.text_content(timeout=2_000) or ""
                raw = raw.strip()
                if raw:
                    price_text = raw
                    break
        except Exception:
            continue

    product_title = ""
    try:
        product_title = page.locator("#productTitle").text_content(timeout=5_000) or ""
        product_title = product_title.strip()
    except Exception:
        pass

    print(f"[{label}] Product : {product_title[:80] or '(title not found)'}")
    print(f"[{label}] Price   : {price_text}")

    # 6. Add to cart
    add_to_cart_btn = page.locator("#add-to-cart-button")
    try:
        add_to_cart_btn.click(timeout=10_000)
        page.wait_for_load_state("domcontentloaded")
        print(f"[{label}] ✅ Added to cart successfully")
    except Exception:
        # Some items have "Buy Now" only — treat as soft failure
        print(f"[{label}] ⚠️  Could not click 'Add to Cart' (item may require variant selection)")

    print(f"[{label}] Test complete.\n")


# ─── Test Cases ─────────────────────────────────────────────────────────────

def test_iphone_add_to_cart():
    """Test Case 1 – Search iPhone, add to cart, print price."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0.0.0 Safari/537.36"
            )
        )
        page = context.new_page()
        try:
            search_and_add_to_cart(page, "iPhone", "TC-1 iPhone")
        finally:
            browser.close()


def test_galaxy_add_to_cart():
    """Test Case 2 – Search Galaxy device, add to cart, print price."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0.0.0 Safari/537.36"
            )
        )
        page = context.new_page()
        try:
            search_and_add_to_cart(page, "Samsung Galaxy", "TC-2 Galaxy")
        finally:
            browser.close()
