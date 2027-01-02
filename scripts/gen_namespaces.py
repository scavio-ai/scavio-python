#!/usr/bin/env python3
"""Generate the sync and async namespace classes from ``scavio/_spec.py``.

The generated modules (``scavio/_namespaces_sync.py`` and
``scavio/_namespaces_async.py``) contain one class per provider, each with fully
typed, individually documented methods. Because both files are emitted from the
same spec by the same template, the sync and async surfaces are guaranteed to
stay in lock-step (a property additionally enforced by tests/test_parity.py).

Usage:
    python scripts/gen_namespaces.py        # rewrite both generated modules
    python scripts/gen_namespaces.py --check # fail if they are out of date
"""

from __future__ import annotations

import argparse
import importlib.util
import sys
import textwrap
from pathlib import Path

_PKG_ROOT = Path(__file__).resolve().parent.parent


def _load(name: str):
    """Import a scavio module, such as _spec.py, in isolation.

    Loading the module by path (rather than ``import scavio._spec``) avoids
    triggering the package ``__init__``, which imports the very namespace
    modules this script generates.
    """
    path = _PKG_ROOT / "scavio" / f"{name}.py"
    module_spec = importlib.util.spec_from_file_location(f"_scavio{name}", path)
    assert module_spec and module_spec.loader
    module = importlib.util.module_from_spec(module_spec)
    # Register before exec so dataclass processing can resolve cls.__module__.
    sys.modules[module_spec.name] = module
    module_spec.loader.exec_module(module)
    return module


_spec = _load("_spec")
_announced = _load("_credit_changes").announced
NAMESPACES = _spec.NAMESPACES
Endpoint = _spec.Endpoint
endpoints_for = _spec.endpoints_for

# Human-facing class name and one-line description per namespace.
_NS_META = {
    "google": ("Google", "Google endpoints (SERP, Maps, Shopping, Flights, Hotels, News, Trends)."),
    "amazon": ("Amazon", "Amazon product search, product detail, and seller offer endpoints."),
    "walmart": ("Walmart", "Walmart product search and lookup endpoints."),
    "youtube": ("YouTube", "YouTube search, video, transcript, channel, comment, and streams endpoints."),
    "reddit": ("Reddit", "Reddit search, post, comment, subreddit, user, and trending endpoints."),
    "x": ("X", "X search, tweet, and user endpoints."),
    "tiktok": ("TikTok", "TikTok profile, video, transcript, hashtag, and search endpoints."),
    "instagram": ("Instagram", "Instagram profile, media, and search endpoints."),
    "linkedin": ("LinkedIn", "LinkedIn person, company, job, post, and search endpoints."),
    "tiktok_shop": (
        "TikTokShop",
        "TikTok Shop search, product, review, category, shop, and URL-resolution endpoints.",
    ),
    "threads": ("Threads", "Threads profile, post, comment, and people-search endpoints."),
    "kuaishou": (
        "Kuaishou",
        "Kuaishou (China) profile, video, comment, search, tag, and trending endpoints.",
    ),
    "ebay": ("Ebay", "eBay live and sold listing search, listing detail, and seller endpoints."),
    "target": ("Target", "Target search, category, product, and review endpoints."),
    "home_depot": (
        "HomeDepot",
        "Home Depot search, product, review, store, availability and shipping endpoints "
        "(homedepot.com by default); country='ca' reads Home Depot Canada (homedepot.ca, CAD, "
        "prices and exact units per store; no shipping), which also has category, categories, "
        "stock, store and suggestions endpoints.",
    ),
    "zillow": ("Zillow", "Zillow listing search, property detail, and agent-review endpoints."),
    "booking": ("Booking", "Booking.com property search, hotel detail, and review endpoints."),
    "tripadvisor": (
        "Tripadvisor",
        "Tripadvisor location lookup, listing search, location detail, and review endpoints.",
    ),
    "indeed": ("Indeed", "Indeed job search, job detail, company, and company-review endpoints."),
    "airbnb": ("Airbnb", "Airbnb stay search, listing detail, and review endpoints."),
    "glassdoor": (
        "Glassdoor",
        "Glassdoor company lookup, employer profile, review, and salary endpoints.",
    ),
    "yelp": ("Yelp", "Yelp business search, business detail, and review endpoints."),
    "app_store": ("AppStore", "Apple App Store search, app detail, and review endpoints."),
    "google_play": ("GooglePlay", "Google Play search, app detail, and review endpoints."),
    "sec": (
        "SEC",
        "SEC EDGAR company lookup, filer profile, filings, XBRL facts, and full-text search.",
    ),
    "redfin": ("Redfin", "Redfin listing search, property detail, and market-stats endpoints."),
    "companies_house": (
        "CompaniesHouse",
        "UK Companies House register search, company, officer, and filing-history endpoints.",
    ),
    "g2": ("G2", "G2 software search, product profile, and review endpoints."),
    "capterra": ("Capterra", "Capterra software search, product profile, and review endpoints."),
    "google_ads": (
        "GoogleAds",
        "Google Ads Transparency advertiser lookup, ad search, and creative endpoints.",
    ),
    "meta_ads": (
        "MetaAds",
        "Meta Ad Library keyword search, advertiser ads, and single-ad endpoints.",
    ),
    "costco": (
        "Costco",
        "Costco search, product, warehouse price, stock, gas, coupon, deal, and clearance "
        "endpoints.",
    ),
    "trustpilot": (
        "Trustpilot",
        "Trustpilot business search, profile, review, and category endpoints.",
    ),
    "realtor": (
        "Realtor",
        "Realtor.com listing search, property, location, market, and agent endpoints.",
    ),
    "rightmove": (
        "Rightmove",
        "Rightmove UK property search, listing, sold price, and agent endpoints.",
    ),
    "mercadolibre": (
        "MercadoLibre",
        "Mercado Libre listing search, product, review, question, and best-seller endpoints.",
    ),
    "chatgpt": (
        "ChatGPT",
        "ChatGPT answers with cited sources, web searches and recommended products.",
    ),
    "gemini": (
        "Gemini",
        "Google Gemini answers with cited sources and recommended products.",
    ),
    "decathlon": (
        "Decathlon",
        "Decathlon sporting goods search and product detail across 7 country domains.",
    ),
    "specs": (
        "Specs",
        "Spec's search, product detail with every store's price, and store locator endpoints.",
    ),
    "lowes": (
        "Lowes",
        "Lowe's store-level search, product detail, store locator, and review endpoints.",
    ),
    "sams_club": (
        "SamsClub",
        "Sam's Club search, club-level product detail, club locator, Instant Savings, category,"
        " and review endpoints.",
    ),
    "canadian_tire": (
        "CanadianTire",
        "Canadian Tire store-level search, product, store locator, availability, clearance, and"
        " deal endpoints.",
    ),
    "dollar_general": (
        "DollarGeneral",
        "Dollar General store-level search, product, store locator with unit counts, deal, and "
        "coupon endpoints.",
    ),
    "sephora": (
        "Sephora",
        "Sephora search, category, and product detail endpoints with per-shade stock and review "
        "sentiment (sephora.com by default); country='ca' reads Sephora Canada (sephora.com/ca, "
        "CAD), which also has brand, brands, suggestions, offers, stores and store endpoints.",
    ),
    "ulta": (
        "Ulta",
        "Ulta Beauty search, category, product detail, and nearby-store availability endpoints.",
    ),
    "aldi": (
        "Aldi",
        "ALDI store-level search, product detail, and store locator endpoints (in-store, pickup"
        " or delivery prices).",
    ),
    "micro_center": (
        "MicroCenter",
        "Micro Center store-level search, product detail with open-box units, and store list "
        "endpoints.",
    ),
    "walgreens": (
        "Walgreens",
        "Walgreens search, product detail, store locator, and multi-store stock endpoints.",
    ),
    "cvs": (
        "Cvs",
        "CVS search, product detail, and per-store stock endpoints.",
    ),
    "whole_foods": (
        "WholeFoods",
        "Whole Foods Market store-level search, category, deal, product, store, and sales flyer"
        " endpoints.",
    ),
    "harbor_freight": (
        "HarborFreight",
        "Harbor Freight search, clearance, product, batch price, store locator, store stock, "
        "and review endpoints.",
    ),
    "petsmart": (
        "Petsmart",
        "PetSmart search, product detail, store locator with unit counts, store stock, and deal"
        " endpoints.",
    ),
    "petco": (
        "Petco",
        "Petco search, category, product detail, store locator, and store inventory endpoints.",
    ),
    "iherb": (
        "Iherb",
        "iHerb search, product detail, batch price, and review summary endpoints (online only).",
    ),
    "chewy": (
        "Chewy",
        "Chewy search and product detail endpoints with one-time and Autoship prices.",
    ),
    "menards": (
        "Menards",
        "Menards product detail with rebates and per-store stock, and store locator endpoints.",
    ),
    "nordstrom": (
        "Nordstrom",
        "Nordstrom search, category, brand, product, reviews, pickup availability, store "
        "locator, and autocomplete endpoints.",
    ),
    "nordstrom_rack": (
        "NordstromRack",
        "Nordstrom Rack search, category (clearance, flash events), brand, product, reviews, "
        "pickup availability, store locator, and autocomplete endpoints.",
    ),
    "best_buy": (
        "BestBuy",
        "Best Buy search, product (open-box offers), reviews, category, Deal of the Day, "
        "store locator, store pickup availability, autocomplete, and batch price endpoints "
        "(bestbuy.com by default); country='ca' reads Best Buy Canada (bestbuy.ca, CAD, exact "
        "units per store, EHF by province), which also has a questions endpoint.",
    ),
    "tcgplayer": (
        "Tcgplayer",
        "TCGplayer card and sealed product search, product (per-SKU market price), live listings, "
        "price history, recent sales, games, sets, set price guide, autocomplete, trending, and "
        "seller endpoints.",
    ),
    "vinted": (
        "Vinted",
        "Vinted second-hand listing search, product, seller profile, seller listings, seller "
        "feedback, brands, autocomplete, filters, and category endpoints across 27 country "
        "sites.",
    ),
    "macys": (
        "Macys",
        "Macy's search, product (batch of 10), reviews, category, brand, deals (clearance, Last "
        "Act, Black Friday), store locator, store pickup availability, and autocomplete "
        "endpoints.",
    ),
    "saks": (
        "Saks",
        "Saks Fifth Avenue search, product, category, designer page, sale and new-arrival "
        "listings, store locator, store pickup availability, suggestions, and designer index "
        "endpoints.",
    ),
    "kohls": (
        "Kohls",
        "Kohl's search, product, category, brand page, clearance / sale / Kohl's Cash / Sephora "
        "listings, store locator, store pickup stock, suggestions, and coupon code endpoints.",
    ),
    "jcpenney": (
        "Jcpenney",
        "JCPenney search, product (batch of 20), category, brand, clearance / sale / Black Friday "
        "/ BOGO deal listings, store locator, store unit counts, suggestions, coupon code, "
        "review text and Q&A endpoints.",
    ),
    "dicks": (
        "Dicks",
        "Dick's Sporting Goods search, per-SKU product detail, batch product summary, newest "
        "reviews, category, brand, clearance / sale / weekly deal listings, store unit counts "
        "(DICK'S, Golf Galaxy, Public Lands) and suggestion endpoints.",
    ),
    "footlocker": (
        "Footlocker",
        "Foot Locker search, product detail with per-size availability, category, brand, sale / "
        "exclusives / promo-eligible deal listings, release calendar, store locator, store "
        "availability, review and Q&A endpoints across 13 storefronts.",
    ),
    "fanatics": (
        "Fanatics",
        "Fanatics merchandise search, product detail with per-size stock levels and "
        "personalization, team / player / league / brand listings, sale / clearance / under-25 "
        "deals and review endpoints across 8 storefronts and 4 US league stores.",
    ),
    "carrefour": (
        "Carrefour",
        "Carrefour grocery search with national or store-level prices, product detail with "
        "Nutri-Score, ingredients and nutrition, reviews, category and promotion listings, "
        "suggestions, store locator, store availability and store detail with fuel prices "
        "(carrefour.fr; search and product also on Argentina, Romania and Belgium).",
    ),
    "allegro": (
        "Allegro",
        "Allegro marketplace search, offer detail with the 30-day lowest price and auction "
        "state, catalogue product with the first 20 reviews, every seller's offer for one "
        "product, seller offers and seller feedback, and category listings (allegro.pl, plus "
        "allegro.cz, allegro.sk and allegro.hu).",
    ),
    "olx": (
        "Olx",
        "OLX Europe classifieds search, ad detail, seller and seller ads, category filters, "
        "category tree, location and search suggestions, and similar ads (olx.pl, plus olx.ro, "
        "olx.pt, olx.bg, olx.ua, olx.kz and olx.uz).",
    ),
    "company": (
        "Company",
        "Company enrichment: a company's published emails, phone numbers, social profiles, "
        "contact page and owner from its website or a Google Maps place_id.",
    ),
    "heb": (
        "Heb",
        "HEB grocery search, product detail, and store locator endpoints, store-targetable.",
    ),
    "kroger": (
        "Kroger",
        "Kroger, QFC, Fred Meyer, Jay C Food Stores, Smith's, Ralphs and King Soopers "
        "grocery search, product detail, "
        "store-level prices, store "
        "locator, category, weekly digital deals, digital coupons and search suggestion "
        "endpoints.",
    ),
    "publix": (
        "Publix",
        "Publix grocery search, product and nutrition, category, category tree, weekly ad, "
        "Extra Savings, digital coupons, savings search, deli and bakery order-ahead menu, store "
        "locator and search suggestion endpoints, store-scoped.",
    ),
    "ikea": (
        "Ikea",
        "IKEA search, product, reviews, category, category tree, deal lists, search suggestion, "
        "store locator, stock by store, bulk item lookup, prices by country and As-is offer "
        "endpoints, across 55 markets.",
    ),
    "wayfair": (
        "Wayfair",
        "Wayfair search, product, category and sale event endpoints for wayfair.com, "
        "wayfair.ca, wayfair.co.uk and wayfair.ie, plus the AllModern, Birch Lane, Joss & Main "
        "and Perigold sites.",
    ),
    "ashley": (
        "Ashley",
        "Ashley Furniture search, product, category, deal event, store locator and store "
        "endpoints for ashleyfurniture.com, plus search and product on Ashley's licensed "
        "storefronts in Canada, Mexico, the Philippines, Saudi Arabia and Turkey.",
    ),
    "maisonsdumonde": (
        "MaisonsDuMonde",
        "Maisons du Monde search, product, category, deals, reviews, store finder, store, "
        "store stock and marketplace seller endpoints for France, Belgium (French or Dutch), "
        "Luxembourg, the Netherlands, Germany, Spain, Italy, Portugal and Switzerland (French, "
        "German or Italian).",
    ),
    "trendyol": (
        "Trendyol",
        "Trendyol search, product (buy box and every other seller), category, brand, reviews, "
        "questions, seller, deals, coupons, rankings, suggestions and delivery endpoints for "
        "the Turkish storefront and Trendyol's international storefronts (35 markets).",
    ),
    "nintendo": (
        "Nintendo",
        "Nintendo eShop search, product, prices (one game's price, sale price and sale end in "
        "each eShop country), deals, releases and DLC endpoints for 46 countries across the "
        "Americas, Europe, Oceania, South Africa, Japan, Korea, Hong Kong and Taiwan.",
    ),
    "hm": (
        "Hm",
        "H&M search, product (prices, member price, colours, online stock by size, rating and "
        "the latest reviews), stock, stores, category, deals, new arrivals, suggestions and "
        "production endpoints for 47 countries across Europe, the Americas, the Middle East, "
        "Asia and Australia.",
    ),
    "zara": (
        "Zara",
        "Zara search, product, materials, online stock, stores, store stock, categories, "
        "category, deals, new arrivals, prices by country and suggestions endpoints for 102 "
        "storefronts across Europe, the Americas, the Middle East, Africa, Asia and Oceania.",
    ),
    "asos": (
        "Asos",
        "ASOS search, product, online stock by size, reviews, suggestions, category, categories, "
        "brands, deals, new arrivals and markets endpoints for 235 countries (13 ASOS stores, "
        "245 country-currency combinations).",
    ),
    "mercari": (
        "Mercari",
        "Mercari search (on sale and sold), item, category, categories, brands, brand, deals and "
        "trending endpoints for Mercari US and Mercari Japan, plus Mercari Japan seller, seller "
        "reviews and Mercari Shops shop endpoints.",
    ),
    "bolcom": (
        "Bolcom",
        "bol.com search, product (by id, link or EAN), offers (the 10 lowest-priced), seller, "
        "seller products, category, brand, deals and campaign endpoints for the bol.com "
        "storefronts nl-nl, be-nl and be-fr (the Netherlands and Belgium, EUR).",
    ),
    "uniqlo": (
        "Uniqlo",
        "Uniqlo search, product, online stock, store stock, stores, reviews, suggestions, "
        "category, deals, new arrivals, categories and prices by country endpoints: every "
        "endpoint on us, jp and kr, search + product on tw, hk and cn, product + prices on 35 "
        "more storefronts across Europe, Asia-Pacific and Canada.",
    ),
    "depop": (
        "Depop",
        "Depop search, product, category, brand, explore and suggestions endpoints for the "
        "buyer markets us, gb, au, ie, ca, nz, de, fr and it, plus global shop, shop products, "
        "shop sold, shop reviews, shops search, categories and brands endpoints and US similar "
        "listings.",
    ),
    "poshmark": (
        "Poshmark",
        "Poshmark search, sold, category, brand, brands, suggestions, parties, party listings "
        "and similar endpoints for poshmark.com (us) and poshmark.ca (ca), plus global listing, "
        "closet, closet listings, Love Notes, closets search and category tree endpoints.",
    ),
    "thredup": (
        "Thredup",
        "thredUP search, sold, product, category, brand, deals, rescue boxes, categories, brands, "
        "suggestions, trending and similar endpoints for thredUP's US store (thredup.com, USD).",
    ),
    "fashionnova": (
        "Fashionnova",
        "Fashion Nova search, product, collection, categories, suggestions, reviews and similar "
        "endpoints across Fashion Nova's 104 country storefronts (local currency, en or es).",
    ),
    "argos": (
        "Argos",
        "Argos search, product, store stock, stores, reviews, questions, categories, category, "
        "deals and suggestions endpoints for argos.co.uk (UK, GBP).",
    ),
    "mediaexpert": (
        "MediaExpert",
        "Media Expert search, product, store stock, stores, reviews, category, categories, brands, "
        "brand, promotions, outlet, seller and suggestions endpoints for mediaexpert.pl "
        "(Poland, PLN).",
    ),
    "action": (
        "Action",
        "Action (action.com, the European non-food discount store) search, product, products, "
        "category, categories, brand, brands, new arrivals, weekly deals, collection, suggestions, "
        "stores, store, reviews and webshop endpoints for 19 storefronts in 16 countries.",
    ),
    "hema": (
        "Hema",
        "HEMA (hema.com, the Dutch variety store) search, product, category, categories, new "
        "arrivals, sale, offers, campaign, suggestions, store stock, stores, store and reviews "
        "endpoints for the nl, be, fr and de webshops (stores also lu and at).",
    ),
    "autozone": (
        "Autozone",
        "AutoZone (autozone.com, the US auto parts retailer) search, product, category, brand, "
        "vehicles, reviews, stores, store, categories, clearance, rebates and store stock "
        "endpoints (also autozone.com.br and autozone.com.mx).",
    ),
    "instacart": (
        "Instacart",
        "Instacart (instacart.com, the US and Canada grocery delivery and pickup marketplace) "
        "retailers, search, cross-store search, product, price compare, categories, category, "
        "deals, stores, suggestions and reviews endpoints (also instacart.ca).",
    ),
    "oreilly": (
        "Oreilly",
        "O'Reilly Auto Parts (oreillyauto.com, the US auto parts retailer) search, "
        "cross-reference, product, vehicles, compatibility, category, categories, brand, store "
        "stock, stores, store, suggestions, rebates and deals endpoints (store directory also "
        "for Mexico).",
    ),
    "acehardware": (
        "Acehardware",
        "Ace Hardware (acehardware.com, the US hardware cooperative) search, product (priced "
        "for an Ace store), store stock (exact units at up to 25 stores or a store and its 25 "
        "nearest), store, stores, category, categories, brand, deals, weekly ad and paint "
        "colors endpoints.",
    ),
    "tractorsupply": (
        "Tractorsupply",
        "Tractor Supply (tractorsupply.com, the US rural lifestyle retailer) search, product "
        "(priced for one store or ZIP), store prices (one item at up to 25 stores), store stock "
        "(exact units and in-transit stock at up to 25 stores), fulfillment, stores, store, "
        "category, categories, brand, deals and promotions endpoints.",
    ),
    "michaels": (
        "Michaels",
        "Michaels (michaels.com, the US and Canada arts and crafts retailer) search, product, "
        "store stock (exact units at the stores near a ZIP or postal code), store inventory (up "
        "to 30 SKUs at one store), stores, store, category, categories, brand, deals and "
        "suggestions endpoints.",
    ),
    "nike": (
        "Nike",
        "Nike (nike.com, including Jordan Brand) search, product (every size with its GTIN), "
        "category, brand (Jordan, ACG, SB), deals, releases (the launch calendar with per-size "
        "levels), release and reviews endpoints, on 62 storefronts.",
    ),
    "staples": (
        "Staples",
        "Staples (staples.com, the US office supply retailer; Staples Canada at staples.ca) "
        "search, product (price per unit, page yield, promotions), category, categories, deals, "
        "coupons, store-stock (units at the stores near a ZIP), stores, store, reviews, "
        "questions and trending endpoints.",
    ),
    "dollartree": (
        "DollarTree",
        "Dollar Tree (dollartree.com, the US and Canada discount variety store chain) search, "
        "product (unit price, case price, case pack, minimum quantity), category, categories, "
        "brand, deals (sale, clearance, New Arrivals, More Choices), store-stock (units at a "
        "store and its nearby stores), stores, store and reviews endpoints.",
    ),
    "discounttire": (
        "DiscountTire",
        "Discount Tire (discounttire.com, the US tire and wheel retailer, America's Tire in "
        "parts of CA, PA, NJ and NY) search (tires by size), vehicle (year, make, model, trim, "
        "size option, fitment), vehicle-tires, product, model, store-stock (exact units at the "
        "stores near a ZIP), stores, store, reviews, store-reviews, wheels, browse, categories, "
        "suggestions and appointments (read only) endpoints; prices are per store.",
    ),
    "vevor": (
        "Vevor",
        "VEVOR (vevor.com, the tools and equipment seller with storefronts in 13 countries) "
        "search, product, shipping (fee and delivery date by US state or Canadian province), "
        "reviews, questions, suggestions, categories, category, collections, deals and prices "
        "(the same SKU on all 13 storefronts) endpoints; prices are per storefront.",
    ),
    "nellis": (
        "Nellis",
        "Nellis Auction (nellisauction.com, the liquidation auction marketplace with pickup "
        "warehouses in Las Vegas, Phoenix, Houston, Philadelphia, Denver and Dallas) search "
        "(open auctions), item (open, closed or sold, with the bid history and a sold item's "
        "final price), locations and categories endpoints; per shopping location.",
    ),
    "dermstore": (
        "Dermstore",
        "Dermstore (dermstore.com, the US skincare and beauty retailer, shipping to the US and "
        "Canada) search, list (any list page by path), product (variants, UPC, offer banner, the 10 "
        "latest reviews), suggestions, offers (with end times), brands and categories endpoints; "
        "us or ca (Dermstore's own CAD prices).",
    ),
    "offerup": (
        "Offerup",
        "OfferUp (offerup.com, the US local marketplace for buying and selling used items, cars "
        "and trucks) search (around a US ZIP), listing (condition, posted date, vehicle details, "
        "no VIN), category, categories and seller (public profile numbers, the first 20 "
        "listings) endpoints; US only, asking prices in USD.",
    ),
    "sportchek": (
        "Sportchek",
        "SportChek (sportchek.ca, Canada's sporting goods retailer, a Canadian Tire Corporation "
        "banner) search, list (category and deals pages by path), product (variants with their "
        "own price, was price and sale end date, units at the assigned store and online), "
        "reviews, suggestions, store, brands and categories endpoints; English only, prices in "
        "CAD, 1 credit each.",
    ),
    "marks": (
        "Marks",
        "Mark's (marks.com, the Canadian workwear, casual clothing and footwear retailer, a "
        "Canadian Tire Corporation banner; L'Equipeur in French) search, list (category and "
        "deals pages by path), product (variants with their own price, was price and sale end "
        "date, units at the assigned store and online), questions, suggestions, store, brands "
        "and categories endpoints; language en or fr (L'Equipeur) on search, list, product, "
        "brands and categories, prices in CAD, 1 credit each.",
    ),
    "rona": (
        "Rona",
        "RONA (rona.ca, the Canadian home improvement retailer: RONA+ and RONA stores) search, "
        "product, prices (up to 60 articles at one store), category, categories, stores, store, "
        "stock (stores near a store with units) and deals endpoints; Canada only, prices in "
        "CAD, language en or fr.",
    ),
    "pcexpress": (
        "Pcexpress",
        "PC Express (Loblaw's online grocery for Real Canadian Superstore, No Frills, Loblaws, "
        "Zehrs, Fortinos, Valu-mart, Your Independent Grocer, Wholesale Club, Provigo and Maxi) "
        "search, category, collection, product, stores, store and suggestions endpoints; Canada "
        "only, prices in CAD at each banner's default store, banner (10) and language en or fr.",
    ),
    "spacenk": (
        "Spacenk",
        "Space NK (spacenk.com, the London-based luxury beauty retailer) search, category, "
        "brand, brands, product, reviews, suggestions, stores (UK) and offers endpoints; markets "
        "uk, ie, nl, au, each in its own currency; 1 credit each (a full listing up to 5)."
    ),
    "lookfantastic": (
        "Lookfantastic",
        "Lookfantastic (lookfantastic.com, THG's beauty retailer with 10 country sites) search, "
        "list, product, suggestions, offers, brands and categories endpoints; market (10 sites) "
        "and currency on every method, 1 credit each."
    ),
    "cultbeauty": (
        "Cultbeauty",
        "Cult Beauty (cultbeauty.co.uk, THG's beauty retailer) search, list, product, "
        "suggestions, offers, brands and categories endpoints; market gb or intl and currency "
        "(12) on every method, 1 credit each."
    ),
    "yesstyle": (
        "Yesstyle",
        "YesStyle (yesstyle.com, the Hong Kong-based online store for Asian beauty and fashion) "
        "search, category, brand, brands, deals, product, reviews, suggestions and markets "
        "endpoints; prices set per shipping country (39 countries); listings and product 2 "
        "credits, product with variants 3, the rest 1."
    ),
    "notino": (
        "Notino",
        "Notino (notino.com, the Brno-based online perfume and cosmetics store) search, product, "
        "reviews, category, brand, promo, brands, suggestions, stores and store endpoints; 27 "
        "storefronts in their own language and currency; 1 credit (gb 2), a paged, sorted or "
        "filtered list 3 (gb 4)."
    ),
    "douglas": (
        "Douglas",
        "Douglas (douglas.de, the Dusseldorf-based beauty retailer) search, category, brand, "
        "deals, product, stores, store, review_summary, suggestions and brands endpoints; 15 "
        "storefronts in 13 countries; 1 credit each (2 on it)."
    ),
    "boots": (
        "Boots",
        "Boots (boots.com, the UK health and beauty retailer, and boots.ie) product, "
        "store_stock, stores and store endpoints; markets uk and ie; 1 credit each (2 when the "
        "answer comes on a second attempt). No search endpoint: start from a product link."
    ),
    "rockauto": (
        "Rockauto",
        "RockAuto (rockauto.com, the online auto parts catalog) vehicles, categories, parts, "
        "search, brand, brands, part, suggestions, resolve, tools and promotions endpoints; the "
        "US catalog in 15 display currencies, language en, es, fr or de; 1 credit each."
    ),
    "carscom": (
        "Carscom",
        "Cars.com (cars.com, the US car marketplace) search, listing, dealer, dealer_inventory, "
        "dealer_reviews, model_reviews, dealers and research endpoints; US only, prices in USD, "
        "1 credit each."
    ),
    "autotrader": (
        "Autotrader",
        "Autotrader (autotrader.com, the US car marketplace) search, listing, dealers, dealer "
        "and makes endpoints; US only, prices in USD, KBB price ranges as given, 2 credits each."
    ),
    "cargurus": (
        "Cargurus",
        "CarGurus (cargurus.com, the car marketplace in the US, Canada and the UK) search, "
        "dealer, dealers, price_trends, research, expert_reviews, makes and models endpoints; "
        "markets us, us-es, ca, ca-fr, uk; 1 credit each."
    ),
    "carmax": (
        "Carmax",
        "CarMax (carmax.com, the US used-car retailer) search, listing, photos, stores, store, "
        "store_inventory, reviews, review_summary, suggestions, makes, models and car_value "
        "endpoints; US only, prices in USD, 1 credit each."
    ),
    "carvana": (
        "Carvana",
        "Carvana (the US online used-car retailer) search, vehicle, model_guide, trims, make and "
        "makes endpoints; US only, prices in USD, Carvana's own city pages for the location (no "
        "ZIP targeting), 1 credit each."
    ),
    "bringatrailer": (
        "Bringatrailer",
        "Bring a Trailer (bringatrailer.com, the online collector-car auction site) results, "
        "price_history, listing, live, make, model, location and suggestions endpoints; one "
        "site, each lot in its own currency, 1 credit each."
    ),
    "rentcom": (
        "Rentcom",
        "Rent.com (rent.com) and Apartment Guide (apartmentguide.com, same inventory; site rent "
        "or apartmentguide) search, listing, building, rent_trends, suggestions and cities "
        "endpoints; US rentals, rents in USD, 1 credit each."
    ),
    "trulia": (
        "Trulia",
        "Trulia (trulia.com, Zillow Group's home and neighborhood site) neighborhood, search, "
        "property, school and suggestions endpoints; US only, prices in USD, language en or es; "
        "1 credit each."
    ),
    "streeteasy": (
        "Streeteasy",
        "StreetEasy (streeteasy.com, Zillow Group's New York City real estate site) search, "
        "listing, building, buildings and market endpoints; NYC and North NJ (market data NYC "
        "only), prices in USD, 1 credit each."
    ),
    "rentcafe": (
        "Rentcafe",
        "RentCafe (rentcafe.com, Yardi's US and Canada rental listing site) search, property, "
        "floorplan_units, reviews, suggestions and rent_trends endpoints; markets us and ca "
        "(English or French), rents in USD or CAD, 1 credit each."
    ),
    "vrbo": (
        "Vrbo",
        "Vrbo (vrbo.com, Expedia Group's vacation rental site) search, property and suggestions "
        "endpoints; 20 market-languages; billed on actual cost: 2 credits per attempt (a search "
        "usually 2 to 8)."
    ),
    "truecar": (
        "Truecar",
        "TrueCar (truecar.com, the US car-buying marketplace) search, listing, model, reviews, "
        "dealer, dealer_inventory, suggestions, makes and models endpoints; US only, prices in "
        "USD, 1 credit each."
    ),
    "edmunds": (
        "Edmunds",
        "Edmunds (edmunds.com, the US car research and shopping site) search, listing, reviews, "
        "dealer, model, price, appraisal and makes endpoints; US only, prices in USD, 2 credits "
        "each."
    ),
    "kbb": (
        "Kbb",
        "Kelley Blue Book (kbb.com, Cox Automotive's car value and research site) car_value, "
        "model, search, listing, reviews, dealers, dealer and makes_models endpoints; US only, "
        "prices in USD; 1 credit each (a car value at a zip 2, up to 6; deeper review pages up "
        "to 5)."
    ),
    "movoto": (
        "Movoto",
        "Movoto (movoto.com, the US home search site owned by Lower) search, property, "
        "market_trends, suggestions and school endpoints; US only, prices in USD, 1 credit each."
    ),
    "hotpads": (
        "Hotpads",
        "HotPads (hotpads.com, Zillow Group's rental search site) search, listing, "
        "price_history, fees and suggestions endpoints; US rentals, rents in USD, 1 credit each."
    ),
    "apartmentlist": (
        "Apartmentlist",
        "Apartment List (apartmentlist.com, the US rental search site) suggestions, search, "
        "listing, rent_report, market_summary and review_summaries endpoints; US only, rents in "
        "USD, 1 credit each."
    ),
    "compass": (
        "Compass",
        "Compass (compass.com, the US real estate brokerage) search, listing and suggestions "
        "endpoints; homes for sale, for rent and sold across the US, prices in USD, 2 credits "
        "each."
    ),
    "affordablehousing": (
        "Affordablehousing",
        "AffordableHousing.com (affordablehousing.com, the US affordable and Section 8 rental "
        "site) search, listing, suggestions, waiting_lists, housing_authority and "
        "housing_authorities endpoints; US only, rents in USD; search and suggestions 2 credits, "
        "the others 1."
    ),
    "lennar": (
        "Lennar",
        "Lennar (lennar.com, the US homebuilder) search, community, plan, home, master_planned, "
        "markets, market, suggestions, resolve, promotions and payment endpoints; US only, "
        "prices in USD, 1 credit each."
    ),
    "extraspace": (
        "Extraspace",
        "Extra Space Storage (extraspace.com, the US self-storage REIT) search, facility, "
        "reviews, city_prices and locations endpoints; US only, unit prices in USD, 1 credit "
        "each."
    ),
    "publicstorage": (
        "Publicstorage",
        "Public Storage (publicstorage.com, the US self-storage operator, also in Canada) "
        "search, facility and reviews endpoints; market us or ca (English or French), unit "
        "prices in USD or CAD, 1 credit each."
    ),
    "estatesales": (
        "Estatesales",
        "EstateSales.net (estatesales.net, the US estate sale directory) sales, sale, companies, "
        "company, search and item endpoints; US only, prices in USD, 1 credit each."
    ),
    "goodreads": (
        "Goodreads",
        "Goodreads (goodreads.com, Amazon's book community) search, book, reviews, suggestions, "
        "author, author_books, series, editions, list, book_lists, list_search, quotes, genre "
        "and new_releases endpoints; one global English site, 1 credit each."
    ),
    "expedia": (
        "Expedia",
        "Expedia (expedia.com, Expedia Group's travel booking site) search, property, "
        "price_calendar and suggestions endpoints; 51 market-languages (market); billed on "
        "actual cost: 2 credits (1 on some New Zealand, Korea and Indonesia pages)."
    ),
    "academy": (
        "Academy",
        "Academy Sports + Outdoors (academy.com, the US sporting goods retailer) search, "
        "product, store_availability, stores, store, category, categories, deals and suggestions "
        "endpoints; US only, prices in USD (national), exact units per store, 1 credit each."
    ),
    "bathandbodyworks": (
        "Bathandbodyworks",
        "Bath & Body Works (bathandbodyworks.com, the US body care and home fragrance retailer, "
        "and bathandbodyworks.ca) search, category, categories, product, promotions, offers, "
        "store_availability, store, stores and reviews_summary endpoints; country us or ca, "
        "prices in USD or CAD, 1 credit each."
    ),
    "gap": (
        "Gap",
        "Gap Inc. (gap.com: Gap, Old Navy, Banana Republic, Athleta, Gap Factory and Banana "
        "Republic Factory, chosen with brand) search, category, categories, product, prices, "
        "stores, store, store_stock, suggestions, trending and deals endpoints; country us or ca "
        "(English or French), prices in USD or CAD, 1 credit each."
    ),
    "rakuten": (
        "Rakuten",
        "Rakuten (rakuten.com, the cashback site formerly Ebates) stores, store, store_coupons, "
        "rates, search, suggestions, category, deals and in_store endpoints; country us, gb or "
        "ca (English or French), 1 credit each."
    ),
    "bjs": (
        "Bjs",
        "BJ's Wholesale Club (bjs.com, the US warehouse club) product, search, category, "
        "categories, reviews, coupons and clubs endpoints; US only, prices in USD, 1 credit each."
    ),
    "zappos": (
        "Zappos",
        "Zappos (zappos.com, the US shoe and clothing store) and 6pm (6pm.com, its outlet site, "
        "chosen with site) search, product, reviews, questions, lowest_prices, categories and "
        "suggestions endpoints; US only, prices in USD, 1 credit each."
    ),
    "newegg": (
        "Newegg",
        "Newegg (newegg.com, the US computer and electronics store) search, category, "
        "categories, product, offers, reviews, deals, seller, seller_products and suggestions "
        "endpoints; country us, ca or one of 9 Newegg Global storefronts (local currency), 2 "
        "credits each."
    ),
    "rei": (
        "Rei",
        "REI (rei.com, the US outdoor co-op) search, category, deals, product, reviews, "
        "store_stock, stores, store and suggestions endpoints; US only, prices in USD, 2 credits "
        "each."
    ),
    "qvc": (
        "Qvc",
        "QVC (qvc.com, qvcuk.com, qvc.de, qvc.it, qvc.jp) and HSN (hsn.com), the video shopping "
        "networks, chosen with site: search, product, products, todays_special, on_air, "
        "program_guide, recently_aired, category, suggestions and reviews endpoints; QVC market "
        "us, uk, de, it or jp (local currency), HSN US only, 1 credit each."
    ),
    "barnesandnoble": (
        "Barnesandnoble",
        "Barnes & Noble (barnesandnoble.com, the US bookseller) search, product, "
        "store_availability, stores, store, suggestions, bestsellers, category, categories and "
        "deals endpoints; US only, prices in USD, store pickup flags (no unit counts), 1 credit "
        "each."
    ),
    "thriftbooks": (
        "Thriftbooks",
        "ThriftBooks (thriftbooks.com, the US online used-book seller) search, isbn, work, "
        "edition, copies, editions, reviews and suggestions endpoints; US storefront, prices in "
        "USD per format and condition, 1 credit each."
    ),
    "uhaul": (
        "Uhaul",
        "U-Haul (uhaul.com, the US and Canada truck rental and self-storage company) "
        "truck_quote, locations, location, storage_search, storage_facility, reviews, "
        "suggestions and supplies endpoints; US and Canada (English, Spanish or French site), 1 "
        "credit each. Truck quotes are U-Haul's public quote form, never a reservation."
    ),
    "williamssonoma": (
        "Williamssonoma",
        "Williams-Sonoma, Inc. brands (Williams Sonoma, Pottery Barn, Pottery Barn Kids, Pottery "
        "Barn Teen, West Elm, Rejuvenation, Mark and Graham, chosen with brand) product, "
        "configurator, delivery_estimate, stock, store_pickup, stores, floor_samples, "
        "categories, category, search, popular_searches and reviews endpoints; market us (ca for "
        "product), 1 credit each, 5 for search and category."
    ),
    "belk": (
        "Belk",
        "Belk (belk.com, the US Southern department store) search, category, deals, categories, "
        "product, variant, store_availability, stores, store and reviews endpoints; US only, "
        "prices in USD, exact store units, 2 credits per call (product and variant up to 4, "
        "store_availability 1 plus 2 per looked-up variant)."
    ),
    "abercrombie": (
        "Abercrombie",
        "Abercrombie & Fitch Co. (abercrombie.com: Abercrombie & Fitch, abercrombie kids, YPB; "
        "hollisterco.com: Hollister, Gilly Hicks; chosen with brand) search, product, "
        "store_stock, stores, store, category, categories, promotions, reviews and suggestions "
        "endpoints; 16 storefronts in local currency, exact store units, 1 credit each (reviews "
        "without a url 2)."
    ),
    "llbean": (
        "Llbean",
        "L.L.Bean (llbean.com, the US outdoor apparel and gear retailer) search, category, "
        "categories, product, store_stock, stores, reviews, review_summary, delivery_estimate, "
        "suggestions and deals endpoints; market us, ca (CAD) or intl (12 countries, local "
        "currency) for the catalog, US for stores and reviews, 1 credit each."
    ),
    "sweetwater": (
        "Sweetwater",
        "Sweetwater (sweetwater.com, the US music instrument and pro audio retailer) search, "
        "category, product, serial_units, reviews and deals endpoints; US only, prices in USD, 1 "
        "credit each."
    ),
    "bedbathbeyond": (
        "Bedbathbeyond",
        "Bed Bath & Beyond (bedbathandbeyond.com, the US online home goods store) search, "
        "category, categories, product, delivery_estimate, reviews, questions, stores and deals "
        "endpoints; US only, prices in USD, exact online stock (no store stock), 1 credit each, "
        "2 for search, category and deal lists."
    ),
    "kabum": (
        "Kabum",
        "KaBuM! (kabum.com.br, the Brazilian computer and electronics retailer) search, "
        "category, categories, product, shipping, reviews and offers endpoints; Brazil only, "
        "prices in BRL (card and Pix price), shipping by CEP, 1 credit each."
    ),
    "magalu": (
        "Magalu",
        "Magazine Luiza (magazineluiza.com.br, Magalu, the Brazilian retailer and marketplace) "
        "search, category, deals, product, reviews, suggestions, stores and store endpoints; "
        "Brazil only, prices in BRL (Pix price, coupons, deal end times), 2 credits each."
    ),
    "casasbahia": (
        "Casasbahia",
        "Casas Bahia (casasbahia.com.br, with Extra and Ponto; chosen with site) search, "
        "category, product and categories endpoints; Brazil only, prices in BRL on product "
        "(every seller, Pix and installments; list items carry no prices), 2 credits each."
    ),
    "buscape": (
        "Buscape",
        "Buscape and Zoom (buscape.com.br, zoom.com.br, Brazil's price comparison sites; chosen "
        "with site) search, category, categories, product, offers, price_history, lowest_price, "
        "deals, deal_landing, store, suggestions and shipping endpoints; Brazil only, prices in "
        "BRL, 1 credit each."
    ),
    "rdsaude": (
        "Rdsaude",
        "Drogasil and Droga Raia (drogasil.com.br, drogaraia.com.br, the pharmacy chains of RD "
        "Saude; chosen with site) search, category, categories, product, prices, "
        "store_availability, stores, stores_search, reviews, deals and suggestions endpoints; "
        "Brazil only, prices in BRL, store pickup yes or no, 1 credit each."
    ),
    "reclameaqui": (
        "Reclameaqui",
        "Reclame Aqui (reclameaqui.com.br, Brazil's consumer complaint and company reputation "
        "site) company_search, company, complaints, complaint, complaint_search, rankings, "
        "segments and segment_ranking endpoints; Brazil, Portuguese text as published, consumer "
        "names removed, 1 credit each (complaints by shortname 2)."
    ),
    "leroymerlin": (
        "Leroymerlin",
        "Leroy Merlin (the home improvement retailer; country br, it, es, pt, pl, ro or fr) "
        "search, category, product, store_stock, stores, store, reviews, shipping, cep, regions, "
        "categories, suggestions and offers endpoints; local currency, Brazil priced per region "
        "with store stock, billed on actual cost per market (1 credit in Brazil, Italy and "
        "Romania, 2 in Spain, Portugal and Poland, 5 in France)."
    ),
    "natura": (
        "Natura",
        "Natura (the Brazilian beauty brand of Natura &Co; country br, ar, cl, co, mx or pe) "
        "search, category, categories, product, suggestions, stores and deals endpoints; local "
        "currency per market, stores Brazil only, 1 credit each."
    ),
    "boticario": (
        "Boticario",
        "O Boticario and Eudora (boticario.com.br, eudora.com.br, the beauty brands of Grupo "
        "Boticario; chosen with brand) search, category, categories, product, prices, reviews, "
        "stores, pickup, deals, promotions and suggestions endpoints; Brazil only, prices in BRL "
        "(card and Pix price), 1 credit each, 2 when a page needs a second route, prices 1 per 5 "
        "SKUs."
    ),
    "centauro": (
        "Centauro",
        "Centauro (centauro.com.br, the sporting-goods retailer of Grupo SBF) search, category, "
        "deals, product, freight, stores and suggestions endpoints; Brazil only, prices in BRL, "
        "delivery and store pickup by CEP, 1 credit each."
    ),
    "enjoei": (
        "Enjoei",
        "Enjoei (enjoei.com.br, Brazil's second-hand fashion marketplace) search, category, "
        "categories, product, shop, shop listings, shop sold, shop reviews and suggestions "
        "endpoints; Brazil only, prices in BRL, sellers by @handle only, 1 credit each."
    ),
    "atacadao": (
        "Atacadao",
        "Atacadao (atacadao.com.br, the Brazilian cash-and-carry wholesale chain of Grupo "
        "Carrefour Brasil) search, category, product, stores near, stores, store, flyers, "
        "facets, suggestions and categories endpoints; Brazil only, prices in BRL at the store "
        "you choose with quantity tiers, 1 credit each."
    ),
    "carrefourbr": (
        "Carrefourbr",
        "Carrefour Brasil (carrefour.com.br: Mercado grocery + the www marketplace; chosen with "
        "site) search, category, collection, product, delivery, stores, suggestions, coupons and "
        "categories endpoints; Brazil only, prices in BRL, regional grocery prices by CEP or "
        "store, 1 credit each."
    ),
    "terabyte": (
        "Terabyte",
        "Terabyteshop (terabyteshop.com.br, Brazil's PC-parts store) search, product, reviews, "
        "category, brand, deals, coupons, trending searches and PC builder endpoints; Brazil only, "
        "prices in BRL with the Pix price, 1 credit each."
    ),
    "cobasi": (
        "Cobasi",
        "Cobasi (cobasi.com.br, the Brazilian pet store of Grupo Petz Cobasi) search, category, "
        "brand, deals, product, reviews, questions, availability, suggestions, stores and store "
        "endpoints; Brazil only, prices in BRL, pickup and delivery flags by CEP, 1 credit each."
    ),
    "netshoes": (
        "Netshoes",
        "Netshoes (netshoes.com.br, Brazil's sporting-goods store, part of Magalu) search, list, "
        "product, offers, inventory, shipping, reviews, questions, daily deal, seller and popular "
        "searches endpoints; Brazil only, prices in BRL with every seller's offer per size, "
        "1 credit each."
    ),
    "estantevirtual": (
        "Estantevirtual",
        "Estante Virtual (estantevirtual.com.br, Brazil's used and new book marketplace, part of "
        "Magalu) search, isbn, book, copies, copy, shipping, seller, seller books, seller reviews, "
        "sellers, category and list endpoints; Brazil only, prices in BRL, 1 credit each (copies "
        "with sellers ceil((1 + copies) / 5))."
    ),
    "cea": (
        "Cea",
        "C&A Brasil (cea.com.br, the Brazilian arm of the C&A fashion chain) search, category, "
        "brand, deals, facets, suggestions, categories, product, shipping, stores and reviews "
        "endpoints; Brazil only, prices in BRL per size, delivery quote and pickup points by "
        "CEP, 1 credit each."
    ),
    "renner": (
        "Renner",
        "Lojas Renner (lojasrenner.com.br, the Brazilian fashion retailer) search, category, "
        "deals, product, sku price, stores and reviews endpoints; Brazil only, prices in BRL "
        "with the store card and other card plans, stock levels on listings, 1 credit each."
    ),
    "pichau": (
        "Pichau",
        "Pichau (pichau.com.br, Brazil's PC-parts store) search, category, brand, deals, "
        "product, product live, reviews, installments, coupons, categories and suggestions "
        "endpoints; Brazil only, prices in BRL with the Pix price, 1 credit each."
    ),
    "dafiti": (
        "Dafiti",
        "Dafiti (dafiti.com.br, the Brazilian fashion marketplace) search, category, brand, "
        "deals, product, sizes and reviews endpoints; Brazil only, prices in BRL, units per "
        "size, 1 credit each."
    ),
    "riachuelo": (
        "Riachuelo",
        "Riachuelo (riachuelo.com.br, the Brazilian fashion retailer) search, category, deals "
        "and product endpoints; Brazil only, prices in BRL, sold-out flags and units per size "
        "on listings, 1 credit each."
    ),
    "petz": (
        "Petz",
        "Petz (petz.com.br, the Brazilian pet store of Grupo Petz Cobasi) search, category, "
        "brand, deals, product, stores and store endpoints; Brazil only, prices in BRL with the "
        "Assinatura Petz subscription price and the Clubz member price, 1 credit each."
    ),
    "globalindustrial": (
        "Globalindustrial",
        "Global Industrial (globalindustrial.com, the US industrial-equipment and MRO supplier; "
        "Global Industrial Canada at globalindustrial.ca) search, category, brand, product and "
        "clearance endpoints; market us (USD) or ca (CAD), pack price, per-piece unit price and "
        "quantity breaks, 1 credit each."
    ),
    "msc": (
        "Msc",
        "MSC Industrial Supply (mscdirect.com, the US metalworking and MRO distributor) search, "
        "category, product, clearance and locations endpoints; United States, prices in USD with "
        "the per-quantity price, unit price, minimum and order multiple, 5 credits each."
    ),
    "zoro": (
        "Zoro",
        "Zoro (zoro.com, the US online industrial and business supply store, part of Grainger) "
        "search, category, brand, product, availability and reviews endpoints; United States, "
        "prices in USD with the unit price and the order-multiple price, 1 credit each."
    ),
    "bstock": (
        "Bstock",
        "B-Stock (bstock.com, the liquidation marketplace where retailers sell returns and "
        "overstock) search, lot, storefronts and filters endpoints; open listings with auction "
        "state, current bid, retail value and the public manifest preview, 1 credit each."
    ),
    "mcmaster": (
        "Mcmaster",
        "McMaster-Carr (mcmaster.com, the US industrial-supply catalog) product, search and "
        "categories endpoints; United States, prices in USD with the pack price and the "
        "per-piece price labelled, 1 credit each."
    ),
    "sallybeauty": (
        "Sallybeauty",
        "Sally Beauty (sallybeauty.com, the US and Canadian beauty supply chain) and CosmoProf "
        "(its professional beauty distributor), chosen by site: search, category, clearance, "
        "product, stores, store stock, suggestions, brands and reviews endpoints, 1 credit each."
    ),
    "liquidation": (
        "Liquidation",
        "Liquidation.com (liquidation.com, the US online liquidation auction site of Liquidity "
        "Services) search, lot, manifest and closed endpoints; USD and CAD, no bidder names, 1 "
        "credit each."
    ),
    "ferguson": (
        "Ferguson",
        "Ferguson (ferguson.com, the US plumbing, HVAC and waterworks distributor) search, "
        "category and product endpoints; US only, prices in USD on the product endpoint (search "
        "and category results carry none). Search and category 2 credits, product 4 (2 when the "
        "page names no price)."
    ),
    "supplyhouse": (
        "Supplyhouse",
        "SupplyHouse.com (supplyhouse.com, the US online plumbing, HVAC and electrical supply "
        "store) search, category, brand, product, reviews, questions and categories endpoints; "
        "United States, prices in USD with the unit price and the box price labelled, 1 credit "
        "each."
    ),
    "digikey": (
        "Digikey",
        "DigiKey (digikey.com, the electronic component distributor) search, product and "
        "categories endpoints; us (USD), ca (CAD, product and categories) and de (EUR, German "
        "labels, prices without VAT); price breaks per packaging and one global stock number. 2 "
        "credits per call; a product looked up by DigiKey part number is held at 4."
    ),
    "mouser": (
        "Mouser",
        "Mouser Electronics (mouser.com, the electronic component distributor) search, product, "
        "categories and manufacturer endpoints; us (USD) and uk (GBP); price breaks per packaging, "
        "stock, on-order quantities and factory lead time. 2 credits each."
    ),
    "rscomponents": (
        "Rscomponents",
        "RS Components (rs-online.com, RS Group's electronic and industrial component "
        "distributor) search, product, category and brand endpoints; uk (GBP), de (EUR) and au "
        "(AUD), stock per market, unit and pack prices with the VAT-inclusive figure. RS Americas "
        "(us.rs-online.com) is not covered. 2 credits each."
    ),
    "meijer": (
        "Meijer",
        "Meijer (meijer.com, the Midwest grocery and general-merchandise chain; US only, USD) "
        "search, product, category, categories, deals, stores, store, weekly ad, mPerks coupons "
        "and reviews endpoints; prices, stock and aisles at the store you choose. 1 credit each."
    ),
    "aliexpress": (
        "AliExpress",
        "AliExpress search, category, reviews, product, seller and seller catalogue endpoints; "
        "prices, units sold, delivery estimates, SKU variants and translated reviews. "
        "1 credit each."
    ),
    "metro": (
        "Metro",
        "METRO / Makro (METRO AG's cash-and-carry wholesale online shops across Europe; 19 "
        "markets, pick one with country) search, product, category, categories, deals, stores, "
        "store and recommendations endpoints; net and gross prices with VAT, quantity tiers, "
        "promotions and deposits per store in 10 markets plus France non-food, catalog data in "
        "the other 8. 1 credit each."
    ),
    "ankorstore": (
        "Ankorstore",
        "Ankorstore (ankorstore.com, the European wholesale marketplace where independent shops "
        "buy from brands) search, product, brand, categories and category endpoints; the public "
        "view: retail price (MSRP), margin band, pack multiple, stock flag and brand terms. "
        "Wholesale prices are not returned. search and category 5 credits, the rest 1."
    ),
    "veepee": (
        "Veepee",
        "Veepee marketplace (veepee.fr's public marketplace catalogue; France only, EUR) "
        "categories, category, product and brand endpoints; prices with the 30-day low or "
        "comparison price, variants, seller and delivery terms. Flash sales and keyword search "
        "are members-only and not covered. 1 credit each."
    ),
    "alibaba": (
        "Alibaba",
        "Alibaba.com (the global B2B marketplace where buyers source from manufacturers and "
        "wholesale suppliers) search, product, suppliers, supplier, supplier_products, category "
        "and suggestions endpoints; quantity price tiers, MOQ, lead time per quantity band, "
        "sample price, variants with stock, ships-from and supplier business metrics, in 16 "
        "display languages and 10 currencies. 1 credit each."
    ),
    "alibaba1688": (
        "Alibaba1688",
        "1688.com (Alibaba's China domestic wholesale marketplace, where factories sell in bulk "
        "in CNY) search, product and product_reviews endpoints; price breaks by quantity, MOQ, "
        "SKU table with stock and the supplier's business card. Path /api/v1/1688/. 1 credit "
        "each."
    ),
    "mercato": (
        "Mercato",
        "Mercato (the US online marketplace for independent grocers, butchers, bakeries and "
        "specialty food shops) search, stores, store, store_products, deals, product, "
        "product_global, categories, store_reviews, store_info and delivery_slots endpoints; "
        "prices set per store, deals, delivery and pickup windows by ZIP. US only, USD. 1 "
        "credit each."
    ),
    "coles": (
        "Coles",
        "Coles (coles.com.au, one of Australia's two largest supermarket chains) search, product, "
        "category, categories, specials, brand, store and stores endpoints; prices, was prices "
        "and specials as shown by Coles at the store you choose (store_id, default 7674), stock "
        "units and aisle per store, half price and multibuy specials. Australia only, AUD. 1 "
        "credit each."
    ),
    "woolworths": (
        "Woolworths",
        "Woolworths Australia (woolworths.com.au, Australia's largest supermarket chain) search, "
        "product, categories, category, specials, suggestions, stores, store, store_stock and "
        "reviews endpoints; the national online price with was prices and promotion tags as "
        "shown by Woolworths, Health Star Rating, Australian-ingredients share, in stock yes or "
        "no at the 5 nearest stores. Australia only, AUD. 1 credit; category and specials 2, "
        "store_stock 2 or 3."
    ),
    "bunnings": (
        "Bunnings",
        "Bunnings (Australia and New Zealand's largest home improvement and hardware chain) "
        "search, product, stock, category, categories, brand, specials, store, stores, reviews "
        "and suggestions endpoints; prices by the store's pricing region, exact stock units per "
        "store with aisle and bay, promotion labels verbatim. country au (AUD) or nz (NZD). 1 "
        "credit; stock 1 per store."
    ),
    "tesco": (
        "Tesco",
        "Tesco (the UK's largest supermarket; tesco.com and tesco.ie) search, product, category, "
        "categories, offers, offer and stores endpoints; the national online price, Clubcard "
        "Prices with their dates as shown by Tesco, offer texts and the 10 most recent reviews "
        "on product. country gb (GBP, 2 credits) or ie (EUR, 1 credit)."
    ),
    "sainsburys": (
        "Sainsburys",
        "Sainsbury's (one of the UK's largest supermarket chains) search, product, reviews, "
        "categories, category, offers, stores, store and trending endpoints; the national online "
        "price with the Nectar Price and its dates as shown by Sainsbury's, multibuy offers, "
        "stores near a latitude and longitude. UK, GBP. 1 credit each."
    ),
    "asda": (
        "Asda",
        "Asda (one of the UK's largest supermarket chains) search, product, category, "
        "categories, offers, stores, store and fuel_prices endpoints; the national online price "
        "with Rollback, was prices, multibuys and Asda Rewards values as shown by Asda, and "
        "petrol and diesel prices per Asda filling station near a postcode. GBP. 1 credit each."
    ),
    "marktplaats": (
        "Marktplaats",
        "Marktplaats (the Netherlands' largest classifieds marketplace) plus its Belgian sites "
        "2dehands and 2ememain: search, browse, listing, seller, seller_listings, categories, "
        "suggestions and price_guide endpoints; asking prices in EUR, paid placements flagged, "
        "no private seller names or contact details. 1 credit (seller_listings page 2 and later "
        "up to 2)."
    ),
    "cdiscount": (
        "Cdiscount",
        "Cdiscount (cdiscount.com, the French store and marketplace) search, product, offers, "
        "category and seller endpoints; prices in EUR with the strike price and its label as shown "
        "by Cdiscount (Prix de comparaison, Prix le + bas sur 30j), marketplace offers with their "
        "sellers, a seller's shop with its legal details (a sole trader's legal form only). Search "
        "is in the site's own order. France, EUR. 2 credits; offers 5."
    ),
    "otto": (
        "Otto",
        "OTTO (otto.de, Germany) search, filters, category, categories, deals, product, reviews, "
        "suggestions and seller endpoints; prices in EUR with the UVP and reductions as shown by "
        "OTTO, OTTO's own sorts and facets, campaign deals and marketplace seller details. "
        "Germany, EUR. 1 credit; product 2."
    ),
    "mediamarkt": (
        "MediaMarkt",
        "MediaMarkt and Saturn (and MediaWorld in Italy) search, category, categories, product, "
        "deals, brand, stores and store endpoints across 10 countries (de, at, nl, be, ch, it, es, "
        "pl, hu, tr; site mediamarkt or saturn); local prices with the strike price as shown by "
        "the retailer, store addresses and hours. No store stock and no search suggestions. 1 "
        "credit; Spain 2."
    ),
    "fnac": (
        "Fnac",
        "Fnac (fnac.com, fnac.be in French and Dutch, fnac.pt, fnac.es, fnac.ch) search, category, "
        "categories, deals, product, offers, reviews, store_stock and stores endpoints; prices "
        "with the strike price as shown by Fnac, marketplace offers (used-offer seller names "
        "withheld), store stock near a point or postcode. EUR; CHF on fnac.ch. 1 credit; reviews "
        "2."
    ),
    "darty": (
        "Darty",
        "Darty (darty.com, France) search, category, categories, deals, product, offers, reviews, "
        "store_stock, store, stores and suggestions endpoints; prices with the strike price and "
        "its label as shown by Darty, marketplace offers, reviews after purchase or long term, "
        "click and collect availability near a French postcode. France, EUR. 1 credit; offers 2."
    ),
    "currys": (
        "Currys",
        "Currys (currys.co.uk, GBP, and currys.ie, EUR) search, category, product, reviews, "
        "stores, suggestions and categories endpoints; prices with was and save texts verbatim "
        "with the date window Currys shows, stores near a latitude and longitude. No delivery or "
        "store stock. country gb or ie. 1 credit; search 2."
    ),
    "pccomponentes": (
        "PcComponentes",
        "PcComponentes (pccomponentes.com and its pt, fr, it, de and be storefronts) search, "
        "product, reviews, categories, category, brand, deals and seller endpoints; prices in EUR "
        "with the strike price and the site's own 30, 60 and 90-day lows as shown, marketplace "
        "offers and Spain store stock on product. Deals on es only. 1 credit each."
    ),
    "albertheijn": (
        "AlbertHeijn",
        "Albert Heijn (ah.nl, the Netherlands, and ah.be, Belgium) search, product, bonus, "
        "bonus_group, categories, category, stores and store endpoints; prices in EUR with Bonus "
        "prices as shown by Albert Heijn (this week and next week), the Gall & Gall card price as "
        "member_price, stores by city. country nl or be. 1 credit each."
    ),
    "jumbo": (
        "Jumbo",
        "Jumbo Supermarkten (jumbo.com, the Dutch supermarket chain) search, product, offers, "
        "offer, categories, category, stores and store endpoints; prices in EUR with offers as "
        "shown by Jumbo, stores by city. The Netherlands, EUR. 1 credit each."
    ),
    "jbhifi": (
        "JbHifi",
        "JB Hi-Fi (jbhifi.com.au, AUD, and jbhifi.co.nz, NZD) search, product, store_stock, "
        "stores, category, brand, deals, categories, catalogues, suggestions and reviews "
        "endpoints; prices with the was price only when JB Hi-Fi shows one, in stock and on "
        "display flags per store (no unit counts). SKUs and store ids differ per market. 1 "
        "credit; store_stock by postcode and reviews by sku 2."
    ),
    "elcorteingles": (
        "ElCorteIngles",
        "El Corte Ingles (elcorteingles.es, Spain, and elcorteingles.pt, Portugal) search, "
        "product, store_stock, stores, categories, category, brand, deals, suggestions and reviews "
        "endpoints; prices in EUR with the PVPR (the supplier's recommended retail price) as "
        "shown, in stock and pickup flags per store (no unit counts), reviews on es only. 1 credit "
        "each."
    ),
    "bigw": (
        "BigW",
        "Big W (bigw.com.au, the Australian discount department store chain) search, suggestions, "
        "product, prices, category, categories, brand, deals, stores and store_stock endpoints; "
        "prices by state with the was price and was date as shown by Big W, prices for up to 150 "
        "codes in one call, deal listings (clearance, price drop, lowest in 7 or 14 days, new, "
        "special), in, low or out of stock per store (no unit counts). Australia, AUD. 1 credit; "
        "product 2, store_stock 2 or 3."
    ),
    "goat": (
        "Goat",
        "GOAT (goat.com, the sneaker and apparel marketplace; one global catalogue, product text in "
        "English) search, product, prices, sales, brands, categories, related and countries "
        "endpoints; size prices per size, shoe condition and box condition (lowest ask, "
        "instant-ship lowest, last sale and stock status) as shown by GOAT in the market currency "
        "chosen by country and currency (14 currencies); recent sales in US dollars in every "
        "market, with no buyer data. 1 credit; product 2, countries 0."
    ),
    "stockx": (
        "StockX",
        "StockX (stockx.com, the resale marketplace for sneakers, apparel, collectibles, trading "
        "cards and electronics; US market, US dollars) search, product, market, category, brand "
        "and filters endpoints; lowest ask, highest bid, last sale, ask counts per shipping speed, "
        "the price with StockX's processing fee and the annual, 90-day and 72-hour figures per "
        "size, as shown by StockX; no seller or buyer data. 2 credits; market 4 with url_key "
        "alone (+2 when the size ladder runs onto a second page)."
    ),
    "ssense": (
        "Ssense",
        "SSENSE (ssense.com, luxury and designer fashion; 36 storefront countries, each with the "
        "currency SSENSE shows for it, and language where a country has two) search, product, "
        "designer, category, sale, designers and categories endpoints; price, sale price, "
        "price_source and final_sale as shown by SSENSE, stock per size (exact units where the "
        "page shows them), garment measurements, designers and the category tree with product "
        "counts. 1 credit each."
    ),
    "vestiaire": (
        "Vestiaire",
        "Vestiaire Collective (vestiairecollective.com, the pre-owned luxury fashion marketplace; "
        "buyer country, currency and language chosen per call) search, sold, product, seller, "
        "seller_listings, brands, brand, categories, category and suggestions endpoints; prices "
        "as shown by Vestiaire Collective, original_price as the seller's own earlier price, "
        "sold listings as a partial record, public seller profiles (no name, username or picture "
        "for private sellers), the designer directory and the category tree. 1 credit each; "
        "category by path 2."
    ),
    "ebid": (
        "Ebid",
        "eBid (ebid.net, the online auction and fixed-price marketplace; 23 country sites and the "
        "eu hub, chosen per call) search, completed, listing, categories, seller, seller_feedback, "
        "seller_listings, store, stores and home endpoints; values as shown by eBid, prices in the "
        "seller's currency with eBid's own estimate in the site currency, ended listings (ended is "
        "not sold), one listing with its bid times and amounts and the sale outcome as shown (never "
        "a bidder or buyer name), public member profiles and feedback, stores and the category "
        "tree with live listing counts. 1 credit each."
    ),
    "bonanza": (
        "Bonanza",
        "Bonanza (bonanza.com, the US fixed-price marketplace; no auctions; prices in USD) search, "
        "sold, filters, listing, categories, category, booth, seller_feedback, suggestions and deals "
        "endpoints; values as shown by Bonanza, with an optional display currency converted by "
        "Bonanza at its own stated rate, listings sold within the last year (no sale dates), one "
        "listing with the price the seller states on eBay labelled as the seller's, seller booths, "
        "feedback without buyer names, search suggestions and coupons. 1 credit each; listing with "
        "include_description and booth with include_profile 2."
    ),
    "discogs": (
        "Discogs",
        "Discogs (discogs.com, the music database and record marketplace; one global site; visitor "
        "figures in USD) search, release, master, release_listings, listing, marketplace_search, "
        "artist, label, seller and seller_feedback endpoints; values as shown by Discogs, with a "
        "release's Statistics box (last sold date, lowest / median / highest sold) as shown by "
        "Discogs, the first 40 versions of a master, the first 25 of an artist's or label's "
        "discography, the first 25 marketplace search listings, offers in the seller's own currency "
        "with Discogs' USD conversion, seller storefronts and feedback without buyer names. 1 credit "
        "each."
    ),
    "whatnot": (
        "Whatnot",
        "Whatnot (whatnot.com, the live-shopping marketplace; live auction shows and buy it now) search, "
        "listing, shows, category_shows, show, categories, seller, seller_shop, seller_reviews and "
        "seller_search endpoints; values as shown by Whatnot, with prices in the listing's own currency, "
        "the first page of every list only (Whatnot has no page parameter), search and listing as a "
        "visitor in us, gb, ca, de, au, fr, nl or at, display name and bio for business sellers only, and "
        "seller reviews without reviewer names. 1 credit each; search and listing in a market other than "
        "us 2."
    ),
    "grailed": (
        "Grailed",
        "Grailed (grailed.com, the menswear and womenswear resale marketplace for designer, streetwear and "
        "vintage clothing) search, listing, similar, seller_sales, seller, seller_listings, designer, "
        "category, designers and categories endpoints; values as shown by Grailed in US dollars (one global "
        "storefront), sold prices on listings and a seller's rated sales as shown by Grailed, sellers by id "
        "and username with their public stats, and never who left a rating. 1 credit each; search pages "
        "6-25 2 to 5 by page band, seller_listings by seller_id 2."
    ),
    "curtsy": (
        "Curtsy",
        "Curtsy (curtsyapp.com, the US women's clothing resale app; US listings in USD) search, product, "
        "similar, brand, category, collection, closet, seller_reviews, brands, categories, suggestions and "
        "trending endpoints; prices as shown by Curtsy, price_with_fees the price with Curtsy's buyer fee as "
        "shown by Curtsy, listings for sale only (no sold prices), sellers by id with their public closet "
        "stats only, and never who wrote a review or a comment. 1 credit each; product with "
        "include_comments 2."
    ),
    "reverb": (
        "Reverb",
        "Reverb (reverb.com, the music gear marketplace for guitars, pedals, synths and pro audio; new, used "
        "and vintage) search, listing, product, product_listings, price_guide_search, price_guide, "
        "price_guide_transactions, price_guide_history, shop, shop_listings, seller_feedback, "
        "product_reviews, suggestions, brands and categories endpoints; prices in the buyer currency for a "
        "shipping region as shown by Reverb, Price Guide values as Reverb's estimated value as shown by "
        "Reverb, private shops by shop id and storefront slug only, and never who left feedback or a review. "
        "1 credit each; listing 2 (1 sold or ended), shop and seller_feedback 2, product_reviews by slug "
        "or url 2."
    ),
    "shopify": (
        "Shopify",
        "Any store built on Shopify, read by its domain: store, products, product, collections, "
        "collection_products, search, suggestions and recommendations endpoints; prices and "
        "compare-at prices as shown by the store, in the currency the store answered in for "
        "`country`, availability true or false only (no stock counts). Not affiliated with "
        "Shopify. 1 credit each."
    ),
    "hottopic": (
        "Hottopic",
        "Hot Topic and BoxLunch (one company; brand = hottopic, the default, or boxlunch on every "
        "endpoint): search, category, categories, product, suggestions, stores, store_stock and "
        "reviews endpoints; US store, prices in USD as shown by Hot Topic / BoxLunch, promotions "
        "as the site's own text, store availability without unit counts, ids per brand. "
        "1 credit each."
    ),
    "spencers": (
        "Spencers",
        "Spencer's and Spirit Halloween (one company; brand = spencers, the default, or "
        "spirithalloween on every endpoint): search, category, categories, product, suggestions, "
        "stores, store_stock and reviews endpoints; US store, prices in USD as shown by Spencer's "
        "/ Spirit Halloween, promotions as the site's own text, exact units per variant at one "
        "store, ids per brand. Spirit Halloween stores are seasonal. 1 credit each."
    ),
    "partycity": (
        "Partycity",
        "Party City (partycity.com, an online store, US only, USD, with pickup at franchise stores "
        "and Party City at Staples locations): search, suggestions, product, collections, "
        "collection_products, pickup, stores, reviews and deals endpoints; prices and "
        "compare_at_price as shown by Party City, online availability without unit counts, "
        "franchise store pickup without unit counts or store prices. 1 credit each."
    ),
    "fivebelow": (
        "Fivebelow",
        "Five Below (fivebelow.com, US only, USD): search, category, categories, product, "
        "store_stock, stores, store and suggestions endpoints; prices as shown by Five Below "
        "(national, no store price), exact units per SKU at one store and at the online ship "
        "center via stores -> store -> store_stock. 1 credit each."
    ),
    "familydollar": (
        "Familydollar",
        "Family Dollar (familydollar.com, the US variety store chain, US only, USD): search, "
        "category, categories, product, online_stock, store_stock, stores, store, reviews, "
        "coupons and weekly_ad endpoints; online prices as shown by Family Dollar (one national "
        "list), exact units on hand at one store via stores -> store_stock, and a store's "
        "regional weekly ad. 1 credit each."
    ),
    "officedepot": (
        "Officedepot",
        "Office Depot and OfficeMax (officedepot.com, the US office supply retailer; officemax.com "
        "is the same site, US only, USD): search, category, product, reviews, suggestions and "
        "store endpoints; online prices as shown by Office Depot to a visitor who is not signed "
        "in, the site's own refinements (brand, On Sale, Clearance, Pickup & Save), one item with "
        "bulk and subscription prices, the newest reviews, and one store by store number. 1 "
        "credit each."
    ),
    "quill": (
        "Quill",
        "Quill (quill.com, the US online office supply retailer; US only, USD, online only): "
        "search, category, deals, product, reviews and suggestions endpoints; online prices, "
        "was prices and percent-off text as shown by Quill to a visitor who is not signed in, "
        "the site's own sorts and refinements, the first page of Hot Deals, one item with "
        "quantity price tiers, subscribe + save and specifications, and its reviews 10 a page. "
        "1 credit each."
    ),
    "tjmaxx": (
        "Tjmaxx",
        "T.J. Maxx (tjmaxx.tjx.com, the US off-price retailer's online store; US only, USD, "
        "online assortment only): search, category, categories, product, reveal_brand, stores "
        "and store endpoints; online prices, original prices and the Compare At price as shown "
        "by T.J. Maxx, the site's own sorts and refinements, the exact units shown as available "
        "online per SKU, the brand behind a hidden-brand tile, and the store directory (US incl. "
        "Puerto Rico) with one store's hours, features and nearby stores. 1 credit each."
    ),    "albertsons": (
        "Albertsons",
        "Albertsons Companies grocery banners (Safeway, Vons, Pavilions, Albertsons, Jewel-Osco, "
        "ACME Markets, Shaw's, Star Market, Tom Thumb, Randalls, Carrs, Haggen; one banner per "
        "request via banner, default safeway; US only, USD): product, department, categories, "
        "stores, weekly_ad and suggestions endpoints; one product at the banner's default store "
        "with the Club Card, Member or Sale price as shown, unit prices, aisle, nutrition and "
        "the first page of reviews, one store's department carousels at that store's prices, "
        "departments, stores near a ZIP, the weekly ad and search-box suggestions. Keyword "
        "search, the deals listings and coupons are not offered. 1 credit each."
    ),
    "skatewarehouse": (
        "Skatewarehouse",
        "Skate Warehouse (skatewarehouse.com, the US online skate shop; US only, USD, online "
        "only): search, category, product, reviews, brands and categories endpoints; online "
        "prices and the struck-through MSRP as shown by Skate Warehouse, the site's own sorts "
        "and filters, each product's sizes and colors with price, GTIN and the stock text "
        "exactly as shown, the product's reviews (no reviewer names), the brands and the "
        "category menu. 1 credit each."
    ),
    "booksamillion": (
        "Booksamillion",
        "Books-A-Million (booksamillion.com, the US bookstore chain; US only, USD): search, deals, "
        "product, store_stock, stores, lists and reviews endpoints; prices as shown by "
        "Books-A-Million (online, in-store, Millionaire's Club and retail, with the site's own "
        "savings), the site's own sorts and filters, the bargain books, the copies on hand at its "
        "stores near a ZIP, store details, its curated lists and a product's reviews (no reviewer "
        "names). 1 credit each."
    ),
    "disneystore": (
        "Disneystore",
        "Disney Store (disneystore.com, the US store; US only, USD): search, listing, product, "
        "availability, suggestions, reviews and categories endpoints; prices and was prices as "
        "shown by Disney Store, the site's own sorts and filters, listing pages (categories, "
        "brands, characters, sale), every size and color of a product, price and stock flags of "
        "a variant (no unit counts), the search box's suggestions, a product's newest reviews (up "
        "to 8, no reviewer names) and the site menu. 1 credit each."
    ),
    "buildabear": (
        "Buildabear",
        "Build-A-Bear Workshop (buildabear.com, the US store; USD): search, listing, product, "
        "stores, store_availability, suggestions and categories endpoints; prices and was prices "
        "as shown by Build-A-Bear, the site's own sorts, filters and price bands, listing pages "
        "(categories, characters, collections, sale), one product with availability, pickup "
        "flags, promotions and the parts of a gift set, workshops near a ZIP or a point with "
        "hours as the site lists them, which nearby workshops have a product (yes or no, no unit "
        "counts), the search box's suggestions and the site menu. 1 credit each."
    ),
    "hallmark": (
        "Hallmark",
        "Hallmark (hallmark.com, the US store; USD): search, listing, product, stores, "
        "store_availability, reviews, suggestions and categories endpoints; prices, was prices "
        "and the site's own discount percent as shown by Hallmark, the site's own sorts, filters "
        "with counts and price bands, listing pages (categories, collections, sale, pre-order), "
        "the site's own online unit counts, one product with availability, delivery estimate and "
        "specs, Hallmark stores near a ZIP or a point with business phones, hours and pickup "
        "flags, one product's status at nearby stores (no unit counts), reviews (4 a page, no "
        "reviewer names), the search box's suggestions and the site menu. 1 credit each."
    ),
    "entertainmentearth": (
        "Entertainmentearth",
        "Entertainment Earth (entertainmentearth.com, the US store; USD): search, listing, "
        "product, categories, deals, drop_zone and suggestions endpoints; prices and was prices "
        "as shown by Entertainment Earth, the site's own stock words and pre-order arrival month "
        "as shown, the site's seven sorts, filters with counts sent back as plain text, listing "
        "pages (themes, product types, companies, characters, collections, shops), one product "
        "with UPC, company, theme, character, studio, package size and related items, the A-Z "
        "category pages with counts, the deals page and the Not Mint listing, the Drop Zone "
        "launch calendar and the search box's suggestions. 1 credit each."
    ),
    "journeys": (
        "Journeys",
        "Journeys and Journeys Kidz (journeys.com, the US store; USD): search, category, brand, "
        "product, store_stock, stores, store, suggestions and reviews endpoints; prices and list "
        "prices as shown by Journeys, the site's own on_sale flag, quantity and times_bought "
        "figures as given, the site's five sorts, 48 items a page, filters with counts sent back "
        "as plain text, one product with every size's SKU, UPC and the site's own unit figures, "
        "the exact units of one size at the stores near a US ZIP code, the store directory by "
        "state, one store's hours, the search box's suggestions and the review rollup with the "
        "5 newest reviews. 1 credit each."
    ),
    "pacsun": (
        "Pacsun",
        "PacSun (pacsun.com, the US store; USD): search, category, brand, sale, product, "
        "store_stock, stores, store and suggestions endpoints; prices, list prices, promotion "
        "lines and badges as shown by PacSun, the site's own on_sale flag and like counts, the "
        "site's five sorts, up to 48 items a page, filters with counts sent back as plain text, "
        "one product with every color and size with its variant id and stock words, the "
        "site's own pickup status of one size at the stores near a US ZIP code (a status, "
        "never a count), the store finder near a ZIP code or a point, one store's hours and the "
        "search box's suggestions. 1 credit each."
    ),
    "rackroomshoes": (
        "Rackroomshoes",
        "Rack Room Shoes (rackroomshoes.com, one US store shared with Off Broadway Shoe "
        "Warehouse; USD): search, category, sale, brand, product, stores, store_stock and "
        "reviews endpoints; prices and compare prices as shown by Rack Room Shoes, the site's "
        "seven sorts, 30 or 90 items a page, filters with counts sent back as plain text, one "
        "product with every size's 12-digit variant code, UPC and the site's own pickup and "
        "ship flags, the store finder near a ZIP code or a point with each store's banner, the "
        "site's own stock figure of one size at one store or at the nearest stores to a ZIP "
        "code, and the review rollup with the 10 newest reviews. 1 credit each; store_stock "
        "by ZIP ceil((N + 1) / 5) for N stores."
    ),
    "scheels": (
        "Scheels",
        "Scheels (scheels.com, one US store; USD): search, category, brand, product, "
        "store_stock, stores, reviews and suggestions endpoints; prices and regular prices as "
        "shown by Scheels, the first 24 items of a grid in the site's four sorts with its On Sale "
        "refinement, one product with every variant's SKU, UPC, price and the site's exact online "
        "units, the site's exact units of each variant at each Scheels store, the store list by "
        "state or nearest a ZIP code, the review rollup with up to 63 reviews, and the search "
        "box's suggestions. 1 credit each."
    ),
    "farmandfleet": (
        "Farmandfleet",
        "Blain's Farm & Fleet (farmandfleet.com, one US store; USD; stores in WI, IL, IA and "
        "MI): search, category, deals, product, store_stock and stores endpoints; prices as "
        "shown by Blain's Farm & Fleet, 60 items a page in the site's six sorts with its own "
        "filters and counts, Today's Deals by the site's Current Offers, one item with its "
        "specifications, promotions, Blain's exact online units, variants and up to the 10 "
        "newest reviews, Blain's exact units and the aisle at one store, and the store list by "
        "state or nearest a ZIP code. 2 credits each."
    ),
    "tackledirect": (
        "Tackledirect",
        "TackleDirect (tackledirect.com, one US store; USD): search, product, product_group, "
        "reviews and suggestions endpoints; prices as shown by TackleDirect, 50 items a page in "
        "the site's seven sorts with its own filters and counts (the items on sale are a "
        "filter), one product with its SKU, UPC, price, Was price and stock flags (no unit "
        "counts), each model of a group page with its price and availability, the review "
        "rollup with the first 10 reviews (no reviewer names), and the search box's "
        "suggestions. 1 credit each."
    ),
    "adidas": (
        "Adidas",
        "adidas (adidas.com, the US store; USD): search, category, deals, product, availability, "
        "reviews, stores and store_stock endpoints; prices as shown by adidas, 48 items a page in "
        "the site's sorts with its own filters and counts, the site's Sale page, one article with "
        "its sizes, SKUs and GTINs, adidas' own online units per size (exact below 15, capped at "
        "15+ as the site shows it), a model's reviews (no reviewer names), the nearest adidas "
        "stores to a ZIP code or a point, and adidas' exact units of one size at one store. 2 "
        "credits each."
    ),
    "coach": (
        "Coach",
        "Coach (brand coach: coach.com, US; search, product and inventory also Canada in English "
        "or French and Australia) and Kate Spade Outlet (brand katespadeoutlet: "
        "katespadeoutlet.com, US): search, category, categories, product, inventory, store_stock, "
        "stores, reviews and suggestions endpoints; prices as shown by the brand's site, 16 items "
        "a search page and up to 48 a category page in the site's sorts with its own filters and "
        "counts, the store's navigation, one product with its colors, variants and UPCs, the "
        "site's exact online units per color and size, its exact units of one variant at the "
        "stores near a US ZIP code, the store finder, a style's reviews (no reviewer names) and "
        "the search box's suggestions. 1 credit per call with brand coach, 2 with brand "
        "katespadeoutlet."
    ),
    "crocs": (
        "Crocs",
        "Crocs (crocs.com and its storefronts in Canada in English or French, the UK, Germany, "
        "France, the Netherlands, Finland, the pan-European store, Japan, Korea, Australia and "
        "Singapore, each in its own currency and language): search, category and product "
        "endpoints; prices as shown by Crocs, 24 items a page in the site's sorts with its own "
        "filters and counts and a price range, US category pages, and one product with every "
        "color and size, its UPC and Crocs' own exact online units. 1 credit each."
    ),
    "onrunning": (
        "Onrunning",
        "On (on.com, the On running brand's own store): search, category, product and stores "
        "endpoints; prices as shown by On, the site's search box (top 6 products and suggested "
        "searches), US listings in the site's sorts with its own filters, one product color in the "
        "US, Germany, Japan, the UK, Canada (French), Korea or Australia with every size's EAN and "
        "On's own exact online units, and On's own stores worldwide. 1 credit each."
    ),
    "underarmour": (
        "Underarmour",
        "Under Armour (underarmour.com, the brand's own store): search, product, reviews, stores "
        "and store endpoints; prices as shown by Under Armour, keyword search with the site's "
        "refinements and counts, one style in the US or Germany with every SKU's UPC and Under "
        "Armour's own exact online units, the first 10 reviews with the site's totals, and Under "
        "Armour's own store directory and store pages. 1 credit each."
    ),
    "yeti": (
        "Yeti",
        "YETI (yeti.com and yeti.ca, the brand's own store): search, category, product, variant, "
        "suggestions, reviews and stores endpoints; prices as shown by YETI in the US (English or "
        "Spanish, USD) and Canada (English or French, CAD), search and category pages with the "
        "site's sorts and its own filters and counts, one product with every color and size, one "
        "color and size with its UPC and the site's own stock status (no unit counts), search box "
        "suggestions, the newest reviews with the site's totals, and YETI's own stores. 1 credit "
        "each."
    ),
    "sharkninja": (
        "Sharkninja",
        "SharkNinja (sharkninja.com and its country stores, Shark and Ninja on one site): search, "
        "category, product, variant, suggestions and reviews endpoints; prices as shown by "
        "SharkNinja in the US, Canada (English or French), the UK, Germany, France, Poland and "
        "Mexico, each in its own currency and language, search and category pages with the site's "
        "sorts and its own filters, one product with every color and its price, one color with the "
        "site's own stock flag and back-in-stock date (no unit counts), search box suggestions, "
        "and the first 8 reviews with the site's totals and photo reviews (US). 1 credit each."
    ),
    "titleist": (
        "Titleist",
        "Titleist (titleist.com and the brand's own stores in Canada, the UK, Germany, Japan and "
        "Korea): search, category, product, variant, suggestions and fitters endpoints; prices as "
        "shown by Titleist in each store's own currency with the unit it writes (e.g. /dozen), "
        "search and category pages with the site's filters, counts and sorts, one product with "
        "every color, play number and club build choice with its upcharge as shown, one variant "
        "with its own price and the site's stock status (no unit counts), search box suggestions, "
        "and club fitting centers, partners and events near a ZIP or postal code (US, Canada, UK; "
        "no contacts). 1 credit each."
    ),
    "taylormade": (
        "Taylormade",
        "TaylorMade (taylormadegolf.com and its UK store): search, category, product, reviews and "
        "suggestions endpoints; prices and struck prices as shown by TaylorMade in USD or GBP, "
        "search and category pages with the site's filters and price sorts, one product with the "
        "site's stock text, its choices and the custom-build choices with their upcharges as "
        "shown, the first 8 reviews with the site's totals (no reviewer names) and search box "
        "suggestions (reviews and suggestions US only). 1 credit each."
    ),
    "harleydavidson": (
        "Harleydavidson",
        "Harley-Davidson (the brand's online store in the US, Canada and Germany): search, "
        "category and product endpoints; prices as shown by Harley-Davidson in USD, CAD or EUR, "
        "lists with the site's filters, counts and sorts (no motorcycles), one product with every "
        "size, fit and color, its own price and the site's available quantity online (null for "
        "sizes offered for dealer pickup only). 1 credit each."
    ),
    "stoneisland": (
        "Stoneisland",
        "Stone Island (the brand's online store on 9 storefronts: US, UK, Germany, Japan, South "
        "Korea, Australia, Switzerland, Sweden, Poland): search, category, categories, product, "
        "store_availability and stores endpoints; prices as shown by Stone Island in the "
        "storefront's currency, the site's own quantity online for each size, the stores of one "
        "country that hold a size (US, UK, Germany, Japan, South Korea) and the brand's store "
        "locator. 1 credit each."
    ),
    "louisvuitton": (
        "Louisvuitton",
        "Louis Vuitton (the brand's online store in the US, France and Japan): categories, "
        "category, product and stores endpoints; no keyword search: categories, then category, "
        "then product; prices as shown by Louis Vuitton in the storefront's currency, a product's "
        "other colors and sizes, and the US store locator. 2 credits each."
    ),
    "supreme": (
        "Supreme",
        "Supreme (the brand's online stores in the US, the EU, the UK and Japan): catalog, "
        "product and stores endpoints; no site search: catalog lists a store whole or by category, "
        "with a keyword filter; prices as shown by Supreme in the store's currency, sizes with "
        "their availability, and the brand's shops worldwide. 1 credit each."
    ),
    "hersheys": (
        "Hersheys",
        "The Hershey's Store (shop.hersheys.com, US): search, category, product, reviews and "
        "suggestions endpoints; prices and struck prices in USD as shown by the store, search and "
        "category pages with the store's filters and sorts, one product by UPC with its stock "
        "line, the first 8 reviews and first 10 questions with the totals (no names) and search "
        "box suggestions. 1 credit each."
    ),
    "asics": (
        "Asics",
        "ASICS' online stores in the UK and EU (gb, de, fr, it, es, nl; the US storefront is not "
        "available): search, category, categories and product endpoints; prices as shown by ASICS "
        "in the storefront's currency, one item per color, the site's menu, and one product with "
        "every size's EAN and in-stock flag and the color's online units over all sizes. Ratings "
        "and reviews are not available. 2 credits each."
    ),
    "ilva": (
        "Ilva",
        "ILVA, the Danish furniture retailer (ilva.dk in DKK, ilva.se in SEK): one product by link "
        "or article number with price, variants and their article numbers, the assembled "
        "dimensions and the delivery boxes of the chosen variant, each with its size in cm and "
        "weight in kg. 1 credit."
    ),
    "pokemoncenter": (
        "Pokemoncenter",
        "Pokémon Center's online stores (us, ca, gb, au, nz, de): search, category, categories "
        "and product endpoints; prices and the store's own availability word as shown by Pokémon "
        "Center in each store's currency, its filters and sorts, the main menu, and one product "
        "with release date, pre-order, quantity limit, the store's own flags and each size or "
        "color. An uncharged 503 means try again later. 1 credit each; a US category 2."
    ),
    "subito": (
        "Subito",
        "Subito.it, Italy's classifieds site: search, ad, categories and shop endpoints; ads by "
        "words, category, ad type and place with Subito's sorts and filters, one ad with its "
        "attributes and Subito's shipping options, the category menu, and a business's shop. "
        "Italy only, EUR, values in Italian; asking prices as shown by Subito. Private sellers "
        "come as a user id only. 1 credit each."
    ),
    "wallapop": (
        "Wallapop",
        "Wallapop, the second-hand marketplace of Spain, Italy and Portugal: search, item, "
        "categories, seller_items and seller_reviews endpoints; listings by words, category and "
        "place with Wallapop's sorts and filters (40 a page, next_page to go on), one listing with "
        "its attributes and delivery options, the category tree, a seller's listings and reviews. "
        "EUR, text in each site's language; asking prices as shown by Wallapop. Sellers come as a "
        "user id with the site's flags only. 1 credit each."
    ),
    "victoriassecret": (
        "Victoriassecret",
        "Victoria's Secret and PINK (victoriassecret.com): search, product, category, categories "
        "and stores endpoints; search 100 a page with the site's total, rating, review count, "
        "filters and sorts, one product with every style, color and size, a listing's sections, "
        "the US main menu, and the stores near a US place. brand vs or pink; markets us, ca and "
        "de in their own currency; prices as shown by Victoria's Secret. 1 credit each."
    ),
    "microsoftstore": (
        "Microsoftstore",
        "Microsoft Store hardware (microsoft.com): search, product and suggestions endpoints; "
        "search about 90 a page with the site's total, filters and four sorts, one product with "
        "every version and its price, stock and pre-order flags, and what the search box "
        "suggests. Surface, Xbox consoles, controllers and accessories only; 13 storefronts in "
        "12 countries, each in its own currency; prices as shown by the Microsoft Store. 1 "
        "credit each."
    ),    "playstationdirect": (
        "Playstationdirect",
        "PlayStation Direct (direct.playstation.com, Sony's own US store): search and product "
        "endpoints; search with or without words, up to 100 a page with the store's total, "
        "filters, badges and five sorts, and up to 100 products by code in one call with price, "
        "promotion dates, stock status and the per-order limit. US store only, USD; prices as "
        "shown by PlayStation Direct; an uncharged 503 while the store's waiting room is on is "
        "raised at once. 1 credit each."
    ),
    "bhphoto": (
        "Bhphoto",
        "B&H Photo (bhphotovideo.com, US): search and product endpoints; search 28 a page with "
        "the site's total, one filter per search in total and nine sorts, and one product with "
        "its configurations and kits, stock status and message, delivery estimate, New York City "
        "store pickup, specifications and protection plan prices. US store only, USD; prices as "
        "shown by B&H Photo. 2 credits each."
    ),
    "adorama": (
        "Adorama",
        "Adorama (adorama.com, US): search, category and product endpoints; search and category "
        "24 a page with Adorama's total and new / used split, its own filters with counts, a "
        "price range and six sorts, and one product with its variants or used units, stock "
        "status, NYC store pickup flags, review summary and the newest review texts. US store "
        "only, USD; prices as shown by Adorama. 1 credit each."
    ),
    "dyson": (
        "Dyson",
        "Dyson's own shops (dyson.com and its country shops): search and product endpoints; "
        "search up to 48 a page with the site's total, its filters with counts and eight sorts, "
        "and one product with its price, stock status, rating, what is in the box and the "
        "accessories and spare parts Dyson lists for it. 17 countries, each in its own language "
        "and currency; prices as shown by Dyson. 1 credit each."
    ),
    "lenovo": (
        "Lenovo",
        "Lenovo's own shops (lenovo.com country shops and the US outlet): search, product and "
        "suggestions endpoints; search up to 60 a page with the site's total, its filters with "
        "counts and five sorts, one product with its price, list price, Lenovo's own savings and "
        "eCoupon figures, status, delivery text and spec tables, and what the search box "
        "suggests. 34 countries, each in its own language and currency; prices as shown by "
        "Lenovo. 1 credit each."
    ),
    "msi": (
        "Msi",
        "The MSI store (us-store.msi.com: laptops, desktops, monitors, graphics cards, "
        "motherboards, components and gaming gear): search, category, product, reviews, "
        "suggestions and categories endpoints; listings up to 100 rows a page with the store's "
        "total, its filters and nine sorts, one product with its price, struck-through price, "
        "offer text, the store's discount figure, options and full specification table, the "
        "store's own reviews 3 a page with per-star and per-aspect averages, its search "
        "suggestions and menu. US only; prices as shown by the MSI store. 1 credit each."
    ),
    "overclockers": (
        "Overclockers",
        "Overclockers UK (www.overclockers.co.uk: graphics cards, processors, motherboards, "
        "memory, storage, gaming PCs, laptops, monitors, peripherals, cooling and networking): "
        "search, category, product, suggestions and categories endpoints; listings 40 rows a "
        "page with the store's total, its refinements, a price range and eight sorts, deals, "
        "clearance and refurbished sections, one product with its price, struck-through price, "
        "stock line, delivery date and standard delivery price, EAN, part number and full "
        "specification table, the search box's suggestions and the store's menu. UK only; "
        "prices as shown by Overclockers UK in GBP including VAT. 1 credit each."
    ),
    "michaelkors": (
        "Michaelkors",
        "Michael Kors (michaelkors.com and its country shops: handbags, wallets, watches, "
        "jewelry, shoes, clothing and outlet items): search, category and product endpoints; "
        "listings up to 48 rows a page with the site's total, its filters with counts and its "
        "sorts, categories on the us and ca shops by id or link, one product with its price, "
        "struck-through price and discount figure, every color and size with the site's "
        "selectable and in-stock flags, UPC once a variant is picked, offer callouts, details "
        "and the review rating. Shops us (en, es), ca (en, fr), gb, de and fr, each in its own "
        "language and currency; prices as shown by Michael Kors. 1 credit each."
    ),
    "jellycat": (
        "Jellycat",
        "Jellycat (soft toys and plush: Bashful bunnies, Amuseables, baby, books and gifts): "
        "search, category, categories, product, variant and reviews endpoints; search 16 cards a "
        "page with the store's result count and its sorts by price and name, listings 24 a page "
        "by path or link, the store's menu, one product with the price and codes of the size the "
        "page shows first, every size with its code, status, dimensions and release date, the "
        "product facts and the rating, one size's price, codes and stock flag, and reviews 5 a "
        "page without reviewer names. Stores us (US and Canada), gb, eu, de, fr and kr, each with "
        "its own catalog, product ids, language and currency; prices as shown by Jellycat. "
        "1 credit each."
    ),
    "americaneagle": (
        "Americaneagle",
        "American Eagle & Aerie (ae.com: American Eagle and Aerie jeans, clothing, intimates and "
        "activewear): product, category and categories endpoints; one color of a style with the "
        "price asked now and the list price during a sale, every size with its own price and the "
        "site's own online stock level (available, only a few left online, sold out; no unit "
        "counts), the other colors, details and images; a listing's first 30 items with the "
        "site's total, its filters with counts, its five sorts and its sub-listings (no paging, "
        "no keyword search: narrow with filters or a sort); the menu of each brand (ae or aerie). "
        "Markets us (en), ca (en, fr) and mx (es, en), each in its own currency; prices as shown "
        "by American Eagle. 1 credit each."
    ),
    "scan": (
        "Scan",
        "Scan (www.scan.co.uk, the UK PC components and computer shop: graphics cards, "
        "processors, custom PCs, laptops and pro audio): search, category, product and "
        "suggestions endpoints; search by words, an LN code or a model number and listings by "
        "path or link (incl. the todayonly offers page), each row with the price as shown, the "
        "struck-through Was or RRP price, the stock line, the in-stock flag, the delivery day, "
        "the star average and review count; the store returns every match on one page and "
        "Scavio applies the store's own sorts (featured, price, name, brand), narrows (brand, "
        "in stock, price in GBP) and pages it (page_size up to 100); one product by LN code or "
        "link with delivery and "
        "pickup choices, part and barcode numbers, model variants, the full spec table, "
        "warranty terms and items bought together; the search box's categories and products. "
        "UK store only, GBP including VAT; prices as shown by Scan. 1 credit each."
    ),
    "lg": (
        "Lg",
        "LG (www.lg.com/us, LG's own US shop: TVs, monitors, laptops, home appliances, audio): "
        "product, category and categories endpoints; one product by its path or link with the "
        "price asked now, MSRP and discount as shown, LG's own stock code (shown without a ZIP "
        "code), whether LG sells it itself or another seller on its site does or points to "
        "retailers, the model's other sizes or colors with their prices, add-on services "
        "(extended protection, installation, haul-away, TV setup) with their prices, the outlet "
        "price when shown, package items, rating summary, key features, specs and images; a "
        "listing's first 48 items in LG's own order (no paging, sort or filter); LG's product "
        "menu with the path of every listing. No keyword search: browse with categories and "
        "category. US shop only, USD; prices as shown by LG. 1 credit each."
    ),
    "lululemon": (
        "Lululemon",
        "lululemon (shop.lululemon.com and www.lululemon.com.au: yoga and running clothing, "
        "leggings, shoes and bags): search, category, product and categories endpoints; the "
        "site's own search, 20 a page with its total and spelling correction (no search "
        "filters); a listing by its id or link, 40 a page with the site's total, its refinements "
        "as listing ids and breadcrumbs; one product with every size x color, its price, list "
        "price, final-sale flag and the site's own online availability (available, only a few "
        "left; no unit counts), materials, care, fabric, fit, other lengths, the rating summary "
        "with its fit rating and the first reviews the page shows (never reviewer names); the "
        "main menu. Markets us (en), ca (en, fr) and au (en), each in its own currency; prices "
        "as shown by lululemon. 1 credit each."
    ),
    "woot": (
        "Woot",
        "Woot (woot.com, the daily deals shop): offer, event, clearance, category and events "
        "endpoints; one offer by its slug or link with every item's ASIN, SKU, price, reference "
        "price and discount text as shown, the per-customer limit and the site's quantity "
        "figures (capped, not stock counts), condition, sold-out state, time left, shipping with "
        "the estimated delivery, features, specs and images; one sale (event) with every offer "
        "in it; the first 24 clearance offers with the site's total and the deal of the day; a "
        "category or subcategory listing, 12 a page in one of five sorts with the site's total; "
        "a category's running sales, its deal of the day and subcategories. No keyword search: "
        "browse with category, events and event. US only, USD; prices as shown by Woot. 1 "
        "credit each."
    ),
    "ugg": (
        "Ugg",
        "UGG (www.ugg.com, the US shop: boots, slippers, sandals, clothing): search, category "
        "and product endpoints; keyword search and the shop's listings, 36 items a page (one "
        "per color of a style) in the site's order or sorted by price or rating with the "
        "site's total, each with its group, price, struck-through price and discount label as "
        "shown, the site's label, colors and image; one product in one color with its colors "
        "and every size's status as shown (in stock, selling fast, backorder with the "
        "estimated shipping text, out of stock; no unit counts), widths, description, "
        "features, details and fit. US only, USD; prices as shown by UGG. 2 credits each."
    ),
    "revolve": (
        "Revolve",
        "Revolve (www.revolve.com, Revolve's own US shop: women's and men's clothing, dresses, "
        "shoes, bags, designer brands): search, category and product endpoints; keyword search "
        "and the shop's designer, sale and top-level listings, 50 items a page in the site's "
        "order or sorted by newest, popularity, price or designer with the site's total, each "
        "with its style number, brand, price and sale price as shown, colors and image, and the "
        "sizes in stock for the first 25 rows of the first page when the page shows them; one "
        "product with every size's own price and the site's sold-out, last-one, pre-order and "
        "final-sale flags, the delivery window shown, details, the size the model wears and "
        "product measurements. US only, USD; prices as shown by Revolve. 2 credits each."
    ),
    "asus": (
        "Asus",
        "ASUS (ASUS's own online store: laptops, displays and desktops, handhelds, motherboards "
        "and components, networking, accessories): category and product endpoints; "
        "a store category or subcategory, 12 items a page (pages 1 to 5) in the store's default "
        "order or by price with the store's total, each with its part number, price and regular "
        "price as shown, stock state, colors, spec bullets and New / Deal flags; one store "
        "product with its SKU, price, stock state and every configuration with its SKU, options, "
        "price and whether the store offers it now. No keyword search. Markets us, ca, gb, au "
        "and de, each in its own currency; prices as shown by ASUS. 1 credit each."
    ),
    "dell": (
        "Dell",
        "Dell (Dell's own online store: laptops, desktops, monitors, accessories and the other "
        "brands Dell sells): search, product and deals endpoints; store search, 12 items a page "
        "(pages 1 to 50) in Dell's relevance order or by price, narrowed by Dell's own filters, "
        "with Dell's total and every filter with its count, each item with its price, compare "
        "price with Dell's own label and the saving Dell shows, stock state, deal flag, key specs "
        "and promo text; one product page with its configurations or GTIN and manufacturer part "
        "number, tech specs, rating and the newest reviews the page carries (no reviewer names); "
        "one of Dell's US deals pages, up to 36 items. Markets us, ca, gb, de, fr, au and jp, "
        "each in its own currency and language (deals: us only); prices as shown by Dell. "
        "1 credit each."
    ),
    "corsair": (
        "Corsair",
        "Corsair (Corsair's own online store: keyboards, mice, headsets, PC components and cases, "
        "power supplies, cooling, memory, streaming gear and the Elgato and SCUF items it sells): "
        "search, category and product endpoints; store search, up to 36 items in Corsair's "
        "relevance order with Corsair's total (one page, no sorts or filters); one store "
        "category, up to 24 items (first page only) in Corsair's featured order, newest, popular "
        "or by price, narrowed by Corsair's own filters, with every filter and its count; one "
        "product page by link or SKU with options and variants, bundle contents, tech specs and "
        "images. Each item with its price, original price and discount as shown, stock state, "
        "units in Corsair's own data and backorder ship dates. Markets us, ca (English or "
        "French), gb, de, fr, es, it, pl, se and jp, each in its own currency and language; "
        "prices as shown by Corsair. 1 credit each."
    ),
    "canadacomputers": (
        "Canadacomputers",
        "Canada Computers (Canada Computers & Electronics' own online store: PC components, "
        "graphics cards, laptops, monitors, networking): search, category and product "
        "endpoints; store search, 12 items a page with Canada Computers' total and page count, "
        "in its best match order or by best selling, rating, price or review count, narrowed by "
        "its own filters (several values of one filter match any of them), a price range or a "
        "category; one store category by id or link with the same options and its "
        "subcategories; one product page by link or id with the saving and sale end as shown, "
        "the open box or new listing of the same item, protection plans, specs, rating with its "
        "star distribution and the units shown online and at each store with its address and "
        "hours. Canada only, prices in CAD, English or French; prices as shown by Canada "
        "Computers to a visitor who is not signed in (member deal prices are flagged, never "
        "returned). 1 credit each."
    ),
    "ubiquiti": (
        "Ubiquiti",
        "Ubiquiti Store (Ubiquiti's own online store: UniFi Wi-Fi, switching, cloud gateways, "
        "cameras, door access, accessories): search, category and product endpoints; a word "
        "match (a model, a SKU or product words) over every product of the store or of one "
        "category, exact model or SKU first; every product of a category or section in the "
        "store's order with its sections; one product page by slug or link with every variant, "
        "the full spec sheet, documents, UI Care add-on prices, accessories and the other "
        "regional stores that list it. Ten regional stores (us, ca, uk, eu, jp, br, mx, sg, tw, "
        "me), each in its own currency, English everywhere and Japanese, Portuguese, Spanish or "
        "Chinese where the store offers it; prices, prices with surcharges and statuses as shown "
        "by the store. search 2 credits for the whole store, 1 with a category; category and "
        "product 1."
    ),
    "sparkfun": (
        "Sparkfun",
        "SparkFun (SparkFun Electronics' own online store: development boards, sensors, GNSS / "
        "RTK, kits, parts): search, category and product endpoints; one page of the store's own "
        "search or of a category by path or link, in its own sorts, page sizes and filters, with "
        "SparkFun's total and page count, every filter with its counts and, for a category, its "
        "path and subcategories; one product page by slug or link with its quantity price "
        "breaks, stock label, retired status, Features & Specs list, documents, images and "
        "videos. One US store, prices in USD; prices and stock labels as shown by SparkFun (no "
        "stock count). 1 credit each."
    ),
    "pishop": (
        "Pishop",
        "PiShop (PiShop's own online stores for Raspberry Pi boards, kits and accessories): "
        "search, category and product endpoints; one page of the store's own search or of a "
        "category by path or link, 20 items a page in its own sorts, narrowed to items in stock, "
        "one brand or (search) one category, with PiShop's total and page count for a search and "
        "the category path for a category; one product page by slug or link with its ids, the "
        "exact units shown as available, stock flags, Essential extras add-ons, spec lists and "
        "the reviews the page shows. Two stores: us (USD, default) and ca (CAD); prices and "
        "stock as shown by PiShop. 1 credit each."
    ),
    "hpstore": (
        "Hpstore",
        "HP Store (HP's own US online store: laptops, desktops, printers, ink and toner, "
        "monitors and accessories): category and product endpoints; one page of a category by "
        "name or link, 48 products a page in the store's own sorts, narrowed by its own filters, "
        "with the store's total and every filter with its counts, each product with its price, "
        "struck price and instant-savings line as shown, stock line, rating, review count, UPC "
        "and key points; one product page by slug or link adding GTIN, model, offers, ship date, "
        "delivery estimate, warranty and country of origin. No keyword search. One US store, "
        "prices in USD as shown to any visitor (no member prices). 1 credit each."
    ),
    "verizon": (
        "Verizon",
        "Verizon (Verizon's own US online device shop: phones, smartwatches, tablets, hotspots "
        "and accessories): category and product endpoints; one page of a category by name or "
        "link, 24 products a page in the shop's featured order, optionally for one brand, with "
        "Verizon's total and the brands with their counts, each product with its full retail "
        "price, monthly device-payment price and term, promotion lines, colors, rating and review "
        "count; one product by slug or link with every SKU (color, capacity, condition), its UPC, "
        "full retail price, monthly device-payment price per term, offer monthly price, stock "
        "flags and units available, the promotions with their conditions, specs and box "
        "contents. No keyword search. One US shop, prices in USD as shown by Verizon. 1 credit "
        "each."
    ),
    "canon": (
        "Canon",
        "Canon USA Store (Canon U.S.A.'s own online store: cameras, lenses, printers, ink and "
        "paper, scanners, refurbished items): category and product endpoints; one page of a "
        "category by path or link, 12, 24 or 36 products a page in the store's recommended order "
        "or sorted by price or rating, narrowed by the store's own filters or to items in stock, "
        "with the store's total, the filters with their counts and each product's price as shown "
        "with its label, struck regular price, stock label and offer lines; one product by slug, "
        "link or product id with its rating and review count, offer blocks with their terms, "
        "every option (new or refurbished, color) with its item code, UPC, price, tier prices, "
        "stock flag and the store's stock quantity, plus overview, specs and box contents. No "
        "keyword search. One US store, prices in USD as shown on the store. 1 credit each."
    ),
    "brother": (
        "Brother",
        "Brother USA Store (Brother International's own US online store: printers, ink and toner, "
        "label makers, sewing and crafting machines, refurbished items): category and product "
        "endpoints; one page of a category by path or link, 15 products a page in the store's "
        "recommended order or sorted by price, narrowed by the store's own filters, with the "
        "store's total, the filters with their counts, subcategories and each product's price as "
        "shown, list price where a promotional price replaces it, orderable flag, tier prices, "
        "promotion lines and options such as New or Refurbished with their prices; one product by "
        "product id or link with the store's stock level and available-to-sell units, orderable, "
        "backorderable and preorderable flags, order quantity rules, every option with its id, "
        "list price and orderable flag, plus highlights, specs, box contents and launch date. No "
        "keyword search. One US store, prices in USD as shown on the store. 1 credit each."
    ),
    "antonline": (
        "Antonline",
        "ANTOnline (a US online electronics store: graphics cards, consoles, computers, "
        "monitors, networking): search and product endpoints; one page of products for "
        "keywords, a category path or a listing link, 20, 40, 60 or 80 a page in the store's "
        "own order or sorted by price, narrowed by brand and the store's own filters, with the "
        "store's total, the filter panel with its counts, subcategories and each product's "
        "price, MSRP and \"Save\" amount as shown, availability, bullet points and badges; "
        "page_type says whether the store answered results, one of its own curated pages, a "
        "product or no results; one product by link, or by inventory id with its brand, with "
        "its price date, condition, stock and shipping labels, the most one order can hold, "
        "MPN, GTIN, UPC, the spec table by group and images. One US store, prices in USD as "
        "shown on the store. 1 credit each."
    ),
    "canakit": (
        "Canakit",
        "CanaKit (CanaKit's own online store: Raspberry Pi kits and boards, Arduino, electronic "
        "kits and parts): category and product endpoints; a whole category by path or link in "
        "one answer, in the store's order, with each product's name, link, the store's badge and "
        "the price as shown (a \"From\" price flagged, no price where the tile shows none), or "
        "for a parent category its subcategories; one product by page name or link with its "
        "brand, SKU, price, the store's stock label, orderable flag, every option with its SKU, "
        "price, orderable flag and the store's label where it shows one (e.g. Sold Out), the "
        "option selector, bullet features, breadcrumb and related items. No keyword search. "
        "Category prices in USD; product prices in USD or, with country ca, in CAD as the store "
        "shows them for Canada. 1 credit each."
    ),
    "samsung": (
        "Samsung",
        "Samsung US Store (Samsung's own US online store: phones, tablets, watches, TVs, "
        "monitors, appliances): one product endpoint; a product by its link or its path after "
        "/us/, optionally another model the page lists by model_code, with the model's code, "
        "name, price and MSRP as listed, the store's stock flag, availability, delivery "
        "estimate text, badge, key features, rating value and review count, the store's public "
        "sales banners as shown with their dates, breadcrumb, options and every model the page "
        "lists with its own code, link, price, MSRP and stock flag. No keyword search or "
        "category listings: look up a product by its link. One US store, prices in USD. "
        "1 credit."
    ),
    "razer": (
        "Razer",
        "Razer Store (Razer's own online store: gaming mice, keyboards, headsets, laptops, "
        "chairs and accessories): one product endpoint; a product by its link or path, "
        "optionally another variant the page lists by sku, with the product's code and name, "
        "the variant's SKU, name, price as shown, regular price beside a sale price, the "
        "store's low and high price, stock status (pre-order with its ship date as shown), "
        "badge, offer line, category, summary, key features, specifications, delivery options, "
        "rating value, options and every variant the page lists with its own SKU, link, price, "
        "regular price and stock status. No keyword search or category listings: look up a "
        "product by its link. Storefronts us (USD, the default), ca, gb, eu, au, sg, ap and hk, "
        "each in its own currency, all in English. 1 credit."
    ),
    "onbuy": (
        "Onbuy",
        "OnBuy (a UK online marketplace where business sellers list their products): search, "
        "category, brand and product endpoints; one page of up to 60 products for keywords, a "
        "category or a brand page, in the site's relevance order or sorted by price, narrowed by "
        "the site's own filters (condition, price, stars, delivery time, Hot, brand, category and "
        "features), with each product's id, OnBuy product code, name, brand, link, image, price, "
        "was price and saving label as shown, condition, delivery label, stars and badges, the "
        "filters with their counts and the site's total or its \"600+\" label as shown (the most "
        "the site lists for one request, not a count); one product by id or link with its GTIN, "
        "category path, buy box, condition tabs, every seller the site lists for the condition "
        "with price, delivery, total, returns, warranty and the store's stars, options and the "
        "rating breakdown. Store names that read like a person's name are withheld; review texts "
        "are not returned. Storefronts gb (GBP, the default) and ie (EUR). 1 credit each."
    ),
    "waterstones": (
        "Waterstones",
        "Waterstones (the UK bookseller: books, stationery, games and gifts): search, product, "
        "category, bookshops and bookshop endpoints; one page of up to 24 items for keywords "
        "(a title, author, subject or ISBN), a category or a collection (e.g. Signed & Special "
        "Editions), sorted by relevance, bestselling, price, rating or publication date and "
        "narrowed by the site's own filters (format, category, publisher, price, rating, age, "
        "language, edition type), with each item's ISBN, title, authors, format, price and RRP "
        "as shown, stock label and stars, the filters, and the site's total or its \"2400 "
        "items\" label as shown (the most the site lists for one listing, not a count); one "
        "item by ISBN or link with its contributors and roles, publisher, publication date, "
        "pages, dimensions, price, RRP and \"Save\" line as shown, availability and dispatch "
        "labels, stars and review count, and category paths; the 10 bookshops nearest a town "
        "or postcode, or the A-Z shop directory; one bookshop with its address, coordinates, "
        "facilities, opening times with special-day notes and published phone. Review texts "
        "and stock per shop are not returned. One market: the United Kingdom, prices in GBP. "
        "1 credit each."
    ),
    "theworks": (
        "Theworks",
        "The Works (the UK books, toys, games, jigsaws, stationery and crafts store, an in-store "
        "retailer with 500+ stores in the UK and Ireland): search, category, product and stores "
        "endpoints; one page of up to 100 items (20 by default) for keywords (a title, author, "
        "brand, kind of item or EAN / ISBN) or a category, sorted by the site's own order, best "
        "selling, new arrivals, name or price and narrowed by category, price range or the "
        "site's own filters (brand, multi-buy offer, format, genre, age, pieces), with each "
        "item's EAN, name, price and the RRP or was price and \"Save\" line as shown, multi-buy "
        "badge, the site's in-stock flag, stars and review count, the filters with their counts "
        "and the site's total; one item by EAN / ISBN or link with its item number, format and "
        "authors for a book, brand, price, RRP or was price as shown, named multi-buy offers, "
        "in-stock flag and stock line, the Product Information list and the category trail; the "
        "stores near a point (latitude and longitude, 15 to 300 miles) with address, "
        "coordinates, distance, published phone and opening hours. Review texts and stock per "
        "store are not returned. One market: the United Kingdom, prices in GBP. 1 credit each."
    ),
    "vidaxl": (
        "Vidaxl",
        "vidaXL (the online home, garden and furniture store, on its English storefronts): "
        "search, category and product endpoints; one page of 30 items (up to 400 pages) for "
        "keywords (a kind of item, a material, a colour, a size or an EAN) or a category by id "
        "or link, sorted by the site's own order, best sellers, price, newest or name and "
        "narrowed by category, price range or the site's own filters (colour, material, brand, "
        "type, quantity, shape), with each item's EAN, SKU, name, price and the 30-day lowest "
        "price as shown, the site's labels, variation chips, colour swatches with their own EAN "
        "and price, the category trail, the filters with their counts and the site's total; "
        "one item by EAN or link with SKU, brand, colour, price, the 30-day lowest price and "
        "\"You save\" line as shown, tax line, product status and labels, condition, the "
        "delivery time and return period the page states, the Specifications list, the category "
        "trail, images and every variant with its own EAN and stock status. Storefronts: gb "
        "(vidaxl.co.uk, GBP, the default), ie (vidaxl.ie, EUR), au (vidaxl.com.au, AUD) and ae "
        "(en.vidaxl.ae, AED), each with its own range and prices. Savings are never computed. "
        "1 credit each."
    ),
    "hmv": (
        "Hmv",
        "HMV (hmv.com, the UK music, film and pop-culture retailer): search, category and product "
        "endpoints; one page of 24 items (up to 500 pages) for keywords (a title, an artist, a "
        "film or a kind of item) or a listing by path or link (an artist page, the pre-orders "
        "list, a promotion list), sorted by relevance, price, release date or best sellers, with "
        "each item's name, artist, format, price, availability, release date, the countries it "
        "ships to and the offer badge as shown; one item by link or path with the price and offer "
        "badge as shown, availability and release date (pre-orders included), barcode, the "
        "Details list, the alternative formats with their prices, the track listing by disc and "
        "images. Review texts are not returned. One market: the United Kingdom, prices in GBP. "
        "Savings are never computed. 1 credit each."
    ),
    "costway": (
        "Costway",
        "Costway (costway.com and costway.ca, the online home, furniture, appliance, outdoor and "
        "baby store): search and product endpoints; one page of items for keywords (48 a page on "
        "costway.com, 36 on costway.ca, up to 200 pages), sorted by relevance, price, rating or "
        "best sellers, with each item's name, price, the compare figure and saving line as "
        "printed, tags, offer and stock lines, delivery flags and review count; one item by link "
        "or page name with sku, brand, the price as shown, coupon line, availability, rating, "
        "shipping and return terms, options, the Specifications table and the category path. "
        "Review texts are not returned. Two markets: us (costway.com, USD, the default) and ca "
        "(costway.ca, CAD), each with its own listings and prices. Savings are never computed. "
        "1 credit each."
    ),
    "overstock": (
        "Overstock",
        "Overstock (overstock.com, the online furniture, rugs and home store): category and "
        "product endpoints; page 1 of a category by link (up to 69 items in the site's own order, "
        "with the page count the site states) with each item's product id, name, link, price, "
        "rating, review count and image; one item by link with brand, sku, the price as shown, "
        "the reference price (e.g. MSRP) with the saving as printed, availability, rating, every "
        "option with its own price, status and units available, the specifications and the "
        "category path. Keyword search, later category pages and review texts are not available. "
        "One market: the United States, prices in USD. Savings are never computed. 1 credit each."
    ),
    "kleinanzeigen": (
        "Kleinanzeigen",
        "Kleinanzeigen (kleinanzeigen.de, Germany's classifieds marketplace, formerly eBay "
        "Kleinanzeigen): search, ad, categories and locations endpoints; ads by words, category, "
        "place and radius with Kleinanzeigen's filters and sorts (about 25 a page, up to page 50), "
        "one ad with every attribute of its detail list, the category path, the place and the "
        "shipping line as shown, the category list with ids and ad counts, and the places "
        "Kleinanzeigen suggests for a town, district or postcode. Germany only, EUR, values in "
        "German. Private sellers' names are never returned: a private seller comes as a user id "
        "and seller type only. Savings are never computed. 1 credit each."
    ),
    "tradera": (
        "Tradera",
        "Tradera (tradera.com, Sweden's online marketplace for auctions, fixed-price and "
        "second-hand items): search, item and categories endpoints; items by words and category "
        "with Tradera's filters (item type, seller type, active, sold or unsold listings, pickup "
        "county, condition, price range) and its 10 sorts (80 a page, up to page 125), one listing "
        "with its bid count and bid amounts, buy now price, shipping and payment options and the "
        "seller, and the category list with ids. Sweden only, SEK, Swedish values (language en for "
        "Tradera's English site). Bidder and buyer data is never returned; private sellers' names "
        "are never returned. Sold prices and ended listings are as shown by Tradera; savings are "
        "never computed. 1 credit each."
    ),
    "dhgate": (
        "Dhgate",
        "DHgate (dhgate.com, the cross-border wholesale and retail marketplace): search, product "
        "and store endpoints; items by words and category, shipped to the country chosen, with "
        "DHgate's filters (a price range in US dollars, Free Shipping, 4 & Up, Buyers' Picks, Free "
        "Samples, Customizable, Ship From, minimum order) and its 6 sorts (40 results a page plus "
        "the ads the page mixes in, up to page 75), one item with its quantity price tiers, lot "
        "size, options, specifications, shipping line, return window, store and the reviews the "
        "page carries, and one store with its Top Selling list (24 a page). DHgate's English site, "
        "prices in US dollars as shown on DHgate for the ship_to country (us by default). Sellers "
        "are business storefronts; reviewer names are never returned. Prices as shown on DHgate; "
        "savings are never computed. 1 credit each."
    ),
    "londondrugs": (
        "Londondrugs",
        "London Drugs (londondrugs.com, the Canadian retail and drugstore chain): search, product, "
        "categories and stores endpoints; products by words or category with London Drugs' "
        "filters (brand, department, colour, scent, a price range in Canadian dollars, Proudly "
        "Canadian and the other facets the page shows) and its 6 sorts (16, 32 or 48 results a "
        "page, up to page 250), one product with its prices, quantity price tiers, exact online "
        "stock units, ship to home, in-store pickup and same-day delivery flags, options with "
        "every variant's code, specifications and images, the category menu with the codes search "
        "takes, and the store directory or the stores near a point with their hours, services and "
        "published phone numbers. Canada only: the English site, prices in Canadian dollars as "
        "shown on London Drugs. Ratings and review counts are London Drugs' own; review text and "
        "reviewer details are never returned. Savings are never computed. 1 credit each."
    ),
    "trademe": (
        "Trademe",
        "Trade Me (trademe.co.nz, New Zealand's online marketplace): search and listing "
        "endpoints; Marketplace listings by words, category or both with Trade Me's filters (new "
        "or used, Buy Now, free shipping or pick-up, clearance, the seller's region, a price range "
        "in NZD within a category) and its 11 sort orders (56 results a page, up to page 500), with "
        "the sub-categories and their counts, and one listing with its prices as shown, bid count "
        "and highest bid, reserve state, closing time, quantity, shipping options with prices, "
        "payment options, photos, the category path and the seller. New Zealand only, prices in "
        "NZD, Marketplace listings only (Motors, Property and Jobs are not included). No bidder is "
        "ever returned; private sellers' names are never returned. Prices as shown on Trade Me; "
        "savings are never computed. 1 credit each."
    ),
    "shoppersdrugmart": (
        "Shoppersdrugmart",
        "Shoppers Drug Mart (shoppersdrugmart.ca, the Canadian retail and drugstore chain): "
        "search, category and product endpoints; products by words, or on one category, brand or "
        "curated list page, with the page's filters (brands, promotions such as Sale, Clearance, "
        "Gift with Purchase and PC Optimum Offer, price bands, curated sets, Shop Canadian, in "
        "stock and the other facets it shows) and its 5 sorts (36 results a page, up to page "
        "200), with each item's price, offer labels, PC Optimum offer text, badges, online "
        "availability and rating, and one product with its prices as shown, the sale price with "
        "its end date, online stock level, the most one order can hold, PC Optimum points and "
        "offers, size, description, features, ingredients and images. Canada only: the English "
        "site, prices in Canadian dollars as shown on Shoppers Drug Mart, with no store chosen. "
        "Ratings and review counts are Shoppers Drug Mart's own; review text and reviewer "
        "details are never returned. Savings are never computed. 2 credits each."
    ),
    "shopee": (
        "Shopee",
        "Shopee (8 stores: Singapore, Malaysia, Philippines, Indonesia, Thailand, Vietnam, Taiwan, "
        "Brazil): product search, product, specs, reviews, shop, categories, trending searches and "
        "search suggestions. Prices in each store's currency."
    ),
    "similarweb": (
        "Similarweb",
        "Similarweb (similarweb.com, the website traffic and digital market intelligence "
        "platform): one website endpoint; one site's traffic overview by domain or any link to "
        "the site, as Similarweb estimates it on its free public page: estimated monthly visits "
        "with the change on the month before and the months the page charts, bounce rate, pages "
        "per visit and visit duration, global, country and category rank with their history and "
        "the sites ranked next to it, the site's category, description and company profile, the "
        "traffic channels in Similarweb's order with the leading channel's share, top countries, "
        "audience age and gender, similar sites, organic and paid search shares with the top "
        "keywords, social networks, interests, technologies, referring and outgoing sites and "
        "display ads, with the totals the page gives. Every figure is Similarweb's own estimate, "
        "not a measured count; the free page shows the share of the leading traffic channel "
        "only. Any public domain; no country or language choice. 2 credits."
    ),
    "ads": (
        "Ads",
        "Ad Intelligence endpoints (3): Resolve Brand to Advertisers, Brand Ad Dossier, Unified"
        " Ad Library Search.",
    ),
    "douyin": (
        "Douyin",
        "Douyin endpoints (27): Hashtag, Hashtag Videos, Home Feed, Live Room, Music, Music "
        "Videos, Related Videos, Resolve User Id, Resolve Video Id, Search, Hashtag Search, "
        "Live Search, Music Search, User Search, Video Search, Trending, User Followers, User "
        "Following, User Likes, User Live, User Posts, User Profile, Video, Video by Share URL,"
        " Comment Replies, Video Comments, Video Statistics.",
    ),
    "etsy": (
        "Etsy",
        "Etsy endpoints (5): Listing Details, Shop Reviews, Product Search, Shop Profile, Shop "
        "Listings.",
    ),
    "facebook": (
        "Facebook",
        "Facebook endpoints (11): Event, Group, Group Posts, Hashtag, Post Details, Post "
        "Comments, Page Profile, Page Photos, Page Posts, Page Reels, Reel / Video.",
    ),
    "github": (
        "Github",
        "GitHub endpoints (13): Issue, Issue Comments, Profile, Profile Repos, Repo, Repo "
        "Dossier, Repo Issues, Repo README, Repo Releases, Repo Top Issues, Search, User Email,"
        " Profile Velocity.",
    ),
    "pinterest": (
        "Pinterest",
        "Pinterest endpoints (6): Board Pins, Pin Details, Profile, Search, URL Save Counts, "
        "User Boards.",
    ),
    "twitch": (
        "Twitch",
        "Twitch endpoints (4): Clip, Profile, User Schedule, User Videos.",
    ),
    "weibo": (
        "Weibo",
        "Weibo endpoints (30): Hot Search, Hot Search Index, Post, Post Comments, Post Likes, "
        "Post Reposts, Post Sub-comments, Entertainment Ranking, Hot Ranking Timeline, Life "
        "Ranking, Social Ranking, Advanced Search, AI Search, Image Search, Realtime Search, "
        "Similar Search, Topic Search, User Search, Video Search, User Fans, User Following, "
        "User Info, User Info Detail, User Original Posts, User Posts, Recommend Timeline, "
        "Search User Posts, User Video Collection, User Video Collections, User Videos.",
    ),
    "behance": (
        "Behance",
        "Behance endpoints (1): Creative Search.",
    ),
    "bluesky": (
        "Bluesky",
        "Bluesky endpoints (6): Post Thread, Profile, User Search, User Followers, User "
        "Following, User Posts.",
    ),
    "deviantart": (
        "DeviantArt",
        "DeviantArt endpoints (5): Popular Works, Work, Profile, Search, User Gallery.",
    ),
    "discord": (
        "Discord",
        "Discord endpoints (3): Server, Server Widget, Server Directory.",
    ),
    "discourse": (
        "Discourse",
        "Discourse endpoints (3): Latest Topics, Post Search, Topic.",
    ),
    "douban": (
        "Douban",
        "Douban endpoints (8): Chart, Group, Group Topic, Actor or Director, User Profile, "
        "Search, Movie, Series, Book or Album, Short Comments.",
    ),
    "dribbble": (
        "Dribbble",
        "Dribbble endpoints (3): Profile, Shot Search, Designer Search.",
    ),
    "gab": (
        "Gab",
        "Gab endpoints (4): Post, Post Replies, Profile, User Posts.",
    ),
    "hackernews": (
        "HackerNews",
        "Hacker News endpoints (6): Ask HN, Front Page, Post Comments, Profile, Story Search, "
        "Show HN.",
    ),
    "juejin": (
        "Juejin",
        "Juejin endpoints (1): Recommended Articles.",
    ),
    "lemmy": (
        "Lemmy",
        "Lemmy endpoints (4): Community Comments, Community Posts, Feed, Post Search.",
    ),
    "lobsters": (
        "Lobsters",
        "Lobsters endpoints (7): Latest Stories, Story, Story Comments, Profile, Stories by "
        "Tag, Tags, Front Page.",
    ),
    "lowendtalk": (
        "LowEndTalk",
        "LowEndTalk endpoints (3): Discussions by Category, Latest Discussions, Discussion "
        "Replies.",
    ),
    "mastodon": (
        "Mastodon",
        "Mastodon endpoints (4): Profile, Public Timeline, Trending Posts, User Posts.",
    ),
    "medium": (
        "Medium",
        "Medium endpoints (7): Story, Profile, Publication, Publication Stories, Tag Search, "
        "Tag Stories, User Stories.",
    ),
    "nextdoor": (
        "Nextdoor",
        "Nextdoor endpoints (2): City Neighborhoods, Place or Agency Page.",
    ),
    "nodeseek": (
        "NodeSeek",
        "NodeSeek endpoints (5): Posts by Category, Latest Posts, Post, Post Replies, Profile.",
    ),
    "patreon": (
        "Patreon",
        "Patreon endpoints (3): Top Creators, Creator Profile, Creator Posts.",
    ),
    "producthunt": (
        "ProductHunt",
        "Product Hunt endpoints (4): Launch Votes, Product, Product Reviews, Trending Launches.",
    ),
    "ptt": (
        "Ptt",
        "PTT endpoints (6): Board Posts, Board Directory, Hot Boards, Post, Post Comments, "
        "Board Search.",
    ),
    "snapchat": (
        "Snapchat",
        "Snapchat endpoints (4): Spotlight Video, Profile, User Spotlight Videos, User Stories.",
    ),
    "sspai": (
        "Sspai",
        "SSPAI endpoints (1): Recommended Articles.",
    ),
    "stackoverflow": (
        "StackOverflow",
        "Stack Overflow endpoints (5): Question, Answers, Profile, Question Search, Trending "
        "Questions.",
    ),
    "substack": (
        "Substack",
        "Substack endpoints (7): Post, Post Comments, Publication, Publication Posts, Search, "
        "Post Search, User Notes.",
    ),
    "telegram": (
        "Telegram",
        "Telegram endpoints (8): Channel, Channel Posts, Channel Search, Group, Post, Post "
        "Comments, Post Search, User or Bot.",
    ),
    "toutiao": (
        "Toutiao",
        "Toutiao endpoints (7): Article, Comments, Profile, Hot List, User Posts, Search Within"
        " an Account, Video.",
    ),
    "truthsocial": (
        "TruthSocial",
        "Truth Social endpoints (5): Post, Profile, Trending Posts, User Posts, User Replies.",
    ),
    "tumblr": (
        "Tumblr",
        "Tumblr endpoints (3): Blog Profile, Tag Posts, Blog Posts.",
    ),
    "v2ex": (
        "V2ex",
        "V2EX endpoints (4): Topics by Node, Topic, Profile, Hot Topics.",
    ),
    "vk": (
        "Vk",
        "VK endpoints (2): Community, Wall Posts.",
    ),
    "wechat_channels": (
        "WechatChannels",
        "WeChat Channels endpoints (3): Profile, Video, Video Comments.",
    ),
    "wechat": (
        "Wechat",
        "WeChat Official Accounts endpoints (8): Profile, Articles, Articles Today, Article, "
        "Article Comments, Comment Replies, Article Metrics, Article Search.",
    ),
    "xiaohongshu": (
        "Xiaohongshu",
        "Xiaohongshu endpoints (18): Hashtag, Hashtag Posts, Post, Post Comments, Comment "
        "Replies, Post Video, Product, Product Reviews, Profile, Search, Product Search, Search"
        " Suggestions, User Search, Explore Feed, Trending Searches, User Followers, User "
        "Following, User Posts.",
    ),
    "zhihu": (
        "Zhihu",
        "Zhihu endpoints (27): Article Endorsement, Related Articles, Column Posts, Idea, Idea "
        "Comments, Answer or Article, Post Comments, Comment Replies, Profile, Question, "
        "Question Answers, Question Comments, Related Questions, Search, Column Search, Search "
        "Discover, Ebook Search, Paper Search, Premium Story Search, Search Suggestions, Topic "
        "Search, Trending Searches, User Search, Hot List, User Answers, User Articles, User "
        "Ideas.",
    ),
    "temu": (
        "Temu",
        "Temu (US store only): product search and product. Prices in USD; price is the headline "
        "price Temu shows, and a variant can cost more.",
    ),
    "worldmarket": (
        "Worldmarket",
        "World Market (US store only; home decor, furniture, rugs, food and drink): product "
        "search, category and product. Prices in USD.",
    ),
    "skechers": (
        "Skechers",
        "Skechers (US store only; shoes, clothing and accessories): product search, category "
        "and product. Prices in USD.",
    ),
    "pandora": (
        "Pandora",
        "Pandora (US store only; jewelry and charms, not the music service): product search, "
        "category and product. Prices in USD.",
    ),
    "bose": (
        "Bose",
        "Bose (US store only; the bose.com store: headphones, speakers and soundbars, not "
        "speaker control): product search, category and product. Prices in USD.",
    ),
    "landsend": (
        "Landsend",
        "Lands' End (US store only; clothing, swimwear, outerwear and home): product search, "
        "category and product. Prices in USD.",
    ),
    "neimanmarcus": (
        "Neimanmarcus",
        "Neiman Marcus (US store only; designer clothing, shoes, handbags and beauty): product "
        "search, category and product. Prices in USD.",
    ),
    "ralphlauren": (
        "Ralphlauren",
        "Ralph Lauren (US store only; clothing, shoes, accessories and home): product search, "
        "category and product. Prices in USD.",
    ),
    "columbia": (
        "Columbia",
        "Columbia (US store only; Columbia Sportswear: outerwear, clothing and shoes): product "
        "search, category and product. Prices in USD.",
    ),
    "bootbarn": (
        "Bootbarn",
        "Boot Barn (US store only; western and work boots, clothing and hats): product search, "
        "category, product, clearance, stores and store stock by size. Prices in USD.",
    ),
    "sportsmans": (
        "Sportsmans",
        "Sportsman's Warehouse (US store only; hunting, fishing, shooting and camping gear, "
        "clothing and footwear): product search, category, product, clearance and stores. "
        "Prices in USD.",
    ),
    "doordash": (
        "Doordash",
        "DoorDash (US restaurants only): the restaurants of a city, all cuisines or one, and one "
        "restaurant with its whole current menu. Prices in USD.",
    ),
    "ubereats": (
        "Ubereats",
        "Uber Eats (US restaurants only): a city's restaurants by page or by cuisine, and every menu "
        "of one restaurant. Prices in USD.",
    ),
    "talabat": (
        "Talabat",
        "Talabat (United Arab Emirates only): delivery areas, the restaurants and shops of an area, and "
        "one branch's menu. Prices in AED, text in English or Arabic.",
    ),
}

_HEADER = '''# This file is auto-generated by scripts/gen_namespaces.py from scavio/_spec.py.
# Do NOT edit by hand: edit the spec and re-run `python scripts/gen_namespaces.py`.
from __future__ import annotations

from typing import TYPE_CHECKING, Any, Literal, Optional, Union

if TYPE_CHECKING:
    from .{client_module} import {client_class}

'''


def _class_name(namespace: str, is_async: bool) -> str:
    base = _NS_META[namespace][0]
    return f"_Async{base}Namespace" if is_async else f"_{base}Namespace"


def _signature_lines(ep: Endpoint) -> list[str]:
    """Build the multi-line parameter list (one param per line, 8-space indent)."""
    lines = ["        self,"]
    for p in ep.required_params:
        lines.append(f"        {p.name}: {p.annotation},")
    for p in ep.positional_optional_params:
        lines.append(f"        {p.name}: {p.annotation} = None,")
    optional = ep.optional_params
    if optional:
        lines.append("        *,")
        for p in optional:
            lines.append(f"        {p.name}: {p.annotation} = None,")
    if ep.http != "GET":
        lines.append("        **extra: Any,")
    return lines


def _docstring_lines(ep: Endpoint) -> list[str]:
    out = [f'        """{ep.summary}', ""]
    if ep.http == "GET":
        out.append("        No API key required. Returns the API response as a dict.")
    elif ep.credits_note:
        # Body-priced surfaces (walmart, threads, kuaishou, extract): the real
        # cost is a function of the request body, so the flat line below would
        # be wrong by up to 40x. credits_note is a complete sentence.
        out.extend(
            f"        {line}"
            for line in textwrap.wrap(
                f"{ep.credits_note} Returns the API response as a dict.", width=88
            )
        )
    else:
        price = _announced(ep.path, ep.credits)
        out.append(f"        Costs {price}. Returns the API response as a dict.")
    if ep.params or ep.http != "GET":
        out.append("")
        out.append("        Args:")
        for p in ep.params:
            out.append(f"            {p.name}: {p.doc}")
        if ep.http != "GET":
            out.append(
                "            extra: Additional wire parameters passed through verbatim."
            )
    out.append('        """')
    return out


def _method_lines(ep: Endpoint, is_async: bool) -> list[str]:
    kw = "async def" if is_async else "def"
    lines = [f"    {kw} {ep.method}("]
    lines.extend(_signature_lines(ep))
    lines.append("    ) -> dict[str, Any]:")
    lines.extend(_docstring_lines(ep))

    values = "{" + ", ".join(f'"{p.name}": {p.name}' for p in ep.params) + "}"
    call = f'self._client._call("{ep.key}", {values}, extra)'
    if ep.http == "GET":
        call = f'self._client._call("{ep.key}", {{}}, {{}})'
    lines.append(f"        return {'await ' if is_async else ''}{call}")
    return lines


def _class_lines(namespace: str, is_async: bool) -> list[str]:
    name = _class_name(namespace, is_async)
    _, description = _NS_META[namespace]
    client_class = "AsyncScavioClient" if is_async else "ScavioClient"

    lines = [f"class {name}:", f'    """{description}"""', ""]
    lines.append(f'    def __init__(self, client: "{client_class}") -> None:')
    lines.append("        self._client = client")
    for ep in endpoints_for(namespace):
        lines.append("")
        lines.extend(_method_lines(ep, is_async))
    return lines


def render(is_async: bool) -> str:
    client_class = "AsyncScavioClient" if is_async else "ScavioClient"
    client_module = "_async_client" if is_async else "_client"
    parts = [_HEADER.format(client_module=client_module, client_class=client_class)]

    class_names = [_class_name(ns, is_async) for ns in NAMESPACES]
    parts.append("__all__ = [\n" + "".join(f'    "{c}",\n' for c in class_names) + "]\n")

    for ns in NAMESPACES:
        parts.append("\n" + "\n".join(_class_lines(ns, is_async)) + "\n")
    return "".join(parts)


def target_path(is_async: bool) -> Path:
    fname = "_namespaces_async.py" if is_async else "_namespaces_sync.py"
    return _PKG_ROOT / "scavio" / fname


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit non-zero if the generated files are stale instead of writing them.",
    )
    args = parser.parse_args()

    stale = False
    for is_async in (False, True):
        path = target_path(is_async)
        content = render(is_async)
        if args.check:
            current = path.read_text() if path.exists() else ""
            if current != content:
                stale = True
                print(f"stale: {path}")
        else:
            path.write_text(content)
            print(f"wrote: {path}")

    if args.check and stale:
        print("Generated namespace files are out of date. Run: python scripts/gen_namespaces.py")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
