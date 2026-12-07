# Scavio Python SDK

[![PyPI version](https://img.shields.io/pypi/v/scavio.svg)](https://pypi.org/project/scavio/)
[![Downloads](https://img.shields.io/pypi/dm/scavio.svg)](https://pypi.org/project/scavio/)
[![Python](https://img.shields.io/pypi/pyversions/scavio.svg)](https://pypi.org/project/scavio/)
[![Tests](https://github.com/scavio-ai/scavio-python/actions/workflows/test.yml/badge.svg)](https://github.com/scavio-ai/scavio-python/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)

The official Python SDK for the [Scavio](https://scavio.dev?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme) Search API. Access real-time data from 214 sources -- Google, ChatGPT, Gemini, Amazon, Walmart, Costco, Best Buy, TCGplayer, the Nintendo eShop, H&M, Zara, Uniqlo, ASOS, Fashion Nova, Vinted, Mercari, Depop, Poshmark, OfferUp, thredUP, Macy's, Saks Fifth Avenue, Kohl's, JCPenney, Belk, Dick's Sporting Goods, Academy Sports + Outdoors, REI, L.L.Bean, Foot Locker, Zappos, 6pm, Fanatics, Gap, Old Navy, Banana Republic, Athleta, Abercrombie & Fitch, Hollister, Bath & Body Works, Williams Sonoma, Pottery Barn, West Elm, Bed Bath & Beyond, QVC, HSN, Argos, Media Expert, Action, HEMA, Nordstrom, Nordstrom Rack, Lowe's, Sam's Club, BJ's Wholesale Club, Canadian Tire, SportChek, Mark's, RONA, Dollar General, Dollar Tree, Discount Tire, Sephora, Ulta Beauty, Dermstore, Space NK, Lookfantastic, Cult Beauty, YesStyle, Notino, Douglas, Boots, ALDI, Micro Center, Newegg, Sweetwater, Walgreens, CVS, Whole Foods Market, Harbor Freight, AutoZone, O'Reilly Auto Parts, RockAuto, Cars.com, Autotrader, CarGurus, CarMax, Carvana, TrueCar, Edmunds, Kelley Blue Book, Bring a Trailer, Ace Hardware, Tractor Supply, Michaels, Nike, Staples, Instacart, PC Express, PetSmart, Petco, iHerb, Chewy, Menards, HEB, Kroger, Publix, Meijer, AliExpress, Alibaba.com, 1688.com, Mercato, Coles, Woolworths Australia, Bunnings, Tesco, Sainsbury's, Asda, Marktplaats, 2dehands, 2ememain, Cdiscount, OTTO, MediaMarkt, Saturn, MediaWorld, Fnac, Darty, Currys, PcComponentes, Albert Heijn, Jumbo Supermarkten, JB Hi-Fi, El Corte Ingles, Big W, GOAT, StockX, SSENSE, Vestiaire Collective, eBid, Bonanza, Discogs, Whatnot, Grailed, Curtsy, Reverb, any store built on Shopify, Hot Topic, BoxLunch, Spencer's, Spirit Halloween, Party City, Five Below, Family Dollar, Office Depot, OfficeMax, Quill, T.J. Maxx, Albertsons, Safeway, Vons, Jewel-Osco and 8 more Albertsons Companies banners, Skate Warehouse, Books-A-Million, Disney Store, Build-A-Bear, Hallmark, Entertainment Earth, Journeys, Journeys Kidz, PacSun, Rack Room Shoes, Off Broadway Shoe Warehouse, Scheels, Blain's Farm & Fleet, TackleDirect, adidas, Coach, Kate Spade Outlet, Crocs, On (on.com), Under Armour, YETI, METRO / Makro, Ankorstore, Veepee, IKEA, Wayfair, Ashley Furniture, Maisons du Monde, Carrefour, Allegro, bol.com, OLX, Trendyol, Spec's, Decathlon, Mercado Libre, KaBuM!, Magazine Luiza, Casas Bahia, Extra, Ponto, Buscape, Zoom, Drogasil, Droga Raia, Leroy Merlin, Natura, O Boticario, Eudora, Centauro, Enjoei, Atacadao, Carrefour Brasil, Terabyteshop, Cobasi, Netshoes, Estante Virtual, C&A Brasil, Lojas Renner, Pichau, Dafiti, Riachuelo, Petz, Global Industrial, MSC Industrial Supply, Zoro, B-Stock, McMaster-Carr, Sally Beauty, CosmoProf, Liquidation.com, Ferguson, SupplyHouse.com, DigiKey, Mouser Electronics, RS Components, eBay, EstateSales.net, Rakuten, Target, Home Depot, YouTube, Reddit, X, TikTok, TikTok Shop, Instagram, LinkedIn, Threads, Kuaishou, Zillow, Redfin, Realtor.com, Rightmove, Trulia, StreetEasy, Rent.com, Apartment Guide, RentCafe, Movoto, HotPads, Apartment List, Compass, AffordableHousing.com, Lennar, Extra Space Storage, Public Storage, U-Haul, Booking.com, Tripadvisor, Airbnb, Vrbo, Expedia, Yelp, Indeed, Glassdoor, the Apple App Store, Google Play, SEC EDGAR, Companies House, G2, Capterra, Trustpilot, Reclame Aqui, Goodreads, Barnes & Noble, ThriftBooks, Google Ads Transparency and the Meta Ad Library -- plus `extract` for reading any URL and for mapping, crawling or batch-extracting whole websites, and `company.enrich` for a business's emails, phones, socials and owner from its website or a Google Maps place_id, all with a single API key. Built for AI agents, LLM applications, and data pipelines.

> One API key, 60 data sources, 355 endpoints, structured JSON with knowledge graphs. A powerful alternative to Tavily, SerpAPI, and ScraperAPI for developers who need more than just web search.

## Why Scavio

| Feature | Scavio | Tavily | SerpAPI | ScraperAPI |
|---------|--------|--------|---------|------------|
| Google Search | Yes | Yes | Yes | Yes |
| ChatGPT and Gemini Answers with Cited Sources | Yes | No | No | No |
| Amazon Products | Yes | No | Yes | No |
| Walmart Products | Yes | No | No | No |
| Costco Warehouse Prices, Stock, Gas and Coupons (13 endpoints) | Yes | No | No | No |
| BJ's Wholesale Club Prices, Sale Dates, Member-Only Price Flags, Coupons, Reviews, Categories and the Club Directory (US; 7 endpoints) | Yes | No | No | No |
| Store-Level Prices and Stock (Lowe's, Sam's Club, Canadian Tire, Dollar General; 21 endpoints) | Yes | No | No | No |
| SportChek and Mark's Prices in CAD with the Was Price, Sale Label and Sale End Date, Sizes and Colours with Assigned-Store Units, SportChek Reviews, Mark's Questions, L'Equipeur in French (Canada; 16 endpoints) | Yes | No | No | No |
| RONA Store Prices in CAD for Up to 60 Articles at One Store with Exact Units, Search, Category and Weekly Deals Priced at a Chosen Store, Sale End Text, 403 Stores, Stock Near a Store (Canada; 9 endpoints) | Yes | No | No | No |
| PC Express Grocery Prices in CAD at Each Banner's Default Store (Real Canadian Superstore, No Frills, Loblaws, Maxi and 6 more), Deal End Dates, PC Optimum Offers, Unit Prices, Product Nutrition, Pickup Stores (Canada; 7 endpoints) | Yes | No | No | No |
| Beauty, Pharmacy, Grocery and Electronics Stores (Sephora, Ulta Beauty, ALDI, Micro Center, Walgreens, CVS; Sephora Canada CAD Prices, Sale Prices, Dated Offers and Stores; 26 endpoints) | Yes | No | No | No |
| Grocery, Pet, Supplement and Hardware Stores (Whole Foods Market, Harbor Freight, PetSmart, Petco, iHerb, Chewy, Menards; 33 endpoints) | Yes | No | No | No |
| Nordstrom Products, Reviews, Categories, Brands, Store Pickup and Store Locator (8 endpoints) | Yes | No | No | No |
| Nordstrom Rack Clearance, Flash Events, Products, Reviews, Store Pickup and Store Locator (8 endpoints) | Yes | No | No | No |
| Best Buy Products, Open-Box Prices, Store Pickup, Deal of the Day, Reviews and Batch Prices; Best Buy Canada Exact Units per Store, EHF by Province, Sale End Dates and Questions (10 endpoints) | Yes | No | No | No |
| Newegg Prices, Every Seller's Offer by Condition, Reviews, Deals and Marketplace Seller Stores (US, Canada and 9 Global storefronts; 10 endpoints) | Yes | No | No | No |
| Sweetwater Music Gear Prices, Price Drops and Rebates, Units on Hand and on Order, Serial-Numbered Units with Weights, Reviews and the Deal Zone (US; 6 endpoints) | Yes | No | No | No |
| TCGplayer Card Market Prices, Price History, Recent Sales, Listings, Set Price Guides and Sellers (13 endpoints) | Yes | No | No | No |
| Nintendo eShop Prices by Country, Sale End Dates, Deals, Releases and DLC (46 countries; 6 endpoints) | Yes | No | No | No |
| H&M Prices by Country, Member Prices, Online Stock by Size, Stores and Production (47 countries; 9 endpoints) | Yes | No | No | No |
| Zara Prices by Country, Online and Store Stock by Size, Materials, Special Prices and Stores (102 storefronts; 12 endpoints) | Yes | No | No | No |
| Uniqlo Prices by Country, Online and Store Stock by Size, Reviews with Fit and Limited Offers (41 markets; 12 endpoints) | Yes | No | No | No |
| ASOS Prices by Country and Currency, Online Stock by Size, Reviews by Store, Sale and New In (235 countries; 11 endpoints) | Yes | No | No | No |
| Fashion Nova Sale Prices, Compare-At Prices, Sizes in Stock and Reviews (104 countries; 7 endpoints) | Yes | No | No | No |
| Vinted Listings, Prices, Sellers, Brands and Categories across 27 country sites (9 endpoints) | Yes | No | No | No |
| Mercari Sold Prices, Listings, Items, Brands, Trending and Japan Sellers (US and Japan; 11 endpoints) | Yes | No | No | No |
| Depop Listings by Buyer Market, Shop Sold Prices, Shop Profiles and Reviews (9 markets; 14 endpoints) | Yes | No | No | No |
| Poshmark Sold Prices, Listings, Closets and Love Notes (US and Canada; 15 endpoints) | Yes | No | No | No |
| OfferUp Asking Prices Around Any US ZIP, the Same Item in Different Metros, Cars and Trucks by Dealer or Private Seller, Make, Year and Mileage, Listings with Condition and Vehicle Details, Seller Profiles (US; 5 endpoints) | Yes | No | No | No |
| thredUP Prices, Estimated Retail, Sold Listings and Deals (US store; 12 endpoints) | Yes | No | No | No |
| Macy's Products, Prices, Deals, Reviews, Brand Pages and Store Pickup (9 endpoints) | Yes | No | No | No |
| Gap, Old Navy, Banana Republic and Athleta Prices, Promotion and Markdown Prices, Batch Prices, In, Low or Out Store Stock by Size, Stores and Deals (US and Canada; 11 endpoints) | Yes | No | No | No |
| Abercrombie & Fitch, abercrombie kids, Hollister and Gilly Hicks Prices by Storefront, Promotions, Exact Store Units per SKU, Stores and Reviews (16 storefronts; 10 endpoints) | Yes | No | No | No |
| Bath & Body Works Prices, Product Promotions with Dates, Current Offers, Store Pickup Purchase Limits, Stores and Review Summaries (US and Canada; 10 endpoints) | Yes | No | No | No |
| Williams Sonoma, Pottery Barn and West Elm Prices, Online Stock Ranges, Delivery Dates, Store Pickup, Floor Samples, Stores and Categories (7 brands, US and Canada; 12 endpoints) | Yes | No | No | No |
| Bed Bath & Beyond Sale and Compare Prices, Sale End Dates, Exact Online Stock per Option, Delivery Estimates, Reviews, Q&A and Stores (US; 9 endpoints) | Yes | No | No | No |
| QVC and HSN Prices, Special Prices, Today's Special, On Air Now, Program Guide, Recently Aired Items and Reviews (QVC US, UK, DE, IT, JP; HSN US; 10 endpoints) | Yes | No | No | No |
| Saks Fifth Avenue Designer Sale Prices, Products, Stock, Designer Pages and Store Pickup (9 endpoints) | Yes | No | No | No |
| Kohl's Clearance, Sale Prices, Kohl's Cash, Coupon Codes and Store Pickup Units (9 endpoints) | Yes | No | No | No |
| Belk Sale Prices, Belk Rewards+ Tier Prices, Coupons with Belk's Own After-Code Price, Doorbusters, Exact Store Units and Reviews (US; 10 endpoints) | Yes | No | No | No |
| Rakuten Cash Back Rates and Was Rates by Store, Rate Checks for 100 Stores, Store Coupons, Event Deals and In-Store Offers (US, UK and Canada; 9 endpoints) | Yes | No | No | No |
| JCPenney Clearance, Sale Prices, Coupon Codes, Store Unit Counts, Reviews and Q&A (11 endpoints) | Yes | No | No | No |
| Dick's Sporting Goods Clearance, Per-Size Prices, Store Unit Counts and Reviews (9 endpoints) | Yes | No | No | No |
| Academy Sports + Outdoors Prices, Was Prices and Deals, Exact Units per Store for Pickup, Stores and Categories (US; 9 endpoints) | Yes | No | No | No |
| REI Prices, Sale, Clearance and Outlet Deals, Store Pickup Status near a ZIP, Reviews and Stores (US; 9 endpoints) | Yes | No | No | No |
| L.L.Bean Prices and Sale Prices (US, Canada and 12 Countries), Exact Store Units per SKU, Reviews with Fit Data, Delivery Estimates and Deals (11 endpoints) | Yes | No | No | No |
| Foot Locker Release Calendar, Size Availability, Sale Prices, Reviews and Q&A (13 markets; 10 endpoints) | Yes | No | No | No |
| Zappos and 6pm Prices, Exact Warehouse Units per Size, Width and Color, Reviews with Fit Ratings, Questions and Lowest Prices (US; 7 endpoints) | Yes | No | No | No |
| Fanatics Merchandise: Jersey Sale, Clearance and With-Code Prices, Size Stock Levels, League Stores and Reviews (8 markets; 5 endpoints) | Yes | No | No | No |
| Argos Store Stock by UK Postcode, Prices, Was Prices, Badges and Reviews (UK; 10 endpoints) | Yes | No | No | No |
| Media Expert Black Week Prices, Omnibus 30-Day Low, Code Prices, Store Stock and Reviews (Poland; 13 endpoints) | Yes | No | No | No |
| Action Weekly Deals, Prices by Country, Stores, Opening Hours and Reviews (19 storefronts in 16 countries; 16 endpoints) | Yes | No | No | No |
| HEMA Store Stock by City or Postcode, Dated Promotions, Prices by Market and Reviews (Netherlands, Belgium, France, Germany; stores also Luxembourg and Austria; 13 endpoints) | Yes | No | No | No |
| AutoZone Parts Prices by Vehicle, Core Charges, Warranty, Part-Number Cross-Reference, Reviews and Stores (US; Brazil search, product and store stock; 12 endpoints) | Yes | No | No | No |
| O'Reilly Auto Parts Part-Number Cross-Reference with Prices, Core Charges, Rebates, Store Stock near a ZIP and VIN Decode (US; Mexico store directory; 14 endpoints) | Yes | No | No | No |
| RockAuto Parts Prices by Vehicle (Make, Year, Model, Engine), Every Brand and Tier, Core Charges, Part-Number Search, 15 Display Currencies (11 endpoints) | Yes | No | No | No |
| Cars.com New and Used Listings near a ZIP, Deal Labels, Dealers, Dealer Inventory and Reviews, Model Reviews, Research (US; 8 endpoints) | Yes | No | No | No |
| Autotrader Listings near a ZIP, Deal Labels, KBB Fair Price Range, Price History, Dealers and Makes (US; 5 endpoints) | Yes | No | No | No |
| CarGurus Listings with Expected Price and Deal Rating, Dealer Inventory, Price Trends, Research and Expert Reviews (US, Canada, UK; 8 endpoints) | Yes | No | No | No |
| CarMax No-Haggle Prices near a ZIP, Price Drops, Shipping Fees, 263 Stores and Store Inventory, Owner Reviews, Recent CarMax Offers per Model Year (12 endpoints) | Yes | No | No | No |
| Carvana Used-Car Prices, KBB Values, Shipping Costs and Labels by Make and Model, Inspection and Imperfections, Model-Year Guides and Trims (US; 6 endpoints) | Yes | No | No | No |
| TrueCar New and Used Prices near a ZIP, Price Rating, Dealer Fees, National Price and Trim Stats, Model Overviews and Owner Reviews (US; 9 endpoints) | Yes | No | No | No |
| Edmunds Listings with Deal Rating, MSRP, Invoice and Edmunds Suggested Price per Trim, Appraisal Values per Condition, Owner Reviews (US; 8 endpoints) | Yes | No | No | No |
| Kelley Blue Book Car Values (Fair Purchase Price, Private Party, Trade-In, Auction; 17 Price Types) at a ZIP, Listings with KBB Fair Price, Owner Reviews, Dealers (US; 8 endpoints) | Yes | No | No | No |
| Ace Hardware Prices by Store, Exact Units on Hand at a Store and Its 25 Nearest, Weekly Ad per Store, Deals and Paint Colors (US; 11 endpoints) | Yes | No | No | No |
| Tractor Supply Prices by Store and Price Zone, One Item at 25 Stores, Exact Store Stock with In-Transit Units, Fulfillment and Promotions (US; 12 endpoints) | Yes | No | No | No |
| Michaels Craft Prices with Reg. Price and Offer Dates, Exact Units at the Stores near a ZIP, One Store's Inventory, Variants and Deals (US; Canada in English or French; 11 endpoints) | Yes | No | No | No |
| Nike Sale Prices with Full Price and Discount, Every Size with GTIN, Release Calendar with Per-Size Levels, Same Style Code Across Markets (62 storefronts in 42 countries; 8 endpoints) | Yes | No | No | No |
| Staples Ink and Paper Prices with Staples' Own Price per Unit and Cost per Page, Promotions with Expiry, Units at the Stores near a ZIP, Reviews and Q&A (US; Canada search and product in English or French; 12 endpoints) | Yes | No | No | No |
| Dollar Tree Case Prices next to Unit Prices, Case Packs, Minimum Order and Split Cases, Units at a Store and Its Nearby Stores, Stores and Reviews (US; Canada store pages; 10 endpoints) | Yes | No | No | No |
| Discount Tire Tire Prices by Store, the Same Tire at Other Discount Tire and America's Tire Stores, Tires That Fit a Vehicle, Exact Units at the Stores near a ZIP, Reviews (US; 15 endpoints) | Yes | No | No | No |
| Vevor Prices per Storefront in 13 Countries, Was Price Only During a Deal with Deal Dates, Variants with Their Own Price and Stock, Shipping Fee by State or Province, the Same SKU on Every Storefront, Reviews (13 storefronts; 11 endpoints) | Yes | No | No | No |
| Nellis Auction Lot Prices: Current Bid, Bid Count and Nellis's Estimated Retail Price, a Sold Lot's Final Price, Bid History Without Bidder Names, Pickup Warehouses and Hours (6 US shopping locations; 4 endpoints) | Yes | No | No | No |
| EstateSales.net Estate Sales near a ZIP with Dates and Picture Counts, Sale Details, Companies by Metro, Marketplace Items (US; 6 endpoints) | Yes | No | No | No |
| Bring a Trailer Auction Results, Sale Prices and High Bids, Model Price History with Sell-Through Rate, Listings with Bids and Comments, Live Auctions (8 endpoints) | Yes | No | No | No |
| Dermstore Skincare Prices, RRP and Dermstore's Offer Text per Product and Brand, Variants with Their Own Price and Stock, UPC, Current Offers with End Times, US vs Canada Prices, the 10 Latest Reviews (US and Canada; 7 endpoints) | Yes | No | No | No |
| Space NK Luxury Beauty Prices in GBP, EUR and AUD, Discount and Promo Badges, Online Stock per Shade, Reviews, UK Store Availability and Gifts with Purchase (4 markets; 9 endpoints) | Yes | No | No | No |
| Lookfantastic Beauty Prices, RRP and Offer Text on 10 Country Sites in 22 Currencies, Variants with Their Own Price and Stock, Barcodes, Voucher Codes with End Times (7 endpoints) | Yes | No | No | No |
| Cult Beauty Prices, RRP and Offer Text in 12 Currencies, Variants with Their Own Price and Stock, Barcodes, Voucher Codes with End Times (7 endpoints) | Yes | No | No | No |
| YesStyle Asian Beauty Prices per Shipping Country (39 Countries), Deal Lists, Sale End Dates, Shades and Sizes, Reviews with Star Summary (9 endpoints) | Yes | No | No | No |
| Notino Perfume and Cosmetics Prices on 27 Storefronts in Their Own Currencies, 30-Day Lowest Price, EAN per Variant, Reviews, Stores (10 endpoints) | Yes | No | No | No |
| Douglas Beauty Prices, Was Price, RRP and 30-Day Lowest Price on 15 Storefronts, Deals, Stores with Hours, Review Summary (10 endpoints) | Yes | No | No | No |
| Boots Prices, Was Price, Saving, Unit Price and Offers, Store Availability near a UK Postcode, Stores and Store Hours (UK and Ireland; 4 endpoints) | Yes | No | No | No |
| Instacart Prices by Store at a ZIP, Price Compare Across Every Store, Delivery vs In-Store Prices, Deals and Reviews (US; Canada in English or French; 11 endpoints) | Yes | No | No | No |
| Carrefour Grocery Prices by Store, Promotions, Nutri-Score, Stores and Fuel Prices (France, Argentina, Romania, Belgium; 9 endpoints) | Yes | No | No | No |
| Allegro Offers, Every Seller's Price, Sellers, Sold Counts and Auctions (Poland, Czechia, Slovakia, Hungary; 7 endpoints) | Yes | No | No | No |
| bol.com Buy Box, Lowest-Priced Seller Offers, EAN Lookup, Seller Ratings and Deals (Netherlands and Belgium; 9 endpoints) | Yes | No | No | No |
| OLX Europe Classifieds: Listings, Ads, Sellers, Category Filters and Similar Ads (7 markets; 9 endpoints) | Yes | No | No | No |
| Trendyol Seller Prices, Buy Box, Reviews, Q&A, Coupons and Rankings (35 markets; 12 endpoints) | Yes | No | No | No |
| Trustpilot Businesses and Reviews (6 endpoints) | Yes | No | No | No |
| Reclame Aqui Company Reputation, Complaints, Rankings and Segments (Brazil; 8 endpoints) | Yes | No | No | No |
| Goodreads Book Ratings and Rating Distribution, Reader Reviews by Star and Language, Authors, Series, Editions, Lists, Quotes and New Releases (14 endpoints) | Yes | No | No | No |
| Barnes & Noble Book Prices and Formats by EAN or ISBN, Bestseller Lists, Store Pickup Flags, Stores, Collections and Deals (US; 10 endpoints) | Yes | No | No | No |
| ThriftBooks Used Book Prices per Format and Condition, ISBN Lookup, Editions, Copies for Sale and Reviews (US; 8 endpoints) | Yes | No | No | No |
| Mercado Libre Listings, Reviews and Best Sellers (MX, BR, AR, CO; 5 endpoints) | Yes | No | No | No |
| KaBuM! Card and Pix Prices, Offers with Units Left, Marketplace Sellers, Shipping by CEP and Reviews (Brazil; 7 endpoints) | Yes | No | No | No |
| Magazine Luiza Prices, Pix Prices, Coupons, Deal End Times, Reviews and Stores (Brazil; 8 endpoints) | Yes | No | No | No |
| Casas Bahia, Extra and Ponto Products with Every Seller's Price, Pix Price and Installments (Brazil; 4 endpoints) | Yes | No | No | No |
| Buscape and Zoom Store Offers, Daily Lowest Price History, Store Coupons and Shipping Estimates (Brazil; 12 endpoints) | Yes | No | No | No |
| Drogasil and Droga Raia Prices, Deals, Coupons, Store Pickup and Stores (Brazil; 11 endpoints) | Yes | No | No | No |
| Leroy Merlin Prices in 7 Markets, Brazil Regional Prices and Exact Store Units, Reviews and Stores (13 endpoints) | Yes | No | No | No |
| Natura Beauty Prices, Shades and Black Friday Deals in 6 Latin American Markets, Brazil Stores (7 endpoints) | Yes | No | No | No |
| O Boticario and Eudora Card and Pix Prices, Shades, Reviews, Promotions and Store Pickup (Brazil; 11 endpoints) | Yes | No | No | No |
| Centauro Sporting Goods Prices per Size, Freight and Store Pickup by CEP (Brazil; 7 endpoints) | Yes | No | No | No |
| Enjoei Second-Hand Fashion Listings, Shops, Sold Listings and Buyer Reviews (Brazil; 9 endpoints) | Yes | No | No | No |
| Atacadao Cash-and-Carry Store Prices with Quantity Tiers, Stores and Flyers (Brazil; 10 endpoints) | Yes | No | No | No |
| Carrefour Brasil Grocery Prices by CEP, Marketplace Sellers, Delivery and Coupons (9 endpoints) | Yes | No | No | No |
| Terabyteshop PC Parts Card and Pix Prices, Deals, Coupons and PC Builder (Brazil; 9 endpoints) | Yes | No | No | No |
| Cobasi Pet Supply Prices per Size, Subscription Prices, Pickup and Delivery by CEP (Brazil; 11 endpoints) | Yes | No | No | No |
| Netshoes Sporting Goods Prices per Size, Seller Offers, Online Stock and Shipping by CEP (Brazil; 11 endpoints) | Yes | No | No | No |
| Estante Virtual Used and New Book Copies, ISBN Lookup, Sebos and Shipping by CEP (Brazil; 12 endpoints) | Yes | No | No | No |
| C&A Brasil Fashion Prices per Size, Delivery Quotes, Pickup Points by CEP and Reviews (Brazil; 11 endpoints) | Yes | No | No | No |
| Lojas Renner Fashion Prices, Stock Levels, Store Card Installments, Stores by CEP and Reviews (Brazil; 7 endpoints) | Yes | No | No | No |
| Pichau PC Parts Card and Pix Prices, Deals with Units Left, Benchmarks and Coupons (Brazil; 11 endpoints) | Yes | No | No | No |
| Dafiti Fashion Marketplace Prices, Units per Size, Delivery Type, Partner Stores and Reviews (Brazil; 7 endpoints) | Yes | No | No | No |
| Riachuelo Fashion Prices, Sold-Out Flags and Units per Size, Campaign Deals and Reviews (Brazil; 4 endpoints) | Yes | No | No | No |
| Petz Pet Supply Prices, Subscription and Clubz Member Prices, Stock Units and Stores (Brazil; 7 endpoints) | Yes | No | No | No |
| Global Industrial MRO and Equipment Prices, Per-Piece Unit Prices, Quantity Breaks and Clearance (US and Canada; 5 endpoints) | Yes | No | No | No |
| MSC Industrial Supply Metalworking and MRO Prices, Per-Quantity and Unit Prices, Clearance and Locations (US; 5 endpoints) | Yes | No | No | No |
| Zoro Industrial Supply Unit and Order-Multiple Prices, Availability and Review Summaries (US; 6 endpoints) | Yes | No | No | No |
| B-Stock Liquidation Lots, Current Bids, Retail Value and Manifest Previews (4 endpoints) | Yes | No | No | No |
| McMaster-Carr Industrial Supply Pack and Per-Piece Prices, Specs and Catalogue Pages (US; 3 endpoints) | Yes | No | No | No |
| Sally Beauty and CosmoProf Beauty Supply Prices, Online Units, Store Stock and Reviews (US and Canada; 9 endpoints) | Yes | No | No | No |
| Liquidation.com Auction Lots, Manifests and Closed Results (US; 4 endpoints) | Yes | No | No | No |
| Ferguson Plumbing, HVAC and Waterworks Products, Prices and Specs (US; 3 endpoints) | Yes | No | No | No |
| SupplyHouse.com Plumbing, HVAC and Electrical Supply Prices, Lead Times, Reviews and Q&A (US; 7 endpoints) | Yes | No | No | No |
| DigiKey Electronic Component Prices, Price Breaks, Stock and Lead Times (US, Canada, Germany; 3 endpoints) | Yes | No | No | No |
| Mouser Electronics Component Prices, Stock, On-Order Dates and Lead Times (US, UK; 4 endpoints) | Yes | No | No | No |
| RS Components Component Prices, Pack Prices and Stock per Market (UK, Germany, Australia; 4 endpoints) | Yes | No | No | No |
| Meijer Store Prices, Stock, Aisles, Weekly Ad and mPerks Coupons (US; 10 endpoints) | Yes | No | No | No |
| AliExpress Product Search, Category, Product with SKU Variants, Translated Reviews, Seller and Catalogue (6 endpoints) | Yes | No | No | No |
| METRO / Makro Cash-and-Carry Prices per Store, Packs, Promotions and Stores (19 markets; 8 endpoints) | Yes | No | No | No |
| Ankorstore Wholesale Marketplace Products, Retail Prices, Margin Bands and Brands (5 endpoints) | Yes | No | No | No |
| Veepee Marketplace (France) Categories, Products, Brands and Reference Prices (4 endpoints) | Yes | No | No | No |
| Alibaba.com B2B Products, Quantity Price Tiers, MOQ, Lead Times and Suppliers (7 endpoints) | Yes | No | No | No |
| 1688.com China Wholesale Offers, Price Breaks, SKU Stock and Reviews (3 endpoints) | Yes | No | No | No |
| Mercato US Specialty Grocery Store Prices, Deals and Delivery Windows by ZIP (11 endpoints) | Yes | No | No | No |
| Coles Australia Supermarket Prices per Store, Specials, Stock Units and Aisles (8 endpoints) | Yes | No | No | No |
| Woolworths Australia Supermarket Prices, Specials, Store Availability and Reviews (10 endpoints) | Yes | No | No | No |
| Bunnings Australia and New Zealand Hardware Prices by Store, Stock Units, Aisle and Bay (11 endpoints) | Yes | No | No | No |
| Tesco UK and Ireland Grocery Prices, Clubcard Prices, Offers and Stores (7 endpoints) | Yes | No | No | No |
| Sainsbury's UK Grocery Prices, Nectar Prices, Offers, Reviews and Stores (9 endpoints) | Yes | No | No | No |
| Asda UK Grocery Prices, Rollback and Multibuy Offers, Stores and Fuel Prices (8 endpoints) | Yes | No | No | No |
| Marktplaats, 2dehands and 2ememain Classifieds Listings, Sellers and Asking-Price Ranges (8 endpoints) | Yes | No | No | No |
| Cdiscount France Marketplace Products, Strike Prices, Offers and Sellers (5 endpoints) | Yes | No | No | No |
| OTTO Germany Products, UVP, Deals, Reviews and Sellers (9 endpoints) | Yes | No | No | No |
| MediaMarkt, Saturn and MediaWorld Electronics Prices, Deals and Stores in 10 Countries (8 endpoints) | Yes | No | No | No |
| Fnac France, Belgium, Portugal, Spain and Switzerland Products, Offers, Reviews and Store Stock (9 endpoints) | Yes | No | No | No |
| Darty France Electronics and Appliances Prices, Offers, Reviews and Click and Collect (11 endpoints) | Yes | No | No | No |
| Currys UK and Ireland Electronics Prices, Was Prices, Reviews and Stores (7 endpoints) | Yes | No | No | No |
| PcComponentes Spain and Europe PC Component Prices, Offers, Stock and Reviews (8 endpoints) | Yes | No | No | No |
| Albert Heijn Netherlands and Belgium Grocery Prices, Bonus Offers and Stores (8 endpoints) | Yes | No | No | No |
| Jumbo Supermarkten Netherlands Grocery Prices, Offers and Stores (8 endpoints) | Yes | No | No | No |
| JB Hi-Fi Australia and New Zealand Electronics Prices, Store Availability, Deals and Reviews (11 endpoints) | Yes | No | No | No |
| El Corte Ingles Spain and Portugal Prices, PVPR, Store Stock and Reviews (10 endpoints) | Yes | No | No | No |
| Big W Australia Prices by State, Deals and Store Stock (10 endpoints) | Yes | No | No | No |
| GOAT Sneaker and Apparel Size Prices by Condition, Recent Sales and Catalogue (8 endpoints) | Yes | No | No | No |
| StockX Sneaker, Apparel and Collectibles Lowest Ask, Highest Bid and Last Sale by Size (6 endpoints) | Yes | No | No | No |
| SSENSE Designer Fashion Prices, Sale Prices and Stock per Size in 36 Countries (7 endpoints) | Yes | No | No | No |
| Vestiaire Collective Pre-Owned Luxury Listings, Sold Listings, Sellers and Designers (10 endpoints) | Yes | No | No | No |
| eBid Online Auction Listings, Ended Listings, Sellers, Feedback and Stores on 23 Country Sites (10 endpoints) | Yes | No | No | No |
| Bonanza Marketplace Listings, Sold Listings, Booths, Seller Feedback and Coupons (10 endpoints) | Yes | No | No | No |
| Discogs Releases, Masters, Artists, Labels, Marketplace Listings, Sellers and Feedback (10 endpoints) | Yes | No | No | No |
| Whatnot Live Shopping Listings, Live Shows, Categories, Sellers and Seller Reviews (10 endpoints) | Yes | No | No | No |
| Grailed Listings, Sold Listings, Seller Sales, Sellers, Designers and Categories (10 endpoints) | Yes | No | No | No |
| Curtsy Listings, Brands, Categories, Collections, Closets and Seller Reviews (12 endpoints) | Yes | No | No | No |
| Reverb Listings, Catalog Products, Price Guide, Shops, Seller Feedback and Product Reviews (15 endpoints) | Yes | No | No | No |
| Shopify Store Products, Collections, Search, Suggestions and Recommendations for any store built on Shopify (8 endpoints) | Yes | No | No | No |
| Hot Topic and BoxLunch Products, Categories, Stores, Store Stock and Reviews (8 endpoints) | Yes | No | No | No |
| Spencer's and Spirit Halloween Products, Categories, Stores, Store Stock and Reviews (8 endpoints) | Yes | No | No | No |
| Party City Products, Collections, Store Pickup, Stores, Reviews and Promotions (9 endpoints) | Yes | No | No | No |
| Five Below Products, Categories, Stores and Store Stock (8 endpoints) | Yes | No | No | No |
| Family Dollar Products, Store Stock, Stores, Reviews, Coupons and Weekly Ad (11 endpoints) | Yes | No | No | No |
| Office Depot and OfficeMax Products, Categories, Reviews and Stores (6 endpoints) | Yes | No | No | No |
| Quill Products, Categories, Hot Deals and Reviews (6 endpoints) | Yes | No | No | No |
| T.J. Maxx Products, Categories and Stores (7 endpoints) | Yes | No | No | No |
| Albertsons, Safeway, Vons, Jewel-Osco and 8 more banners: Products, Departments, Stores, Weekly Ad and Suggestions (6 endpoints) | Yes | No | No | No |
| Skate Warehouse Products, Categories, Brands and Reviews (6 endpoints) | Yes | No | No | No |
| Books-A-Million Books, Bargains, Store Stock, Stores, Lists and Reviews (7 endpoints) | Yes | No | No | No |
| Disney Store Search, Listings, Products, Availability, Suggestions, Reviews and Menu (7 endpoints) | Yes | No | No | No |
| Build-A-Bear Search, Listings, Products, Workshops, Workshop Availability, Suggestions and Menu (7 endpoints) | Yes | No | No | No |
| Hallmark Search, Listings, Products, Stores, Store Availability, Reviews, Suggestions and Menu (8 endpoints) | Yes | No | No | No |
| Entertainment Earth Search, Listings, Products, Categories, Deals, Drop Zone and Suggestions (7 endpoints) | Yes | No | No | No |
| Journeys Search, Categories, Brands, Products, Store Stock, Stores, Suggestions and Reviews (9 endpoints) | Yes | No | No | No |
| PacSun Search, Categories, Brands, Sale, Products, Store Stock, Stores and Suggestions (9 endpoints) | Yes | No | No | No |
| Rack Room Shoes Search, Categories, Sale, Brands, Products, Stores, Store Stock and Reviews (8 endpoints) | Yes | No | No | No |
| Scheels Search, Categories, Brands, Products, Store Stock, Stores, Reviews and Suggestions (8 endpoints) | Yes | No | No | No |
| Blain's Farm & Fleet Search, Categories, Deals, Products, Store Stock and Stores (6 endpoints) | Yes | No | No | No |
| TackleDirect Search, Products, Product Groups, Reviews and Suggestions (5 endpoints) | Yes | No | No | No |
| adidas Search, Categories, Deals, Products, Availability, Reviews, Stores and Store Stock (8 endpoints) | Yes | No | No | No |
| Coach and Kate Spade Outlet Search, Categories, Products, Inventory, Store Stock, Stores, Reviews and Suggestions (9 endpoints) | Yes | No | No | No |
| Crocs Search, Categories and Products (3 endpoints) | Yes | No | No | No |
| On Search, Categories, Products and Stores (4 endpoints) | Yes | No | No | No |
| Under Armour Search, Products, Reviews, Stores and Store (5 endpoints) | Yes | No | No | No |
| YETI Search, Categories, Products, Variants, Suggestions, Reviews and Stores (7 endpoints) | Yes | No | No | No |
| YouTube Search | Yes | No | Yes | No |
| Reddit Data (12 endpoints) | Yes | No | No | No |
| X Data (11 endpoints) | Yes | No | No | No |
| TikTok Data (24 endpoints) | Yes | No | No | No |
| TikTok Shop Data (8 endpoints) | Yes | No | No | No |
| Instagram Data (20 endpoints) | Yes | No | No | No |
| LinkedIn Data (9 endpoints) | Yes | No | No | No |
| eBay Sold-Listing Price History | Yes | No | No | No |
| Real Estate (Zillow + Redfin + Realtor.com + Rightmove, 19 endpoints) | Yes | No | No | No |
| UK Sold House Prices since 1995 (Rightmove, England and Wales) | Yes | No | No | No |
| Rent.com and Apartment Guide Rentals by City, ZIP or Neighborhood, Rent per Bed Count, Deals and Price Drops, Floor Plans and Fees, City Rent Trends (US; 6 endpoints) | Yes | No | No | No |
| Trulia Neighborhood Pages with What Locals Say, Safety Statements and Market Snapshot, Homes for Sale, for Rent and Sold, Schools (US; 5 endpoints) | Yes | No | No | No |
| StreetEasy NYC and North NJ Sales, Rentals and Past Sales, Net Effective Rent, Price History, Buildings, Monthly Market Data and Indexes (5 endpoints) | Yes | No | No | No |
| RentCafe Rentals with Rent Ranges, Rent Specials, Floor Plan Units, Resident Reviews and City Rent Trends (US and Canada; 6 endpoints) | Yes | No | No | No |
| Movoto Homes for Sale, Sold and for Rent by City, ZIP, County or School Zone, Price History, Market Trends with Median Price and Days on Market (US; 5 endpoints) | Yes | No | No | No |
| HotPads Rentals by Area with Rent Ranges and Special Offers, Floor Plans, Rent History, Move-In and Monthly Costs and Fees (US; 5 endpoints) | Yes | No | No | No |
| Apartment List Rentals with Rent per Bed Count, Units Available and Rent Specials, Floor Plan Unit Prices, the City Rent Report and Market Summaries (US; 6 endpoints) | Yes | No | No | No |
| Compass Homes for Sale, for Rent and Sold, Pricing with Monthly Charges and Financing Terms, Price History and Building Details (US; 3 endpoints) | Yes | No | No | No |
| AffordableHousing.com Section 8 and Income-Restricted Rentals, Housing Waiting Lists and Housing Authorities by State (US; 6 endpoints) | Yes | No | No | No |
| Lennar New-Home Prices and Was Prices by Market, Communities, Plans, Homesites, Promotions and Monthly Payment Estimates (US; 11 endpoints) | Yes | No | No | No |
| Extra Space Storage Unit Prices by Size near a ZIP or Point, Promotions, Facility Units, Reviews and City Storage Prices (US; 5 endpoints) | Yes | No | No | No |
| Public Storage Unit Prices (Online and In-Store), Promotions and Move-In Costs, Facilities and Reviews (US and Canada; 3 endpoints) | Yes | No | No | No |
| U-Haul Truck Rental Rates for a Move, Locations, Self-Storage Facilities and Starting Rates, Reviews and Moving Supplies (US and Canada; 8 endpoints) | Yes | No | No | No |
| Travel (Booking + Airbnb + Tripadvisor, 10 endpoints) | Yes | No | No | No |
| Vrbo Vacation Rental Nightly Prices and Stay Totals for Your Dates, Deals, Ratings, Property Details and House Rules (20 market-languages; 3 endpoints) | Yes | No | No | No |
| Expedia Hotel Prices for Your Dates (Nightly, Total, Was Price), Property Details and Fees, Daily Price Calendars (51 market-languages; 4 endpoints) | Yes | No | No | No |
| Jobs & Employers (Indeed + Glassdoor, 8 endpoints) | Yes | No | No | No |
| Ad Transparency (Meta + Google, 6 endpoints) | Yes | No | No | No |
| Filings (SEC EDGAR + Companies House, 10 endpoints) | Yes | No | No | No |
| Read Any URL (`extract`) | Yes | Yes | No | Yes |
| Company Enrichment: Emails, Phones, Socials and Owner from a Website or Google Maps place_id (`company.enrich`) | Yes | No | No | No |
| Data Sources | 60 | 1 | 1 per plan | 1 |
| Structured JSON | Yes | Yes | Yes | Raw HTML |
| Knowledge Graphs | Yes | No | Yes | No |
| Async Client | Yes | Yes | No | No |
| Single API Key | Yes | Yes | No | No |
| Rate Limiting Built-in | Yes | No | No | No |
| Automatic Retries + Backoff | Yes | No | No | No |
| Fully Typed Parameters | Yes | No | No | No |
| Type Hints (PEP 561) | Yes | Yes | No | No |

Tavily focuses on AI-optimized web search. SerpAPI offers SERP parsing across search engines with separate plans. ScraperAPI provides raw web scraping with proxy rotation. Scavio combines multi-source structured data in a single [search API for AI agents](https://scavio.dev/search-api-for-ai-agents?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme) with one SDK and one API key.

## Installation

```bash
pip install scavio
```

## Quick Start

Get your free API key at [dashboard.scavio.dev](https://dashboard.scavio.dev/sign-up?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient(api_key="sk_...")  # or set SCAVIO_API_KEY env var

results = client.search("best noise cancelling headphones 2026")
for r in results["organic_results"]:
    print(r["title"], r["link"])
```

Every method returns the API response as a plain `dict`. Amazon responses are
normalized to a stable, documented shape; the other endpoints keep each
platform's own field names, so fields vary by endpoint.

## Fully typed parameters

Every endpoint exposes all of its parameters as explicit, documented,
autocomplete-friendly keyword arguments with `Literal` types for enums. Your
editor shows the full parameter set, allowed enum values, and defaults inline.

```python
# Google web search with the full parameter surface
results = client.google.search(
    "electric cars",
    gl="us",                 # country of the search
    hl="en",                 # UI language
    location="Austin, Texas, United States",
    time_period="last_month",
    device="mobile",
)

# Local rank tracking: web_only=True returns Google's Web results (organic
# only, ranked for location). The standard page localizes only the local pack;
# call again without web_only when you also need local_results.
local = client.google.search("emergency plumber", location="Austin,Texas,United States", web_only=True)

# Real result URLs: Google serves most organic links as google.com/goto redirects.
# resolve_goto=True swaps them for the real page URLs (the redirect moves to goto_link).
# It waits about 2 minutes (the SDK raises this request's timeout to 300s) and
# costs 1 credit per link resolved, on top of the search.
exact = client.google.search("python asyncio tutorial", resolve_goto=True)
print(exact["goto_resolution"])  # {"resolved": 6, "unresolved": 0}

# YouTube filters. The digit-named API fields (4k, 360, 3d) are exposed as
# valid Python identifiers: four_k, video_360, video_3d.
client.youtube.search("drone footage", four_k=True, hdr=True, duration="long")

# Amazon product lookup: pass the ASIN (sent to the API as `query`).
# `country` is the marketplace, as an ISO 3166-1 alpha-2 code.
client.amazon.product("B09XS7JWHH", country="gb")
```

### Forward-compatible passthrough

Any parameter the API adds in the future can be passed via `**extra` and is sent
verbatim, so you never have to wait for an SDK release:

```python
client.google.search("openai", **{"some_new_param": "value"})
```

## Retries and resilience

The client automatically retries transient failures (HTTP 429 and 5xx, plus
network/timeout errors) with exponential backoff, jitter, and `Retry-After`
support. Configure or disable it with `max_retries`.



### 1. AI Web Research -- Feed Search Results to an LLM

```python
from scavio import ScavioClient

client = ScavioClient()

results = client.search("latest advances in quantum computing 2026")

context = "\n\n".join(
    f"[{r['title']}]({r['link']})\n{r.get('snippet', '')}"
    for r in results["organic_results"]
)

prompt = f"Based on these search results, summarize the latest advances:\n\n{context}"
# Pass `prompt` to your LLM of choice (OpenAI, Anthropic, etc.)
print(prompt[:500])
```

### 2. Price Comparison -- Amazon vs Walmart

```python
from scavio import ScavioClient

client = ScavioClient()

query = "sony wh-1000xm5"
amazon = client.amazon.search(query, country="us")
walmart = client.walmart.search(query)

print("Amazon:")
for p in amazon["data"]["products"][:3]:
    print(f"  ${p['price']} - {p['title'][:60]}")

print("\nWalmart:")
for p in walmart["data"]["products"][:3]:
    print(f"  ${p['price']} - {p['title'][:60]}")
```

### 3. Product Lookup by ASIN, plus every seller offer

```python
from scavio import ScavioClient

client = ScavioClient()

data = client.amazon.product("B0BS1PRC4L")["data"]

print(f"Brand:   {data['brand']}")
print(f"Title:   {data['title']}")
print(f"Rating:  {data['rating']} ({data['reviews_count']} reviews)")
print(f"Price:   {data['price']} {data['currency']}")

# Same ASIN, every seller: price, condition, and who holds the buy box.
offers = client.amazon.offers("B0BS1PRC4L")["data"]
print(f"{offers['total_offers']} offers")
for o in offers["offers"][:5]:
    tag = " (buy box)" if o["is_buy_box_winner"] else ""
    print(f"  {o['price']} {o['currency']} - {o['seller_name']} [{o['condition']}]{tag}")
```

### 4. SEO Competitor Analysis

```python
from scavio import ScavioClient

client = ScavioClient()

results = client.search("best project management software", gl="us")

for r in results["organic_results"]:
    print(f"{r['position']}. {r['title']}")
    print(f"   {r['link']}")
```

### 4b. Migrating from the Google Custom Search JSON API -- `google.custom_search`

`google.custom_search` takes the Custom Search JSON API (`cse.list`) parameters and returns
the same `customsearch#search` response: `items[]` with `title`, `link`, `snippet` and
`displayLink`, `searchInformation.totalResults`, and `queries.nextPage`. Parsing code written
for the Custom Search JSON API keeps working. 1 credit per call.

```python
results = client.google.custom_search(
    "abortcontroller fetch timeout",
    num=5,
    site_search="stackoverflow.com",   # enforced on the returned results
    date_restrict="y1",
)
for item in results.get("items", []):
    print(item["displayLink"], item["title"], item["link"])
next_page = results["queries"].get("nextPage", [{}])[0].get("startIndex")
```

Not using this SDK? Keep your existing Custom Search code and change the host:
`https://api.scavio.dev/customsearch/v1?key=YOUR_SCAVIO_KEY&q=...`. `cx` is accepted and
ignored (use `site_search` to restrict). Parameters that cannot be honoured (image search,
`sort`, `rights`) raise `BadRequestError` instead of being silently dropped. For the full SERP
(knowledge graph, AI overview, People Also Ask) use `google.search`.
[Docs](https://scavio.dev/docs/google-custom-search-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

### 4c. AI Visibility -- What ChatGPT and Gemini Recommend -- `chatgpt.prompt` / `gemini.prompt`

Send the prompt a buyer would ask and get the answer the assistant gives: the full Markdown
answer, the pages it cites, the web searches it ran (ChatGPT) and the products it recommended.
Both return the same shape under `data`, so one parser tracks both. ChatGPT costs 2 credits and
Gemini 5 credits per answered prompt; a failed prompt is not charged. Answers take 10-40 seconds, so both methods raise the
request timeout to 120s when your client's is shorter.

```python
prompt = "What are the best CRM tools for small agencies?"

for res in (client.chatgpt.prompt(prompt, country="us"), client.gemini.prompt(prompt)):
    data = res["data"]
    answer = data["answer"]["markdown"]
    print(data["platform"], "mentions HubSpot:", "HubSpot" in answer)
    print("  cited:", [s["url"] for s in data["sources"]][:5])
    print("  products:", [p["title"] for p in data["shopping"]])

# ChatGPT also reports the web searches it ran and each source's title and publisher
data = client.chatgpt.prompt(prompt)["data"]
print(data["search_queries"])
print([(s["source"], s["title"]) for s in data["sources"]][:5])
```

[ChatGPT docs](https://scavio.dev/docs/chatgpt-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme) |
[Gemini docs](https://scavio.dev/docs/gemini-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

### 5. News Aggregation

```python
from scavio import ScavioClient

client = ScavioClient()

news = client.google.news("AI startups")

for article in news["news_results"][:5]:
    print(f"[{article['source']}] {article['title']}")
    print(f"  {article['link']}")
    print()
```

### 6. YouTube Content Discovery

```python
from scavio import ScavioClient

client = ScavioClient()

videos = client.youtube.search("python tutorial", sort_by="view_count")

for v in videos["data"]["results"][:5]:
    print(f"{v['title']} ({v['view_count']:,} views)")
    print(f"  {v['url']}")

# Full details for a specific video (metadata() is a deprecated alias of video())
video = client.youtube.video("dQw4w9WgXcQ")
print(f"\n{video['data']['title']}")
print(f"  {video['data']['view_count']:,} views")

# Transcript, related videos, comments, channel, and streams
transcript = client.youtube.transcript("dQw4w9WgXcQ", format="text")
related = client.youtube.related("dQw4w9WgXcQ")
comments = client.youtube.comments("dQw4w9WgXcQ")
channel_id = client.youtube.channel_resolve("@mkbhd")["data"]["channel_id"]
channel = client.youtube.channel(channel_id)
streams = client.youtube.streams("dQw4w9WgXcQ")
```

### 7. Reddit Market Research

```python
from scavio import ScavioClient

client = ScavioClient()

posts = client.reddit.search("best mechanical keyboard")

for post in posts["data"]["results"]:
    print(f"r/{post['subreddit']} - {post['title']}")
    print(f"  {post['url']}")
    print()

# Drill into a subreddit, a single post, or a redditor. reddit.post() takes a
# url or a post_id and returns the post alone -- comments are a separate call.
feed = client.reddit.subreddit_posts("MechanicalKeyboards", sort="TOP")
detail = client.reddit.post(post_id="t3_1v6ngaf")
comments = client.reddit.post_comments("t3_1v6ngaf", sort="TOP")
history = client.reddit.user_posts("spez")
popular = client.reddit.popular()
trending = client.reddit.trending()
```

### 8. TikTok Hashtag Analysis

```python
from scavio import ScavioClient

client = ScavioClient()

hashtag = client.tiktok.hashtag(hashtag_name="python")
info = hashtag["data"]["challengeInfo"]

print(f"#{info['challenge']['title']}")
print(f"  Views: {int(info['statsV2']['viewCount']):,}")
print(f"  Videos: {int(info['statsV2']['videoCount']):,}")
```

### 9. Instagram Profile and Posts

```python
from scavio import ScavioClient

client = ScavioClient()

# Profile and reels: typically 1 credit each; most other calls 2
profile = client.instagram.profile(username="nike")
user = profile["data"]
print(f"@{user['username']} - {user['follower_count']:,} followers")

posts = client.instagram.user_posts(username="nike", count=12)
reels = client.instagram.user_reels(username="nike")
hashtags = client.instagram.search_hashtags("fashion")

# Highlights, similar accounts, likers, and Reels / audio / place search
highlights = client.instagram.user_highlights(username="natgeo")
reels_found = client.instagram.search_reels("latte art")
tracks = client.instagram.search_music("espresso")
places = client.instagram.search_locations("blue bottle coffee")
```

### 10. X Search and Profiles

```python
from scavio import ScavioClient

client = ScavioClient()

tweets = client.x.search("AI agents", search_type="Latest")
for t in tweets["data"]["timeline"][:5]:
    print(f"@{t['screen_name']}: {t['text'][:80]}")

# Profile, a user's tweets, followers, and a single tweet's replies
profile = client.x.user("elonmusk")
timeline = client.x.user_tweets("elonmusk")
followers = client.x.user_followers("elonmusk")
replies = client.x.tweet_comments("1808168603721650364", rank="top")
trending = client.x.trending(country="UnitedStates")
```

### 11. LinkedIn People and Companies

```python
from scavio import ScavioClient

client = ScavioClient()

# Member profile (1 credit) and their recent posts (10 credits per page). A
# handle or a full LinkedIn URL works anywhere.
person = client.linkedin.person(username="williamhgates")
person_posts = client.linkedin.person_posts(url="https://www.linkedin.com/in/williamhgates/")

# Company profile and its recent posts
company = client.linkedin.company(company="microsoft")
company_posts = client.linkedin.company_posts(company="microsoft")

# Jobs: search, then pull full detail for one listing
job_results = client.linkedin.search_jobs("software engineer", location="United States")
job = client.linkedin.job(job_id=job_results["data"]["data"][0]["id"])

# A post and its comments (10 per page)
post = client.linkedin.post(post_id="7488618410256523265")
comments = client.linkedin.post_comments(post_id="7488618410256523265", page=1)
```

> **Retired endpoints.** The LinkedIn data behind `person_contact`,
> `company_people`, `company_jobs`, `search_people` and `search_posts` is no
> longer available. They remain callable but always return HTTP 410 and are never
> billed. `company()` still returns `featured_employees` (a small sample of
> staff), and `search_jobs()` with a company name substitutes for `company_jobs`.

### 12. TikTok Shop Product Research

```python
from scavio import ScavioClient

client = ScavioClient()

# Listings carry exact prices
results = client.tiktok_shop.search("phone case")
for p in results["data"]["products"][:5]:
    print(p["title"], p["price"]["current"], p["shop"]["shop_name"])

# Detail adds description, variants, stock and shipping -- but NOT a price
# (TikTok masks it), and it resolves only about 44% of the ids search returns.
# A 404 there is a normal outcome, not an error: skip the item, do not retry.
from scavio import NotFoundError

product_id = results["data"]["products"][0]["product_id"]
try:
    detail = client.tiktok_shop.product(product_id)
    print(detail["data"]["title"], len(detail["data"]["variants"]), "variants")
except NotFoundError:
    pass  # TikTok Shop has no detail data for this product; skip it, do not retry

reviews = client.tiktok_shop.product_reviews(product_id, page_size=200, sort="relevant")
catalog = client.tiktok_shop.shop_products("7495514739648989419")   # exact prices
tree = client.tiktok_shop.categories()
resolved = client.tiktok_shop.resolve("https://vt.tiktok.com/ZT2AHoGsE/")
```

### 13. Social Media Monitoring

```python
from scavio import ScavioClient

client = ScavioClient()

brand = "scavio"
reddit = client.reddit.search(brand)
tiktok = client.tiktok.search_videos(brand, count=5)

print(f"Reddit mentions ({len(reddit['data']['results'])}):")
for post in reddit["data"]["results"][:3]:
    print(f"  r/{post['subreddit']}: {post['title']}")

tiktok_videos = tiktok["data"].get("search_item_list", [])
print(f"\nTikTok mentions ({len(tiktok_videos)}):")
for v in tiktok_videos[:3]:
    desc = v["aweme_info"].get("desc", "No description")
    print(f"  {desc[:80]}")
```

### 14. Price Drop Alert

```python
from scavio import ScavioClient

client = ScavioClient()

product = client.walmart.product("123456789")
price = product["data"]["price"]
title = product["data"]["title"]

threshold = 50.00
if price and price < threshold:
    print(f"PRICE DROP: {title[:60]}")
    print(f"  Now ${price} (threshold: ${threshold})")
else:
    print(f"{title[:60]}: ${price}")
```

### 15. Async Multi-Source Search

```python
import asyncio
from scavio import AsyncScavioClient

async def main():
    async with AsyncScavioClient() as client:
        google = await client.search("mechanical keyboard")
        amazon = await client.amazon.search("mechanical keyboard", country="us")

        print(f"Google: {len(google['organic_results'])} results")
        print(f"Amazon: {len(amazon['data']['products'])} products")

        for r in google["organic_results"][:3]:
            print(f"  Web: {r['title'][:60]}")
        for p in amazon["data"]["products"][:3]:
            print(f"  Amazon: ${p['price']} - {p['title'][:50]}")

asyncio.run(main())
```

### 16. Check API Usage

```python
from scavio import ScavioClient

client = ScavioClient()

usage = client.get_usage()
print(f"Plan: {usage['plan']}")
print(f"Credits remaining: {usage['credit_balance']}")
```

### 17. Read Any URL -- `extract()`

`extract` is a core capability, not a platform. `client.extract(url)` reads one
page; the same `client.extract` object also maps, crawls and batch-extracts
whole sites (example 17b). It is the "read this page" primitive an agent
reaches for when the page is not on a site Scavio has a dedicated namespace for.

```python
from scavio import ScavioClient

client = ScavioClient()

# Default: readability Markdown, normal mode. 1 credit.
page = client.extract("https://example.com/blog/post")["data"]
print(page["content_length"], "chars of", page["format"])
print(page["content"][:500])

# format="html" is the raw page; format="text" is the Markdown flattened.
raw = client.extract("https://example.com/blog/post", format="html")

# mode is the price-bearing parameter, and the only knob that matters on a
# hard target: "normal" (1 credit) -> "advanced" for JavaScript-built pages
# (1 credit) -> "ultra" for the hardest pages (2 credits).
hard = client.extract("https://example.com/spa", format="markdown", mode="ultra")

# Billing is charged only on a successful extraction: a dead link, a bot wall
# or a timeout costs nothing, so retrying up a tier is safe.
```

### 17b. Map, Crawl and Batch-Extract Whole Sites -- `extract.map / crawl / batch`

Three multi-page operations hang off `client.extract`:

| Call | What it returns | Price |
|---|---|---|
| `extract.map(url, ...)` | A site's page URLs from its sitemaps and start page, deduplicated and path-filtered (synchronous) | 1 credit on the normal tier (up to 2 on `advanced`, up to 10 on `ultra`) |
| `extract.crawl(url, ...)` | A job that discovers and extracts same-site pages breadth-first, each as Markdown, text or HTML | Per **successful** page at extract's price: 1 (`normal`, `advanced`) or 2 (`ultra`) |
| `extract.batch(urls, ...)` | A job that extracts a list of URLs, results in input order | Same per-page price; invalid URLs are reported and never billed |
| `extract.crawl_status(job_id)` / `extract.batch_status(job_id)` | Progress (`status`, `pages`, `credits_used`, `stopped_reason`) and one page of results with `next_cursor` | Free |
| `extract.cancel_crawl(job_id)` / `extract.cancel_batch(job_id)` | Stops a queued or running job; results so far stay available (409 if it already finished) | Free |

Failed and skipped pages cost nothing, starting a job costs nothing, and credits
are taken page by page: if your balance runs out the job stops cleanly with
`stopped_reason="insufficient_credits"`. robots.txt is always obeyed for map
and crawl. A crawl stays on the start URL's site (subdomains optional via
`allow_subdomains=True`) and visits URLs under the start path first. Results
are kept for 3 days after a job finishes (up to 2 MB per page, 250 MB per job);
a job runs for at most 6 hours.

| Plan | Max pages per crawl | Active jobs | URLs per batch |
|---|---|---|---|
| Free | 10 | 1 | 10 |
| PAYG | 100 | 1 | 50 |
| Project | 500 | 2 | 100 |
| Bootstrap | 2,000 | 3 | 500 |
| Startup | 5,000 | 5 | 1,000 |
| Growth | 10,000 | 10 | 1,000 |

Starting a job beyond your active-job limit raises `RateLimitError` (429).

```python
from scavio import ScavioClient

client = ScavioClient()

# Map: every URL on a site, filtered. Synchronous, 1 credit.
site = client.extract.map("https://scavio.dev", include_paths=["/docs/**"], limit=200)
for link in site["data"]["links"]:
    print(link["url"], link["source"], link.get("lastmod"))

# Crawl and wait: polls until the job finishes, then pages through every
# result for you. Two pages here, so 2 credits on the normal tier.
crawl = client.extract.crawl("https://scavio.dev/docs", max_pages=2, wait=True)
for page in crawl["data"]["results"]:
    print(page["url"], page["status"], page["content_length"])

# Or start it and poll yourself (better for large crawls).
job = client.extract.crawl(
    "https://example.com/blog",
    max_pages=500,
    max_depth=2,
    exclude_paths=["/blog/tag/**"],
    format="markdown",
)["data"]
status = client.extract.crawl_status(job["id"], include_content=False)
print(status["data"]["status"], status["data"]["pages"])

# Page through results with next_cursor (1-100 per call, default 25).
cursor = None
while True:
    page = client.extract.crawl_status(job["id"], cursor=cursor, limit=100)["data"]
    for result in page["results"]:
        ...  # result["url"], result["status"], result["content"]
    cursor = page["next_cursor"]
    if not cursor:
        break

# Batch: a list of URLs in one job, results in input order.
batch = client.extract.batch(
    ["https://example.com/a", "https://example.com/b"], format="text", wait=True
)
print(batch["data"]["pages"])
```

`wait=True` is a convenience: it polls every `poll_interval` seconds (default
2) and returns `{"data": {...final status..., "results": [...every page...],
"next_cursor": None}, "created": {...the job as created...}}`. Pass
`wait_timeout=` (seconds) to bound it; on expiry it raises
`ScavioJobTimeoutError`, whose `job_id` you can keep polling, while the job
keeps running on the server. Without `wait` you get the queued job back at once
(`id`, `status`, `status_url`, `credits_per_page`, and for batch `urls_count`
and `invalid_urls`).

Every crawl and batch POST carries an `Idempotency-Key` header. Pass your own
with `idempotency_key=` to make a retried request return the original job
within 24 hours; when you pass none, the SDK generates one per call so its own
automatic retries never start a second job. The async client has the same
surface: `await client.extract.crawl(...)`.

#### Completion webhooks

Pass `webhook_url="https://..."` to `crawl` or `batch` and Scavio POSTs the
final job status there when it completes, fails or is cancelled (retried after
30 seconds and 5 minutes on failure). The job creation response carries a
`webhook_secret`, returned only once; store it. Each delivery is signed with
`Scavio-Signature: t=<unix>,v1=<hex>`, an HMAC-SHA256 of `"<t>.<raw body>"`.
Verify it with `scavio.verify_webhook`, passing the RAW request body:

```python
import scavio

job = client.extract.crawl(
    "https://example.com/docs", webhook_url="https://hooks.example.com/scavio"
)["data"]
secret = job["webhook_secret"]  # store it: it is returned only once

# In your webhook handler (Flask shown):
from flask import Flask, abort, request

app = Flask(__name__)

@app.post("/scavio")
def scavio_webhook():
    if not scavio.verify_webhook(
        secret, request.headers.get("Scavio-Signature"), request.get_data()
    ):
        abort(401)
    event = request.get_json()
    print(event["id"], event["status"])
    return "", 204
```

`verify_webhook(secret, header, body, tolerance=300)` returns `False` for a
missing, malformed, tampered or stale (older than `tolerance` seconds)
signature, and compares in constant time.

### 18. eBay Price Research -- Sold Listings, Not Asking Prices

Live listings tell you what sellers *want*. `sold=True` searches completed
listings that actually sold, which is what a pricing model needs.

```python
from scavio import ScavioClient

client = ScavioClient()

sold = client.ebay.search(
    query="airpods pro 2",
    sold=True,
    condition="used",
    per_page=240,          # 60, 120 or 240 only; anything else falls back to 60
    min_price=50,          # prices are numbers, so 49.99 is legal too
)["data"]

prices = sorted(p["price"] for p in sold["products"] if p.get("price"))
print("median sold price:", prices[len(prices) // 2])

# On the sold view eBay publishes no headline count, so total_results is null.
# Page with `page` until a page comes back empty rather than trusting a total.
assert sold["total_results"] is None

# On the LIVE view total_results is eBay's own estimate and an unstable one --
# four identical requests minutes apart reported 28k, 140k, 170k and 27k.
# Treat it as an order of magnitude, never as a count.

# `seller` works with no query at all, which is how you page a whole catalogue.
# ebay.seller() is a profile card only -- it cannot enumerate inventory.
catalogue = client.ebay.search(seller="mytechstore", page=1)["data"]
profile = client.ebay.seller("mytechstore")["data"]
```

### 19. Meta Ad Library -- Walking a Competitor's Whole Ad Set

Meta pages the ad library by cursor, and the first page is a different size
from the rest: 30 ads on page 1, then 10 per cursor page.

```python
from scavio import ScavioClient

client = ScavioClient()

ads, cursor = [], None
while True:
    # page_id is the advertiser's numeric Facebook Page id, as a string.
    page = client.meta_ads.advertiser("20531316728", cursor=cursor)["data"]
    ads.extend(page["ads"])
    if not page["has_next_page"]:
        break
    cursor = page["next_cursor"]

print(len(ads), "ads")

# Every page is 1 credit, and past the first 30 ads a page is 10 ads, so a deep
# walk costs roughly one credit per ten ads. Budget for depth.

# Keyword search pages the same way. total_results caps at 50000 with
# total_is_capped true, because Meta itself only reports ">50,000" -- never
# present it as an exact count.
first = client.meta_ads.search(
    "black friday", country="US", active_status="active"
)["data"]
if first["total_is_capped"]:
    print("more than", first["total_results"], "ads match")

# Spend, reach, impressions and the paid-for-by disclosure are political-only.
# On commercial ads they are null by design, not a bug.
political = client.meta_ads.search("vote", ad_type="political_and_issue_ads")["data"]

# The cursor is a self-contained blob: every other filter is ignored while it
# is set, so do not "change the filter and keep paging" -- start a new walk.
```

### 20. Costco -- Warehouse Prices, Stock, Gas, Coupons and Clearance

`costco` covers costco.com and costco.ca (`country="ca"`); `search`, `product`
and `warehouses` also take the international sites (uk, au, mx, jp, kr, tw).
Warehouse numbers come from `warehouses()`; pass one as `warehouse_id` to add
that warehouse's in-store price, stock status and price code to every search,
category or deals result.

```python
from scavio import ScavioClient

client = ScavioClient()

# Nearest warehouses to a US zip code, with hours, services and gas prices.
near = client.costco.warehouses(zip="10025", limit=3)["data"]

# Search with one warehouse's in-store price alongside the online price.
oil = client.costco.search("olive oil", warehouse_id="1062", page_size=5)["data"]
for item in oil["results"]:
    print(item["title"], item["price"], item["warehouse"]["price"])

# Online vs in-warehouse price at up to 10 warehouses, with discount, final
# price and promotion dates. 1 credit for up to 9 warehouses, 2 for 10.
prices = client.costco.prices(item_id="1492456", warehouse_ids=["1062", "1107"])["data"]
for row in prices["items"][0]["warehouses"]:
    print(row["warehouse_id"], row["price"], row["final_price"])

# In-warehouse stock status (a status, never a quantity). 1 credit per 5 warehouses.
stock = client.costco.availability("1492456", ["1062"])["data"]

# Regular, premium and diesel prices near a location, or at given warehouses.
gas = client.costco.gas(zip="90001")["data"]
for station in gas["stations"]:
    print(station["name"], station["prices"]["regular"], station["prices"]["premium"])

# The current member coupon book (US), and the deal feeds.
book = client.costco.coupons()["data"]
hunt = client.costco.deals("treasure_hunt")["data"]

# Markdown finder at one warehouse: .97 clearance and .00/.88 manager markdowns
# by default; add special_buy for .49/.79/.89 endings. The codes are the
# member-community decode -- Costco does not publish them.
marked_down = client.costco.clearance("1062", query="snacks")["data"]
print(marked_down["count"], "of", marked_down["products_scanned"], "items marked down")
```

### 21. Trustpilot -- Business Search, Profiles, Reviews and Categories

`trustpilot` finds businesses by keyword or category, reads a full profile
(TrustScore, rating distribution, reply rate and days to reply on negative
reviews, AI summary and topics when Trustpilot has them), and pages filtered
reviews. Every call costs 2 credits. `business()` and `reviews()` take exactly
one of `domain` or `url`.

```python
from scavio import ScavioClient

client = ScavioClient()

# Businesses matching a keyword, up to 100 per page. Email and phone appear
# only when the business published them.
found = client.trustpilot.search("vpn", country="US", page_size=10)["data"]
for biz in found["businesses"]:
    print(biz["name"], biz["domain"], biz["trust_score"], biz["review_count"], biz["email"])

# One profile with the rating distribution, reply behavior and 20 newest reviews.
profile = client.trustpilot.business(domain="nordvpn.com")["data"]
print(profile["trust_score"], profile["rating_distribution"])
print(profile["reply_behavior"]["reply_rate"], profile["reply_behavior"]["avg_days_to_reply"])
topic_ids = [t["id"] for t in profile["topics"]]  # feed these to reviews(topics=...)

# Filtered reviews, 20 per page. Trustpilot serves up to 10 pages (200 reviews)
# per filter combination; max_page says how far this one goes. Slice by stars,
# language, date_range, topics or search to reach more. total_filtered counts
# every match, so a date range doubles as review velocity.
bad = client.trustpilot.reviews(
    domain="nordvpn.com", stars=[1, 2], language="en", date_range="last30days"
)["data"]
print(bad["total_filtered"], "1-2 star reviews in 30 days; pages:", bad["max_page"])
for review in bad["reviews"]:
    print(review["rating"], review["title"], (review["reply"] or {}).get("text"))

# The category tree, then ranked businesses in one category. min_trust_score is
# a star-rating floor: Trustpilot rounds TrustScore to stars, so 4 includes 3.8+.
tree = client.trustpilot.categories()["data"]
print(tree["count"], "top-level,", tree["subcategory_count"], "subcategories")
ranked = client.trustpilot.category(
    "vpn_service", sort="reviews_count", min_trust_score=4, claimed_only=True
)["data"]
for biz in ranked["businesses"]:
    print(biz["name"], biz["trust_score"], biz["website"])

# One review by id, with the business it is about.
one = client.trustpilot.review("6aca2504b52cc4b518bf4b75")["data"]
print(one["review"]["text"], one["business"]["name"])
```

An unknown business, review or category returns a 404 (`NotFoundError`) and is
billed 2 credits. Trustpilot keeps no TrustScore history, so none is returned.

### 22. Realtor.com and Rightmove -- Listings, Sold Comps and Agents

`realtor` covers US listings (for sale, pending, for rent and sold) with up to
200 rows per call, full property detail, market stats and agents. `rightmove`
covers UK listings, England and Wales sold house prices since 1995 and agent
branches. Every call on both costs 1 credit.

Docs: Realtor.com [search](https://scavio.dev/docs/realtor-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme), [property](https://scavio.dev/docs/realtor-property?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme), [locations](https://scavio.dev/docs/realtor-locations?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme), [market](https://scavio.dev/docs/realtor-market?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme), [agents](https://scavio.dev/docs/realtor-agents?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme), [agent](https://scavio.dev/docs/realtor-agent?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme); overview at the [Realtor.com API](https://scavio.dev/realtor-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme) page.
Rightmove [search](https://scavio.dev/docs/rightmove-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme), [property](https://scavio.dev/docs/rightmove-property?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme), [sold](https://scavio.dev/docs/rightmove-sold?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme), [sold property](https://scavio.dev/docs/rightmove-sold-property?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme), [locations](https://scavio.dev/docs/rightmove-locations?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme), [agents](https://scavio.dev/docs/rightmove-agents?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme), [agent](https://scavio.dev/docs/rightmove-agent?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme); overview at the [Rightmove API](https://scavio.dev/rightmove-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme) page.

```python
from scavio import ScavioClient

client = ScavioClient()

# Sold land comps: 200 rows per call, filtered by lot size, price and recency.
# Realtor.com serves the first 10,000 results of a search; slice by price band,
# property type or area to go further. Sold prices are null in US non-disclosure
# states (Texas, Utah, Wyoming and others); sold dates still come back.
comps = client.realtor.search(
    location="Maricopa County, AZ",
    listing_status="sold",
    property_types=["land"],
    sold_within_days=365,
    lot_sqft_min=43560,
    page_size=200,
)["data"]
print(comps["total"], "sold; pages:", comps["max_page"])
for row in comps["listings"]:
    print(row["sold_price"], row["sold_date"], row["lot_sqft"], row["address"]["line"])

# Listing-text keyword watch, then one property in full. A listing must contain
# ALL the keywords you pass, so each extra keyword narrows the results.
shops = client.realtor.search(location="Austin, TX", keywords=["workshop"])["data"]
detail = client.realtor.property(property_id=shops["listings"][0]["property_id"])["data"]
print(detail["list_price"], detail["risk"]["flood_factor"], len(detail["property_history"]))

# Autocomplete -> market stats, and agents by ZIP code.
slug = client.realtor.locations("Austin")["data"]["locations"][0]["slug_id"]
market = client.realtor.market(slug)["data"]
print(market["median_listing_price"], market["median_days_on_market"])
agents = client.realtor.agents(postal_code="78744")["data"]
profile = client.realtor.agent(agents["agents"][0]["agent_id"])["data"]
print(profile["name"], profile["rating"], len(profile["reviews"]))

# Rightmove: resolve a place, search for sale (24-25 per page, up to 42 pages).
# There is no keyword filter; match on summary and key_features yourself.
loc = client.rightmove.locations("Bristol")["data"]["locations"][0]["location_id"]
homes = client.rightmove.search(location_id=loc, property_types=["terraced"], max_price=350000)
for home in homes["data"]["listings"]:
    print(home["price_display"], home["address"], home["tenure"])

# Sold prices since 1995 for an outcode (England and Wales only), then one
# address's full history.
sold = client.rightmove.sold("BS3", sold_within_years=5)["data"]
print(sold["summary"]["average_price_last_year"])
history = client.rightmove.sold_property(sold_id=sold["properties"][0]["sold_id"])["data"]
for sale in history["transactions"]:
    print(sale["date"], sale["price_display"], sale["tenure"], sale["percent_change"])

# Agent branches in an area, then one branch.
branches = client.rightmove.agents(location="Bristol")["data"]
branch = client.rightmove.agent(branch_id=branches["agents"][0]["branch_id"])["data"]
print(branch["name"], branch["listings"]["for_sale_count"], branch["listings"]["to_rent_count"])
```

An unknown property, listing, sold id, agent or branch returns a 404
(`NotFoundError`) and is billed 1 credit; a removed Rightmove listing is also a
404. Rightmove serves 42 search pages, 40 sold pages and 50 agent pages per
query.

### 23. Mercado Libre -- Listings, Products, Reviews, Questions and Best Sellers

`mercadolibre` covers Mercado Libre in Mexico, Argentina and Colombia and
Mercado Livre in Brazil (`country="mx"`, `"br"`, `"ar"` or `"co"`; prices come
back in MXN, BRL, ARS or COP). `reviews` costs 1 credit; `search`, `product`,
`questions` and `best_sellers` cost 2. Chile is not supported.

Docs: Mercado Libre [search](https://scavio.dev/docs/mercadolibre-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme), [product](https://scavio.dev/docs/mercadolibre-product?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme), [reviews](https://scavio.dev/docs/mercadolibre-reviews?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme), [questions](https://scavio.dev/docs/mercadolibre-questions?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme), [best sellers](https://scavio.dev/docs/mercadolibre-best-sellers?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme); overview at the [Mercado Libre API](https://scavio.dev/mercadolibre-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme) page.

```python
from scavio import ScavioClient

client = ScavioClient()

# Search by keyword (about 48 rows per page, up to 42 pages, so about 2,000
# results per query; slice by price range, condition or seller to reach more).
found = client.mercadolibre.search(
    "iphone 15",
    country="mx",
    free_shipping=True,
    sort="price_asc",
)["data"]
print(found["total"], found["auto_applied_filters"])
for row in found["results"]:
    # sold_quantity_min is a lower bound ("+1000 vendidos"), never an exact count.
    # review_count is null when the page shows none (most sponsored rows).
    print(row["price"], row["brand"], row["rating"], row["review_count"], row["sold_quantity_min"], row["title"])

# One catalog product: price, buy-box seller with reputation, star distribution.
product = client.mercadolibre.product(product_id="MLM1027172667")["data"]
print(product["price"], product["seller"]["nickname"], product["rating"]["distribution"])

# A seller's catalogue: the buy-box seller_id feeds a filtered search.
catalogue = client.mercadolibre.search(
    country="mx", seller_id=str(product["seller"]["seller_id"]), condition="new"
)["data"]

# Reviews (15 per page, 1 credit), e.g. only 1-star; original_text keeps the
# untranslated review and country says where it was written.
reviews = client.mercadolibre.reviews(product_id="MLM1027172667", rating=1)["data"]
for review in reviews["reviews"]:
    print(review["rating"], review["country"], review["text"])

# Buyer questions with the seller's answers; page with next_offset.
qa = client.mercadolibre.questions(product["item_id"])["data"]
for q in qa["questions"]:
    print(q["text"], "->", q["answer"]["text"] if q["answer"] else None)

# Top 20 best sellers in a category (mx, ar or co; not Brazil). The category
# prefix must match the country.
top = client.mercadolibre.best_sellers(product["category_id"], country="mx")["data"]
for row in top["results"]:
    print(row["rank"], row["price"], row["sold_label"], row["title"])
```

A zero-result search returns an empty page and is billed. An unknown product,
item or seller nickname returns a 404 (`NotFoundError`) and is billed, as does a
listing with no public questions. Only the buy-box seller is returned per
product, and Brazil and Argentina may auto-apply a "new" condition (listed in
`auto_applied_filters`).

### 24. Store-Level Retail -- Lowe's, Sam's Club, Canadian Tire and Dollar General

Four retailers whose prices and stock are per store. Each answers for ONE
store you choose: find its number with the locator (`lowes.stores`,
`sams_club.clubs`, `canadian_tire.stores`, `dollar_general.stores`) and pass it
on every call. Lowe's `search`, `product` and `stores` cost 2 credits and
`reviews` 1; Sam's Club `clubs` costs 1 and its other methods 2; every Canadian Tire and Dollar General method costs 1.

```python
from scavio import ScavioClient

client = ScavioClient()

# --- Lowe's: store_id AND that store's own ZIP are required on search/product.
store = client.lowes.stores("28117", limit=1)["data"]["stores"][0]
sid, zip_code = store["store_id"], store["address"]["postal_code"]

drills = client.lowes.search(sid, zip_code, query="cordless drill")["data"]
for p in drills["products"]:
    print(p["item_id"], p["price"], p["original_price"], p["stock_quantity"], p["title"])

# Deals are search(on_sale=True); there is no clearance endpoint.
deals = client.lowes.search(sid, zip_code, query="cordless drill", on_sale=True)["data"]

item = client.lowes.product("5016412045", sid, zip_code)["data"]
print(item["price"], item["stock_quantity"], item["aisle_locations"])
for near in item["pickup"]["nearby_stores"]:
    print(near["store_id"], near["distance_miles"], near["quantity"])

reviews = client.lowes.reviews("5016412045", sort="most_helpful")["data"]  # 1 credit
for r in reviews["reviews"]:
    print(r["rating"], r["verified_purchase"], r["title"])

# --- Sam's Club: search, savings and category answer for a club picked by
# location (echoed in data.club). For one specific club, use product(club_id=).
club = client.sams_club.clubs("75201", limit=1)["data"]["clubs"][0]
found = client.sams_club.search("paper towels", sort="price_low")["data"]
for p in found["products"]:
    print(p["item_id"], p["price"], p["was_price"], p["availability_status"], p["title"])

product = client.sams_club.product("15325822107", club_id=club["club_id"])["data"]
print(product["club_price"]["price"], product["in_stock_at_club"], product["aisle"])
for option in product["fulfillment"]["options"]:
    # available_quantity is capped at 8 by the site: 8 means 8 or more.
    print(option["method"], option["availability_status"], option["available_quantity"])

savings = client.sams_club.savings(sort="top_selling")["data"]        # Instant Savings
clearance = client.sams_club.category("1150109")["data"]              # clearance
reviews = client.sams_club.reviews("15325822107", sort="lowest")["data"]

# --- Canadian Tire: prices are in CAD and differ by store and province.
stores = client.canadian_tire.stores(postal_code="M5V 2T6", sku="0438858")["data"]
for s in stores["stores"]:
    print(s["store_id"], s["name"], s["distance_km"], s["quantity"], s["aisle"])

found = client.canadian_tire.search("600", query="dewalt drill")["data"]
for p in found["products"]:
    print(p["code"], p["sku"], p["price"], p["was_price"], p["store_quantity"], p["title"])

detail = client.canadian_tire.product("0547273P", "600")["data"]
stock = client.canadian_tire.availability("600", ["0438858", "0547273"])["data"]  # up to 50 SKUs
for i in stock["items"]:
    print(i["sku"], i["price"], i["is_clearance"], i["quantity"], i["aisle"])
print("unknown:", stock["not_found"])

clearance = client.canadian_tire.clearance("600")["data"]             # in-stock only by default
sale = client.canadian_tire.deals("600", "sale")["data"]              # or instant_rebate, special_buy, loyalty

# --- Dollar General: one call gives a product's unit count at up to 25 stores.
nearby = client.dollar_general.stores(zip="75203", upc="030772156629")["data"]
for s in nearby["stores"]:
    print(s["store_id"], s["address"], s["city"], s["distance_miles"], s["quantity"], s["in_stock"])

found = client.dollar_general.search("paper towels", "12629", in_stock_only=True)["data"]
for p in found["products"]:
    print(p["upc"], p["price"], p["original_price"], p["available_quantity"], p["title"])

item = client.dollar_general.product("030772156629", "12629")["data"]
print(item["price"], item["available_quantity"], item["nearby_stores_with_stock"])

# Clearance items carry the current price only (no was-price).
on_sale = client.dollar_general.deals("12629", "on_sale")["data"]
clearance = client.dollar_general.deals("12629", "clearance")["data"]
for c in client.dollar_general.coupons()["data"]["coupons"]:
    print(c["summary"], c["brand"], c["expiration_date"])
```

Canadian Tire and Dollar General return a rating and review count but no review
text. Sam's Club's search, savings and category results reflect the club in
`data.club`, not a club you pick.

### 25. US Retail -- Sephora, Ulta Beauty, ALDI, Micro Center, Walgreens and CVS

Six US retailers (Sephora also reads Sephora Canada with `country="ca"`, see
[section 82](#82-sephora-canada----cad-prices-sale-prices-dated-offers-stores)). Sephora and Ulta Beauty carry per-shade prices and stock;
ALDI prices are per store and per shopping mode; Micro Center stock is per
store; Walgreens and CVS prices are national while stock is per store. Every
method costs 1 credit except Micro Center `search` and `product` (2), Walgreens
`search`, `product` and `stores` (2) and Walgreens `stock` (4).

```python
from scavio import ScavioClient

client = ScavioClient()

# --- Sephora: search, then one product with every shade and the review summary.
found = client.sephora.search("lipstick", sort="best_selling", zip="10001")["data"]
for p in found["products"]:
    print(p["product_id"], p["brand"], p["price"], p["rating"], p["same_day_eligible"], p["name"])

lips = client.sephora.category("lipstick")["data"]                  # same product shape
item = client.sephora.product(url=found["products"][0]["url"])["data"]  # url is faster than product_id
print(item["review_summary"])                                       # no review text
for s in item["review_sentiments"]:
    print(s["type"], s["sentiment"], s["count"])                    # pros / cons with counts
for sku in item["skus"]:
    print(sku["sku_id"], sku["variation_value"], sku["price"], sku["in_stock"], sku["only_few_left"])

# --- Ulta Beauty: stores() is in stock / out of stock at the 10 stores nearest a ZIP.
found = client.ulta.search("lipstick")["data"]
p = found["products"][0]
print(p["product_id"], p["sku_id"], p["list_price"], p["sale_price"], p["variant_label"])

detail = client.ulta.product(p["url"])["data"]
print(detail["availability"], detail["gtin"], [v["sku_id"] for v in detail["variants"]])
stores = client.ulta.stores(p["product_id"], p["sku_id"], "10001")["data"]
for s in stores["stores"]:
    print(s["store_id"], s["name"], s["distance_miles"], s["in_stock"], s["availability"])

# --- ALDI: prices are one store's and one shopping mode's. service_type is
# instore (default, the shelf price), pickup or delivery (often higher).
store = client.aldi.stores("33131", limit=1)["data"]["stores"][0]
milk = client.aldi.search("milk", store_id=store["store_id"])["data"]
for p in milk["products"]:
    print(p["product_id"], p["price"], p["was_price"], p["unit_price"], p["in_store_location"], p["name"])

online = client.aldi.search("milk", zip="33131", service_type="delivery")["data"]  # nearest store
item = client.aldi.product("16902710", store_id=store["store_id"])["data"]
print(item["price"], item["in_stock"], item["ingredients"], item["warnings"])

# --- Micro Center: stock is per 3-digit store_id; omit it for the web store
# (029, shippable items only). Counts are capped at 25+ (quantity_capped).
dallas = [s for s in client.micro_center.stores(state="TX")["data"]["stores"] if s["name"] == "Dallas"][0]
gpus = client.micro_center.search(query="rtx 5070", store_id=dallas["store_id"])["data"]   # 2 credits
for p in gpus["products"]:
    print(p["product_id"], p["price"], p["stock"]["label"], p["stock"]["quantity"], p["open_box"])

gpu = client.micro_center.product("691231", store_id=dallas["store_id"])["data"]          # 2 credits
print(gpu["selected_store"]["stock"], gpu["selected_store"]["open_box"])
print([s["store_id"] for s in gpu["stores_in_stock"] if s["in_stock"]])                  # yes/no per store

# --- Walgreens: prices are national; stock() checks up to 20 stores in one call.
nearby = client.walgreens.stores(zip="60614", limit=5)["data"]                # 2 credits
numbers = [s["store_number"] for s in nearby["stores"]]
found = client.walgreens.search("shampoo", sort="top_sellers", store_id=numbers[0])["data"]
p = found["products"][0]
print(p["product_id"], p["price"], p["sale_price"], p["availability"]["text"])

stock = client.walgreens.stock(p["product_id"], numbers)["data"]              # 4 credits
for s in stock["stores"]:
    print(s["store_number"], s["status"], s["quantity"], s["in_stock"])
print("unknown:", stock["unknown_store_ids"])

# --- CVS: there is no store locator; the store number is on every cvs.com
# store page ("Store ID: #7019"). search defaults to store 7019 (New York).
found = client.cvs.search("toothpaste", store_id="7019")["data"]
for p in found["products"]:
    print(p["sku_id"], p["price"], p["sale_price"], p["stock"]["in_store"], p["stock"]["pickup"])

# product() can take 10-30+ seconds; the SDK raises its timeout to 120s for it.
item = client.cvs.product(product_id="832677")["data"]
print(item["upc"], item["promo"], item["promo_end_date"], [v["sku_id"] for v in item["variants"]])

units = client.cvs.stock(["832677", "789787"], "7019")["data"]                 # up to 20 SKUs
for i in units["items"]:
    print(i["sku_id"], i["in_store"], i["pickup"], i["ship"])
```

Walgreens and CVS cover retail (front-store) products, not the pharmacy. An
unknown CVS SKU or store number reads as 0 units rather than an error.

### 26. US Retail -- Whole Foods Market, Harbor Freight, PetSmart, Petco, iHerb, Chewy and Menards

Seven more US retailers. Whole Foods prices are per store; Harbor Freight,
PetSmart, Petco, iHerb and Chewy prices are national; Menards prices carry the
mail-in rebate. Every method costs 1 credit except iHerb (2 each), Chewy (10
each) and Menards `product` with a `store_id` (2).

```python
from scavio import ScavioClient

client = ScavioClient()

# --- Whole Foods Market: prices are one store's (5-digit store_id, default 10145,
# Lamar in Austin TX): regular, sale and Prime member price. No per-store stock.
store = client.whole_foods.stores("10019")["data"]["stores"][0]
milk = client.whole_foods.search("milk", store_id=store["store_id"], sort="price_asc")["data"]
for p in milk["products"]:
    print(p["asin"], p["regular_price"], p["sale_price"], p["prime_price"], p["price_unit"], p["name"])

deals = client.whole_foods.deals(store_id=store["store_id"], category="cheese")["data"]
item = client.whole_foods.product(asin="B078WVT2BC", store_id=store["store_id"])["data"]
print(item["in_store"]["regular_price"], item["online"]["price"], item["online"]["availability"])

flyer = client.whole_foods.sales_flyer(store["store_id"])["data"]
for promo in flyer["promotions"]:
    print(promo["headline"], promo["sale_price"], promo["prime_price"], promo["end_date"], promo["asins"])

# --- Harbor Freight: national prices with sale, public coupon, Inside Track Club
# member price and the competitor price it quotes (compare_at).
prices = client.harbor_freight.prices(["73216", "59716"])["data"]
for p in prices["products"]:
    print(p["sku"], p["price"], p["regular_price"], p["sale"], p["coupon"], p["member_deal"], p["compare_at"])

found = client.harbor_freight.search(query="cordless drill")["data"]
print(found["redirect"])                       # set when a keyword maps to a category page
drills = client.harbor_freight.search(category_id="1827", sort="price_low")["data"]

# Stock is a status (in_stock, limited, out_of_stock, not_carried) plus the
# aisle, from a daily snapshot -- not a unit count.
stock = client.harbor_freight.availability(["73216"], zip="90012", limit=5)["data"]
print(stock["inventory_updated_at"])
for s in stock["stores"]:
    for i in s["items"]:
        print(s["store_id"], s["name"], i["sku"], i["stock_status"], i["aisle"])

# --- PetSmart: national prices with the Autoship first-order and recurring
# price; stock is a unit count per store.
found = client.petsmart.search("dog food", store_id="1658")["data"]   # in stock at that store
p = found["products"][0]
item = client.petsmart.product(web_style_id=p["web_style_id"])["data"]
for v in item["variants"]:
    print(v["sku"], v["options"], v["price"], v["sale_price"], v["autoship"])  # autoship: first_order_price, recurring_price

stock = client.petsmart.store_stock("1658", [v["sku"] for v in item["variants"]])["data"]
for i in stock["items"]:
    print(i["sku"], i["store_quantity"], i["ship_to_home_quantity"])
pairs = client.petsmart.availability([{"store_id": "1658", "sku": "5252900"}, {"store_id": "2528", "sku": "5252900"}])
sale = client.petsmart.deals(pet="dog")["data"]
print([p["name"] for p in sale["products"] if p["on_sale"]])   # the Sale section also lists non-price promotions

# --- Petco: national price plus the Repeat Delivery (autoship) price. Store
# inventory takes cat_entry_id (from search or product), not the part number.
found = client.petco.search("dog food")["data"]
p = found["products"][0]
print(p["part_number"], p["cat_entry_id"], p["price"], p["list_price"], p["autoship_price"])

# Petco calls can take 10-30 seconds; the SDK raises their timeout to 120s.
item = client.petco.product(url=p["url"])["data"]
for v in item["variants"]:
    print(v["cat_entry_id"], v["price"], v["autoship_price"], v["first_autoship_price"], v["online_quantity"])

store = client.petco.stores("10001", limit=1)["data"]["stores"][0]
inv = client.petco.store_inventory([v["cat_entry_id"] for v in item["variants"]], store_id=store["store_id"])["data"]
for i in inv["items"]:
    print(i["cat_entry_id"], i["qty_available"], i["alert_level"], i["in_stock"])

# --- iHerb: online only (no stores), US store in USD. 2 credits per call.
# search() and product() can take 10-25 seconds; the SDK raises their timeout to 120s.
found = client.iherb.search("vitamin d", sort="best_selling")["data"]
ids = [p["product_id"] for p in found["products"][:10]]
for row in client.iherb.prices(ids)["data"]["products"]:          # up to 50 ids
    print(row["product_id"], row["found"], row["price"], row["list_price"], row["in_stock"])

summary = client.iherb.reviews(product_id=ids[0])["data"]        # summary, not a review list
print(summary["average_rating"], summary["rating_histogram"]["five"], summary["top_positive_review"])

# --- Chewy: one-time vs Autoship vs first-Autoship price, MAP fields. 10 credits per call.
found = client.chewy.search(query="kong classic dog toy", sort="bestselling")["data"]
print(found["redirect"])                       # set when Chewy sends the query to a category
item = client.chewy.product(product_id=found["products"][0]["product_id"])["data"]
print(item["price"], item["autoship_price"], item["first_autoship_price"], item["map_price"], item["map_enforced"])

# --- Menards: search one store (2 credits), then open a product. Prices carry
# the mail-in rebate and the final price after it. product's store_id adds that
# store's stock and aisle, costs 2 credits and can take 10-40 seconds (timeout
# raised to 120s).
store = client.menards.stores(zip="55401")["data"]["stores"][0]
hits = client.menards.search("sledge hammer", store["store_id"], sort="price_asc")["data"]
print(hits["total_results"], [(p["name"], p["final_price"], p["stock_quantity"]) for p in hits["products"][:3]])
item = client.menards.product(item_id=hits["products"][0]["item_id"], store_id=store["store_id"])["data"]
print(item["everyday_price"], item["sale_price"], item["rebates"], item["final_price"], item["you_save"])
print(item["store"]["stock_quantity"], item["store"]["locations"])
```

Whole Foods returns no ratings, reviews or UPCs. iHerb and Chewy have no store
endpoints. A Petco `store_inventory` call with one unknown `cat_entry_id` is a
404 for the whole batch.

### 27. US Retail -- Nordstrom

nordstrom.com (US site only). `search`, `category` and `brand` return 24
products a page with current and original price ranges, percent off and
on-sale flag (`category` and `brand` add the filter sidebar with product
counts); `product` lists every color and size as a sku with UPC, price, price
type and the quantity available to ship; `reviews` pages a product's full
review history with sort and filters; `availability` adds the stores that can
do in-store pickup per sku; `stores` is the store locator; `suggestions` is
the search-box autocomplete. 5 credits per call, `availability` and `reviews`
10. Every call can take several seconds, so the SDK raises their request
timeout to 120s; `reviews` takes 20-60s (up to about 100s at 200 reviews), so
its floor is 150s.

```python
from scavio import ScavioClient

client = ScavioClient()

# --- Search, deepest markdowns first. sort: relevance (default), rating,
# price_high, price_low, newest, percent_off.
found = client.nordstrom.search("dress", sort="percent_off")["data"]
print(found["total_results"], found["page_count"], found["count"])
for p in found["products"][:5]:
    print(p["style_id"], p["brand"], p["name"], p["price"], p["original_price_range"], p["percent_off"], p["badges"])

# --- A category (/browse path or URL, incl. sale/women and /browse/new) or a
# brand page: same product rows plus breadcrumbs, subcategories and filters.
cat = client.nordstrom.category("/browse/women/clothing/dresses", sort="price_low")["data"]
print(cat["category"]["title"], cat["total_results"], [s["path"] for s in cat["category"]["subcategories"][:3]])
for f in cat["filters"][:3]:
    print(f["name"], f["option_count"], [(o["label"], o["count"]) for o in f["options"][:3]])
brand = client.nordstrom.brand("/brands/astr-the-label--53360")["data"]
print(brand["brand"]["name"], brand["total_results"])

# --- One product by url or style_id: per-size UPC, price and online stock.
item = client.nordstrom.product(style_id="7737947")["data"]
print(item["price_range"], item["clearance_price_range"], item["rating"], item["review_count"])
for color in item["colors"]:
    for sku in color["skus"]:
        print(color["name"], sku["size"], sku["upc"], sku["price"], sku["price_type"], sku["in_stock"], sku["quantity"])
print(item["size_fit"]["average"], item["rating_histogram"])
for r in item["reviews"]:
    print(r["rating"], r["size_rating"], r["title"], r["verified_purchase"])

# --- Full review history (10 credits): up to 200 per call, default 60.
# sort: most_helpful (default), most_recent, highest_rated, lowest_rated.
# Filters: stars, verified_only, with_photos, search (not combinable with sort).
rev = client.nordstrom.reviews(style_id="7737947", sort="most_recent", max_reviews=100)["data"]
s = rev["summary"]
print(s["average_rating"], s["total_reviews"], s["ratings_histogram"], s["size_rating"], s["ratings_only_count"])
print([(f["name"], f["mentions"], f["quote"]) for f in s["best_features"][:3]], rev["ai_summary"])
print(rev["total_results"], rev["returned"], rev["has_more"])
for r in rev["reviews"][:5]:
    print(r["date"], r["rating"], r["title"], r["text"], r["size_purchased"], r["helpful_votes"], r["badges"], len(r["photos"]))
critical = client.nordstrom.reviews(style_id="7737947", stars=[1, 2], verified_only=True)["data"]
print(critical["total_results"], [r["text"] for r in critical["reviews"][:3]])

# --- Ship and pickup availability per sku, with the pickup stores (10 credits).
avail = client.nordstrom.availability(style_id="7737947")["data"]
print(avail["sku_count"], avail["in_stock_count"], avail["pickup_store_count"])
for sku in avail["skus"][:3]:
    print(sku["size"], sku["color"], sku["ship_quantity"], sku["pick_quantity"], [s["name"] for s in sku["pickup_stores"]])

# --- Stores near a ZIP (or latitude/longitude, or store_numbers), up to 100 miles.
for store in client.nordstrom.stores(zip="10001")["data"]["stores"][:3]:
    print(store["store_number"], store["name"], store["type"], store["distance_miles"], store["hours"], store["curbside_pickup"])

# --- Autocomplete.
print(client.nordstrom.suggestions("nike air")["data"]["suggestions"])
```

`product` reviews are the ones shown on the product page (up to about 13),
alongside the total `review_count` and `rating_histogram`; `reviews()` returns
the rest. Rating-only reviews come back with `title` and `text` null. If the
source page still fails after the API's own retries, the call is an unbilled
502. `quantity` and `ship_quantity` are units available to ship online;
`in_stock` is true when a sku can be shipped or picked up, so a store-only sku
reads in stock with quantity 0. `pick_quantity` is chain-wide: per store
Nordstrom only says whether pickup is available, not how many. A ZIP with no
store in range returns an empty list (billed). An unknown style id, sku id,
category or brand is a 404. For nordstromrack.com use `client.nordstrom_rack`
(next section).

### 28. US Retail -- Nordstrom Rack

nordstromrack.com (US site only), its own namespace `nordstrom_rack`, separate
from `nordstrom` but with the same methods, parameters and credit costs: 5 per
call, `availability` and `reviews` 10. `category` takes Rack's `/shop` and
`/clearance` paths, including Clear the Rack (`/clearance`) and flash events
(`/shop/flash` lists the live events as subcategories, `/shop/flash/event-N`
opens one); there is no `/browse`. `brand` takes `/brands/<slug>` with no id.
Every product row carries `clearance_price_range`, and during Clear the Rack a
clearance item can carry an extra percent off on top: `promotion_price_range`
is the price after it and `promotion_percent_off` the extra percent (all three
are null when not set). `stores` and `availability` cover Rack stores only.
Rack has its own review pool, separate from nordstrom.com's, so the same style
can show a different rating and review count on each. Same timeout floors as
`nordstrom`: 120s, `reviews` 150s (15-60s typical, up to about 100s at 200
reviews).

```python
from scavio import ScavioClient

client = ScavioClient()
rack = client.nordstrom_rack

# --- Clear the Rack: clearance listings, deepest markdowns first.
clr = rack.category("/clearance/women", sort="percent_off")["data"]
print(clr["category"]["title"], clr["total_results"], [s["path"] for s in clr["category"]["subcategories"][:3]])
for p in clr["products"][:5]:
    print(p["style_id"], p["brand"], p["name"], p["price"], p["original_price_range"],
          p["clearance_price_range"], p["promotion_price_range"], p["promotion_percent_off"])

# --- Flash events: /shop/flash lists them, each one is a listing.
events = rack.category("/shop/flash")["data"]["category"]["subcategories"]
print([(e["name"], e["path"]) for e in events[:5]])

# --- Search, a brand page, one product.
found = rack.search("dress", sort="percent_off")["data"]
print(found["total_results"], found["page_count"], found["count"])
brand = rack.brand("/brands/adidas")["data"]
print(brand["brand"]["name"], brand["total_results"])
item = rack.product(style_id="8816500")["data"]
print(item["price_range"], item["original_price_range"], item["percent_off"], item["rating"], item["review_count"])
for color in item["colors"]:
    for sku in color["skus"]:
        print(color["name"], sku["size"], sku["upc"], sku["price"], sku["price_type"], sku["in_stock"], sku["quantity"])

# --- Rack's own reviews (10 credits), same sort and filters as nordstrom.
rev = rack.reviews(style_id="7737947", max_reviews=50)["data"]
print(rev["summary"]["average_rating"], rev["summary"]["total_reviews"], rev["has_more"])

# --- In-store pickup per sku at Rack stores (10 credits), and the store locator.
avail = rack.availability(style_id="7737947")["data"]
for sku in avail["skus"][:3]:
    print(sku["size"], sku["color"], sku["ship_quantity"], sku["pick_quantity"], [s["name"] for s in sku["pickup_stores"]])
for store in rack.stores(zip="10001")["data"]["stores"][:3]:
    print(store["store_number"], store["name"], store["type"], store["distance_miles"])

print(rack.suggestions("dre")["data"]["suggestions"])
```

`pick_quantity` is chain-wide: per store the site only says whether pickup is
available, not how many. Responses carry no event start or end dates. An
unknown style id, sku id, category or brand is a 404.

### 29. US Retail -- Best Buy

bestbuy.com (US, the default), namespace `best_buy`, 9 endpoints; with
`country="ca"` the same 9 read Best Buy Canada, plus the Canada-only
`questions` (see [section 81](#81-best-buy-canada----exact-units-per-store-ehf-by-province-sale-end-dates)). US credits:
`search`, `product`, `reviews` and `prices` 2 each (`prices` is per call, up to
15 SKUs); `category` 2 for an `abcat` id and 3 for a `pcmcat` page; `deals` 3;
`stores` and `suggestions` 1; `availability` 2 flat for up to 8 stores.
`product`, `reviews` and `availability` take `sku` or `url`; `availability`
takes exactly one of `zip` or `store_ids`. `filters` is a dict: `brand`,
`on_sale`, `clearance`, `open_box`, and `min_price` with `max_price` (both
bounds). Search and category return 18 organic products per page; sponsored
tiles only with `include_sponsored=True`. Every method raises the request
timeout to at least 120s; `availability` typically takes 5-20s.

```python
from scavio import ScavioClient

client = ScavioClient()
bb = client.best_buy

# --- Search with filters, then a category listing.
found = bb.search("tv", sort="best_selling", filters={"brand": "Samsung", "on_sale": True})["data"]
print(found["total_results"], found["total_pages"], found["count"], found["sponsored_count"])
for p in found["products"][:5]:
    print(p["sku"], p["model"], p["name"], p["price"], p["regular_price"], p["savings_percent"], p["badge"])
tvs = bb.category(category_id="abcat0101001", sort="price_low")["data"]
print(tvs["category"]["name"], tvs["total_results"])

# --- One product: open-box offers by condition, UPC, specs.
item = bb.product(sku="6607832")["data"]
print(item["upc"], item["model"], item["price"], item["regular_price"], item["review_summary"])
for ob in item["open_box"]:
    print(ob["condition"], ob["price"], ob["savings_vs_new"], ob["savings_vs_regular"])

# --- Store pickup status at the stores nearest a ZIP (2 credits flat).
avail = bb.availability(sku="6607832", zip="94103", max_stores=5)["data"]
print(avail["in_stock_count"], avail["status_counts"])
for store in avail["stores"]:
    print(store["store_id"], store["name"], store["status"], store["quantity"], store["pickup_date"])

# --- Up to 15 prices in one call (2 credits), Deal of the Day, reviews.
for row in bb.prices(["6607832", "6673112", "6679316"])["data"]["prices"]:
    print(row["sku"], row["found"], row["price"], row["regular_price"], row["on_sale"])
deals = bb.deals()["data"]
print(deals["deal_of_the_day"]["name"], deals["deal_of_the_day"]["price"], deals["countdown_ends"])
rev = bb.reviews(sku="6607832", sort="newest")["data"]
print(rev["average_rating"], rev["recommended_percent"], [(c["feature"], c["mentions"]) for c in rev["pros"]])

# --- Store locator and autocomplete.
for store in bb.stores("94103")["data"]["stores"][:3]:
    print(store["store_id"], store["name"], store["distance_miles"], store["hours"][0])
print([s["term"] for s in bb.suggestions("ps5 con")["data"]["suggestions"]])
```

Availability is store pickup status, not a unit count: `quantity` is set only
for `limited` (Best Buy's "only N left") and is null for `in_stock`. Statuses
are `in_stock`, `limited`, `ship_to_store`, `out_of_stock`,
`not_available_for_pickup` and `unknown` (with a `reason`). In `prices`, a SKU
Best Buy does not know comes back `found: False`; all unknown is a 404. An
unknown SKU or category is a 404.

### 30. Trading Cards -- TCGplayer

tcgplayer.com (US marketplace, USD), namespace `tcgplayer`, 13 endpoints, 1
credit each: `search`, `product`, `listings`, `price_history`, `sales`,
`games`, `sets`, `price_guide`, `suggestions`, `trending`, `seller`,
`seller_feedback`, `seller_products`. Covers every game TCGplayer lists
(Pokemon, Magic: The Gathering, Yu-Gi-Oh!, One Piece, Lorcana and 60+ more).
`product`, `listings`, `price_history` and `sales` take `product_id` or a
tcgplayer.com `/product/<id>/` `url`. `search` needs a query unless `game` or
`set` is given. Every method raises the request timeout to at least 120s.

```python
from scavio import ScavioClient

client = ScavioClient()
tcg = client.tcgplayer

# --- Search a game, then one product with market price per SKU.
found = tcg.search("charizard", game="pokemon", sort="price_desc", limit=10)["data"]
print(found["total_results"], found["count"], found["has_more"])
for p in found["products"][:5]:
    print(p["product_id"], p["name"], p["set_name"], p["market_price"], p["listing_count"])

card = tcg.product(product_id=219058)["data"]
print(card["name"], card["market_price"], card["median_price"], card["seller_count"])
for sku in card["skus"]:
    # lowest/highest_sale_price and sale_count are recent SALE stats, not listings.
    print(sku["condition"], sku["printing"], sku["language"], sku["market_price"],
          sku["lowest_sale_price"], sku["highest_sale_price"], sku["sale_count"])

# --- Live offers, cheapest price plus shipping first.
offers = tcg.listings(product_id=219058, condition=["Near Mint"], limit=10)["data"]
for row in offers["listings"]:
    s = row["seller"]
    print(row["price"], row["shipping_price"], row["condition"], s["name"], s["rating_percent"])

# --- Sold volume over a month (daily buckets) and the 5 newest sales.
hist = tcg.price_history(product_id=219058, range="month")["data"]
print(hist["totals"]["quantity_sold"], hist["totals"]["transaction_count"])
for b in hist["skus"][0]["buckets"][:7]:
    print(b["date"], b["market_price"], b["quantity_sold"], b["low_sale_price"])
for sale in tcg.sales(product_id=219058)["data"]["sales"]:
    print(sale["date"], sale["condition"], sale["price"], sale["shipping_price"])

# --- Games -> sets -> a whole set's price guide.
games = tcg.games()["data"]["games"]
sets = tcg.sets("pokemon")["data"]["sets"]
guide = tcg.price_guide(604, limit=500)["data"]
print(len(games), sets[0]["set_id"], guide["set_name"], guide["total_results"])
for row in guide["rows"][:5]:
    print(row["name"], row["number"], row["condition"], row["market_price"], row["low_price"])

# --- Autocomplete, trending searches, and sellers.
print([p["name"] for p in tcg.suggestions("charizard")["data"]["products"]])
print([t["term"] for t in tcg.trending(game="pokemon")["data"]["terms"]])
seller = tcg.seller("58f7acae")["data"]
print(seller["name"], seller["rating_percent"], seller["feedback"]["total"])
fb = tcg.seller_feedback("58f7acae", rating=1, with_comment=True)["data"]
stock = tcg.seller_products("58f7acae", game="pokemon")["data"]
print(fb["total_results"], stock["total_results"])
```

`sales` returns only the 5 most recent sales (TCGplayer shows no more); use
`price_history` for sold volume, where `low_sale_price` and `high_sale_price`
are null in a bucket with no sales. Buckets are daily for `month`, 3-day for
`quarter` (default) and weekly for `semi_annual` and `annual`. Seller methods
take the 8-character `seller.key` from a listing; feedback buyers appear only
as the site's masked nickname. An unknown product id, game, set or seller key
is a 404. No store locator, product reviews or buylist prices.

### 31. Second-hand Fashion -- Vinted

Vinted on 27 country sites, namespace `vinted`, 9 endpoints, 1 credit each:
`search`, `product`, `seller`, `seller_products`, `seller_feedback`, `brands`,
`suggestions`, `filters`, `categories`. Every method takes an optional
`country`: `fr` (default), `be`, `lu`, `es`, `nl`, `lt`, `de`, `at`, `it`,
`uk`, `pt`, `us`, `cz`, `sk`, `pl`, `se`, `ro`, `hu`, `dk`, `fi`, `hr`, `gr`,
`ie`, `ee`, `lv`, `si`, `au`. Category, condition and filter names come back in
that site's language. `product` takes `item_id` or a Vinted item `url` (the
URL's own site wins). Every method raises the request timeout to at least 120s.

```python
from scavio import ScavioClient

client = ScavioClient()
v = client.vinted

# --- Search one country site; price is in that site's currency.
found = v.search("barbour jacket", country="uk")["data"]
print(found["listed_results"], found["total_pages"], found["total_is_capped"])
for item in found["items"][:5]:
    # service_fee is the Vinted fee the buyer pays on top of price.
    print(item["id"], item["title"], item["price"], item["currency"],
          item["service_fee"], item["total_price"], item["condition"], item["seller"]["id"])

# --- Resolve ids for filters: brands, conditions/sizes/colors, categories.
brand = v.brands("barbour", country="uk")["data"]["brands"][0]
print(brand["id"], brand["title"], brand["item_count"], brand["is_luxury"])
for opt in v.filters("status", country="uk")["data"]["options"]:
    print(opt["id"], opt["title"], opt["item_count"])
tree = v.categories(country="uk", parent_id=1904)["data"]
print(tree["parent"]["title"], [c["title"] for c in tree["categories"]][:5])
print([s["text"] for s in v.suggestions("barb", country="uk")["data"]["suggestions"]])

# --- One listing, priced in the SELLER's currency.
item = v.product(url="https://www.vinted.co.uk/items/10671938315-nike-air-max-size-uk-75")["data"]
print(item["title"], item["price"], item["currency"], item["condition"], item["is_sold"])
print(item["category"]["path"][-1]["title"], item["seller"]["login"],
      item["seller"]["feedback_reputation"])

# --- A seller: public profile, listings and reviews.
seller = v.seller(65958245, country="uk")["data"]
print(seller["login"], seller["feedback_count"], seller["feedback_reputation"], seller["item_count"])
wardrobe = v.seller_products(65958245, country="uk", limit=10)["data"]
reviews = v.seller_feedback(65958245, country="uk")["data"]
print(wardrobe["total_results"], reviews["total_results"])
for fb in reviews["feedback"][:3]:
    print(fb["rating"], fb["created_at"], fb["is_automatic"], fb["text"])
```

Every site, `uk` (GBP), `us` (USD) and `au` (AUD) included, can show listings
from sellers in other countries, with the price converted to the site's
currency (EUR, or CZK, PLN, SEK, RON, HUF, DKK on the other sites); the EU sites
share one cross-border pool. `product` returns the seller's own price and
currency, which can differ from the site's. `search` returns 96 items per page and Vinted
serves at most 10 pages (`total_is_capped` is true past 960 matches); price
sorts also surface loosely matching cheap listings, so pair them with a
category or price range. `search`'s `filters` echoes what Vinted actually
applied. Live listings only: there is no sold-item search, shipping price,
pickup point or similar-items endpoint. Seller data is limited to public,
buyer-relevant fields and feedback carries no reviewer identity. An unknown
item or member id on `product` or `seller` is a 404.

### 32. Department Store -- Macy's

macys.com (US, USD), namespace `macys`, 9 endpoints, 1 credit each: `search`,
`product`, `reviews`, `category`, `brand`, `deals`, `stores`,
`store_availability`, `suggestions`. No `country`: the US site only. `product`,
`reviews` and `store_availability` take `product_id` or a macys.com product
`url`; `category` takes `category_id` or `url`; `brand` takes `brand_id` (a
product's `brand_page_id`) or `url`. Every method raises the request timeout to
at least 120s.

```python
from scavio import ScavioClient

client = ScavioClient()
m = client.macys

# --- Search: 60 organic items per page, filters from the facets.
found = m.search("jeans", brand="Levi's", special_offer="clearance", sort="price_low_to_high")["data"]
print(found["total"], found["total_pages"], found["sponsored_dropped"])
for item in found["items"][:5]:
    print(item["id"], item["title"], item["price"], item["regular_price"],
          item["percent_off"], item["sale_ends"], item["deal_label"], item["is_sponsored"])
for facet in found["facets"][:3]:
    print(facet["name"], [(v["value"], v["count"]) for v in facet["values"][:3]])

# --- Deals: sale, clearance, today_only, last_act, limited_time_special, black_friday.
clearance = m.deals(type="clearance", filters={"GENDER": "Women"})["data"]
print(clearance["label"], clearance["total"])

# --- One product (or up to 10 with product_ids, summary view).
p = m.product(product_id=25822310)["data"]
print(p["title"], p["price"], p["regular_price"], p["on_sale"], p["sale_ends"])
print(p["review_count"], p["text_review_count"], p["rating_distribution"])
for v in p["variants"][:3]:
    print(v["upc"], v["color"], v["size"], v["available"], v["availability_message"])

# --- Written reviews only (ratings without text are counted on product).
for r in m.reviews(product_id=25822310, sort="lowest_rated", limit=20)["data"]["reviews"]:
    print(r["rating"], r["date"], r["nickname"], r["title"], r["text"][:80])

# --- Store pickup: stores near a ZIP, then per-variant flags at one store.
stores = m.stores(zip="10001")["data"]["stores"]
store_id = stores[0]["store_id"]
at_store = m.store_availability(product_id=25822310, store_id=store_id)["data"]
print(at_store["pickup_available_count"], at_store["in_store_available_count"])
for v in at_store["variants"][:3]:
    print(v["upc"], v["color"], v["size"], v["pickup_available"], v["in_store_available"])
print(m.suggestions("jea")["data"]["suggestions"])
```

`search`, `category`, `brand` and `deals` share one grid: 60 organic items per
page with `total` and `total_pages`, and totals can differ between sorts, as
they do on the site. Any facet value from `facets` works in `filters`, and
`brand`, `color`, `special_offer`, `min_price` / `max_price` and
`pickup_store_id` are first-class arguments. Ad-only sponsored tiles are
dropped (`sponsored_dropped` counts them) unless `include_sponsored=True`;
organic items that also hold a paid slot stay, flagged `is_sponsored`. A
keyword Macy's maps to a category comes back with `redirected_to_category`.
A `product_ids` batch (up to 10) gets Macy's summary view: no rating histogram,
and a collection without its members' variants; a collection member's id
answers with the collection product (`requested_id` echoes the id asked for).
`review_count` includes ratings without text, `reviews` returns written reviews
only. `store_availability` takes a `store_id` (per-variant `pickup_available`
and `in_store_available`) or a location (`zip`, `lat` + `lng`, or `city` +
`state`: which stores can hand the product over), not both. Macy's publishes
no unit quantities, so there are no stock counts. No coupon codes, Q&A text or
price history: to track prices, poll and store your own.

### 33. Department Store -- Saks Fifth Avenue

saksfifthavenue.com (US, USD), namespace `saks`, 9 endpoints, 2 credits each:
`search`, `product`, `category`, `brand`, `deals`, `stores`,
`store_availability`, `suggestions`, `designers`. No `country`: the US site
only. `product` takes `product_id` (master or variant) or a product `url`;
`category` takes a `/c/` `path` or `url`; `brand` takes a designer slug (from
`designers`) or `url`; `stores` and `store_availability` take `zip` or `lat` +
`lng`. Every method raises the request timeout to at least 120s.

```python
from scavio import ScavioClient

client = ScavioClient()
s = client.saks

# --- Designer sale: 24 grid positions per page, filters from the facets.
sale = s.deals(type="womens_sale", brand="Prada", sort="price_low_to_high")["data"]
print(sale["label"], sale["total"], sale["total_pages"], sale["next_start"])
for item in sale["items"][:5]:
    print(item["id"], item["brand"], item["title"], item["price"],
          item["regular_price"], item["percent_off"], item["badge"])
for facet in sale["facets"][:3]:
    print(facet["id"], facet["label"], [(v["value"], v["count"]) for v in facet["values"][:3]])

# --- Walk every item: pass next_start back as start (editorial tiles can take a slot).
more = s.deals(type="womens_sale", brand="Prada", sort="price_low_to_high",
               start=sale["next_start"])["data"]
print(more["start"], more["count"], more["next_start"])

# --- Search: size takes the facet label ("Medium", not "M").
found = s.search("coat", size="Medium", on_sale=True)["data"]
print(found["total"], found["redirected_to"])

# --- One product, then one variant's pickup stock near a ZIP.
p = s.product(product_id="0400019127312")["data"]
print(p["title"], p["price"], p["on_sale"], p["is_final_sale"], p["rating"], p["review_count"])
for v in p["variants"][:3]:
    print(v["sku"], v["warehouse_units"])
near = s.store_availability(p["variants"][0]["sku"], zip="10022")["data"]
for st in near["stores"]:
    print(st["name"], st["availability_message"], st["in_stock"], st["units_at_store"])

# --- Designer index: slugs feed brand().
for d in s.designers(letter="G")["data"]["designers"][:5]:
    print(d["name"], d["slug"])
print(s.brand(brand="gucci", new_arrivals=True)["data"]["total"])
```

`search`, `category`, `brand` and `deals` share one grid: 24 positions per
page with `total`, `total_pages`, `start` and `next_start`. An editorial tile
can take a grid position, so a page may carry 22-23 items: pass the previous
`next_start` as `start` to miss nothing (`page` also works). Any facet value
from `facets` works in `filters`; `brand`, `color`, `size`, `min_price` /
`max_price`, `on_sale` and `new_arrivals` are first-class arguments, and
`size` takes the facet label ("Medium", not "M"). A keyword the site maps to a
designer or category page comes back with `redirected_to`. `deals` lists
`sale`, `womens_sale`, `mens_sale`, `womens_new_arrivals` and
`mens_new_arrivals`; Saks has no clearance or final-sale list (items carry
`is_clearance` / `is_final_sale` flags). `store_availability` needs a VARIANT
sku (a product's `variants[].sku`, or a product resolved with `color` +
`size`) and returns `units_at_store` only when the site shows a count,
otherwise null. Rating and review count only: review text is not available.
No coupon codes, international prices or price history: to track designer
sale prices, poll and store your own.

### 34. Department Store -- Kohl's

kohls.com (US, USD), namespace `kohls`, 9 endpoints, 2 credits each except
`stores` (1 credit): `search`, `product`, `category`, `brand`, `deals`,
`stores`, `store_availability`, `suggestions`, `coupons`. No `country`: the
US site only. `product` takes `product_id` or a product `url` (plus an
optional `store_id`); `category` takes a catalog `path` or `url` that carries
its `CN=` filter; `brand` takes a brand name or `url`; `stores` takes `zip`,
`city` + `state`, or `lat` + `lng`; `store_availability` takes a `sku` and a
`zip`. Every method raises the request timeout to at least 120s.

```python
from scavio import ScavioClient

client = ScavioClient()
k = client.kohls

# --- Clearance: 120 products per page, sponsored items kept and flagged.
clr = k.deals(type="clearance", sort="percent_off")["data"]
print(clr["label"], clr["total"], clr["total_pages"], clr["sponsored_count"])
for item in clr["items"][:5]:
    print(item["id"], item["title"], item["price"], item["regular_price"],
          item["price_label"], item["percent_off"], item["with_code_price"],
          item["with_code_offer_codes"], item["is_sponsored"])

# --- Facet value ids feed filters (price is a bucket, not a free min / max).
for facet in clr["facets"][:3]:
    print(facet["id"], facet["label"], [(v["value"], v["count"]) for v in facet["values"][:3]])
found = k.search("jeans", brand="Levi's", filters=["Gender:Womens", "Price:$25 to $50"])["data"]
print(found["total"], found["corrected_query"])

# --- One product, then one variant's pickup units near a ZIP.
p = k.product(product_id="6251213")["data"]
print(p["title"], p["price"], p["regular_price"], p["rating"], p["review_count"], p["dept"])
print(p["kohls_cash"], [(o["code"], o["ends"]) for o in p["offers"]])
v = p["variants"][0]
print(v["sku"], v["upc"], v["color"], v["size"], v["online_units"])
near = k.store_availability(v["sku"], "10001", dept=p["dept"])["data"]
print(near["in_stock_count"], near["total_pickup_units"])
for st in near["stores"][:5]:
    print(st["name"], st["pickup_units"], st["stock_level"], st["distance_miles"])

# --- Stores, then today's public coupon codes.
for st in k.stores(zip="60601")["data"]["stores"][:3]:
    print(st["store_id"], st["name"], st["city"], st["badges"])
for c in k.coupons()["data"]["offers"]:
    print(c["code"], c["description"], c["ends"], c["requires_kohls_card"])
```

`search`, `category`, `brand` and `deals` share one grid: 120 products per
page with `total` and `total_pages`. Up to about 8 sponsored items stay in the
list, flagged `is_sponsored` and counted in `sponsored_count`. Any facet value
id from `facets` works in `filters` (one id or a list, combined with AND);
`brand`, `color`, `size`, `on_sale` and `clearance` are first-class
arguments. Price is a facet bucket ("Price:$25 to $50"), not a free min /
max. Search returns `corrected_query` when the site autocorrects a keyword.
`deals` lists `clearance` (default), `sale`, `kohls_cash` (items that earn
Kohl's Cash now) and `sephora` (Sephora at Kohl's). Prices carry
`price_label` (sale, clearance, clearance+regular), `percent_off`,
`with_code_price` (the price after a public offer code, with the code) and
`price_suppressed` + `price_note` for cart-only prices. `store_availability`
takes a product's `variants[].sku` (and optionally its `dept`) and returns
real pickup unit counts at every store within about 50 miles of the ZIP.
Rating and review count only: review text is not available. No price
history, international sites, account offers or checkout: to track
clearance prices, poll and store your own.

### 35. Department Store -- JCPenney

jcpenney.com (US incl. Puerto Rico stores, USD), namespace `jcpenney`, 11
endpoints, 1 credit each: `search`, `product`, `category`, `brand`, `deals`,
`stores`, `store_availability`, `suggestions`, `coupons`, `reviews`,
`questions`. No `country`: the US site only. `product` takes `product_id`, a product `url` or up to 20
`product_ids`; `category` takes a `/g/` `path` or `url` that carries its
`id=cat...`; `brand` takes a brand name or `url`; `stores` takes `zip`,
`city` + `state`, or `lat` + `lng`; `store_availability` takes a `sku` plus
`zip` (or `lat` + `lng`); `reviews` and `questions` take `product_id` or a
product `url`. Every method raises the request timeout to at least 120s;
`reviews` and `questions` raise it to 240s.

```python
from scavio import ScavioClient

client = ScavioClient()
j = client.jcpenney

# --- Clearance: 48 products per page, at most 25 pages.
clr = j.deals(type="clearance")["data"]
print(clr["type"], clr["total"], clr["total_pages"])
for item in clr["items"][:5]:
    print(item["id"], item["title"], item["price"], item["price_max"],
          item["regular_price"], item["price_type"], item["percent_off"],
          item["coupon_price"], item["coupon_code"])

# --- Facet values feed filters as {facet id: value}.
for facet in clr["facets"][:3]:
    print(facet["id"], facet["label"], [(v["value"], v["count"]) for v in facet["values"][:3]])
found = j.search("jeans", brand="levi's", filters={"gender": "women"})["data"]
print(found["total"], found["corrected_query"], found["redirected_to"])

# --- One product (product-level price ranges), then one variant's units
# --- at the 5 nearest stores.
p = j.product(product_id="ppr5008604049")["data"]
price = p["price"]
print(p["title"], price["current_min"], price["current_max"], price["regular_min"],
      price["price_type"], price["coupon"], p["rating"], p["review_count"])
v = p["variants"][0]
print(v["sku"], v["upc"], v["color"], v["size"], v["online_stock"])
near = j.store_availability(v["sku"], zip="90012")["data"]
print(near["stores_with_stock"], near["total_quantity"])
for st in near["stores"]:
    print(st["name"], st["quantity"], st["status"], st["distance_miles"])

# --- Stores, then today's public coupon codes.
for st in j.stores(zip="75024")["data"]["stores"][:3]:
    print(st["store_id"], st["name"], st["city"], st["services"])
for c in j.coupons()["data"]["coupons"]:
    print(c["code"], c["channel"], c["headline"], c["ends_at"])

# --- Review text (slow: usually 15-90s, up to about 3 minutes).
rv = j.reviews(product_id="ppr5008604049", sort="most_helpful")["data"]
print(rv["total_reviews"], rv["displayed_reviews"], rv["matching_reviews"],
      rv["average_rating"], rv["rating_distribution"], rv["recommended_percent"])
for r in rv["reviews"][:3]:
    print(r["rating"], r["title"], r["author"], r["submitted_at"],
          r["helpful_votes"], r["verified_purchaser"], r["incentivized"], r["syndicated"])

# --- Questions and every answer, with who answered.
qa = j.questions(product_id="ppr5008212471")["data"]
print(qa["total_questions"], qa["total_answers"])
for q in qa["questions"][:3]:
    print(q["question"], q["answer_count"])
    for a in q["answers"]:
        print("  ", a["author_type"], a["ai_label"], a["text"][:80])
```

`search`, `category`, `brand` and `deals` share one grid: 48 products per
page, at most 25 pages (1,200 items deep), with `total` and `total_pages`.
Any facet from `facets` works in `filters` as `{facets[].id: value}` (one
value or a list, facets combined with AND); `brand`, `color`, `size`,
`price_range` and `deal` (a Deals & Promotions label) are first-class
arguments, each one value or a list. Search returns `corrected_query` when
the site autocorrects a keyword and `redirected_to` when it sends a keyword
(doorbusters) to a deal or category listing; `exact=True` skips the
automatic category narrowing. `deals` lists `clearance` (default), `sale`,
`black_friday`, `big_buy`, `limited_time_special`, `best_value`,
`gotta_have_it`, `closeout` and `bogo`, or any `label` verbatim, across all
products or one `department`. Prices are product-level ranges (regular,
sale and clearance min / max, `percent_off`, `price_type`) plus the
after-coupon price and its code: JCPenney does not expose a price per size
or color. Variants carry an online stock level (high / low / out), not a
count. `store_availability` takes a product's `variants[].sku` and returns
real unit counts at the 5 nearest stores. `reviews` returns up to 98 review
texts (default 38), sorted `most_recent` (default), `most_helpful`,
`highest_rating`, `lowest_rating` or `relevance`, optionally one star
`rating`; `total_reviews` counts every language, `displayed_reviews` the
English reviews JCPenney lists, `matching_reviews` those under the sort and
filter. Each review carries `verified_purchaser`, `incentivized`,
`syndicated` with `syndication_source`, photos, videos, secondary ratings
(Quality, Value...) and the brand's response. `questions` returns up to 50
questions (default 10, no sort option) with every answer's `author_type`
(`brand`, `retailer` for JCPenney staff, `ai`, `customer`) and `ai_label`
(AI-Generated / AI-Assisted). Both are slower than the other endpoints
(usually 15-90s, up to about 3 minutes) and failed calls are not charged.
Reviewer age, gender and IP addresses are never returned. No price history,
international sites, account offers or JCPenney Rewards balances, or
checkout: to track clearance prices, poll and store your own.

### 36. Sporting Goods -- Dick's Sporting Goods

dickssportinggoods.com (US, USD), namespace `dicks`, 9 endpoints, 1 credit
each except `product` and `reviews` (2 credits): `search`, `product`,
`products`, `reviews`, `category`, `brand`, `deals`, `store_availability`,
`suggestions`. No `country`: the US site only. `product` and `reviews` take
`product_id` or a product `url`; `products` takes up to 5 `product_ids`;
`category` takes a `/f/` or `/c/` `path`, a `url` or a `category_id`;
`store_availability` takes a list of `skus` plus `zip` (or `lat` + `lng`).
Every method raises the request timeout to at least 120s; `product` and
`reviews` raise it to 240s (usually 20-75s, up to about 2.5 minutes).

```python
from scavio import ScavioClient

client = ScavioClient()
d = client.dicks

# --- Clearance: 48 items per page by default, up to 144.
clr = d.deals(type="clearance", sort="savings")["data"]
print(clr["label"], clr["total"], clr["total_pages"])
for item in clr["items"][:5]:
    print(item["id"], item["title"], item["price"], item["price_max"],
          item["list_price"], item["percent_off"], item["is_pinned"],
          item["scheduled_prices"])

# --- Facet values feed filters as {facet id: value}.
for facet in clr["facets"][:3]:
    print(facet["id"], facet["label"], [(v["value"], v["count"]) for v in facet["values"][:3]])
found = d.search("running shoes", brand="HOKA", filters={"5495": "Men's"})["data"]
print(found["total"], found["did_you_mean"], found["redirected_to"])

# --- One product: prices differ per SKU (size / color), then store units.
p = d.product(product_id="23FHQMCLFTN9GTXBLMNS")["data"]
print(p["title"], p["price"]["min"], p["price"]["max"], p["is_clearance"])
for v in p["variants"][:5]:
    print(v["sku"], v["color"], v["size"], v["price"], v["list_price"],
          v["is_clearance"], v["online_units"])
skus = [v["sku"] for v in p["variants"][:2]]
near = d.store_availability(skus, zip="60601")["data"]
print(near["stores_with_stock"], near["sku_totals"])
for st in near["stores"][:3]:
    print(st["name"], st["distance_miles"], [(s["sku"], s["units"]) for s in st["skus"]])

# --- The 15 newest reviews plus rating stats.
r = d.reviews(product_id="26UNDMFITN1HRI9WUAETC")["data"]
print(r["stats"]["total"], r["stats"]["average"], r["stats"]["distribution"])
for rev in r["reviews"][:3]:
    print(rev["rating"], rev["title"], rev["submitted_at"])
```

`search`, `category`, `brand` and `deals` share one grid: 48 items per page
by default, up to 144 (`page_size`), with `total` and `total_pages`, sorted
by `relevance`, `top_sellers`, `savings`, `price_low_to_high`,
`price_high_to_low`, `featured`, `new_arrivals` or `brand_az`. Any facet
from `facets` works in `filters` as `{facets[].id: value}` (one value or a
list, facets combined with AND); `min_price` / `max_price` are approximate.
Merchandised items are flagged `is_pinned` and can make page 1 a few items
longer than `page_size`. Search returns `did_you_mean` for a misspelled
query and follows keywords Dick's sends to a landing page (`clearance`,
`golf balls`), reported as `redirected_to`. `scheduled_prices` are the
retailer's own planned offer-price windows and can change: not a forecast
or price history. `deals` lists `clearance` (default), `sale` or
`weekly_deals`. Prices differ per size and color, so `product` lists every
SKU with its own price, list price, `is_clearance`, `online_units`, UPC and
`buyable` flag; `products` is the cheap style-level summary for up to 5
ids. `reviews` returns the 15 newest reviews with full text and the rating
stats: no paging, sort or star filter, and questions and answers are counts
only. `store_availability` takes SKUs from `product` and returns unit counts
at up to 100 DICK'S, Golf Galaxy (`chain="golf_galaxy"`) or Public Lands
(`chain="public_lands"`) stores, with each store's address, phone, hours and
distance; there is no standalone store locator, and an unknown SKU reads 0
everywhere. No price history, ScoreCard prices or points, international
sites, account data or checkout: to track clearance prices, poll and store
your own.

### 37. Sneakers -- Foot Locker

Foot Locker, namespace `footlocker`, 10 endpoints, 1 credit each: `search`,
`product`, `category`, `brand`, `deals`, `releases`, `stores`,
`store_availability`, `reviews`, `questions`. `country` picks the
storefront: `us` (footlocker.com, USD, default), `ca` (CAD, `language` en
or fr), `gb` (GBP), `de`, `fr`, `it`, `es`, `nl`, `be` (`language` nl or
fr), `at`, `ie` (EUR), `au` (AUD) or `nz` (NZD); titles come in the
storefront's language. Search, product, category, brand and deals (`sale`,
`discount_eligible`) work on all 13; `exclusives` on us and ca; `releases`
on us, ca and gb (gb has no prices or reservation windows); `stores`,
`store_availability`, `reviews` and `questions` are US only. Every method
raises the request timeout to at least 120s; `reviews` and `questions`
raise it to 240s (usually 25-90s, up to about 3-4 minutes).

```python
from scavio import ScavioClient

client = ScavioClient()
fl = client.footlocker

# --- Search: 48 items per page, any storefront, data_as_of on every listing.
res = fl.search("nike dunk", country="de", sort="price_low_to_high")["data"]
print(res["currency"], res["total"], res["total_pages"], res["data_as_of"], res["redirected_to"])
for item in res["items"][:5]:
    print(item["id"], item["title"], item["price"], item["list_price"],
          item["percent_off"], item["lowest_price_30d"])

# --- Facet values feed filters as {facet id: value}.
for facet in res["facets"][:3]:
    print(facet["id"], facet["label"], [(v["value"], v["count"]) for v in facet["values"][:3]])
mens10 = fl.brand(brand="New Balance", filters={"mensShoesSize": "10.0"})["data"]
print(mens10["brand"], mens10["total"])

# --- One product: availability is yes / no per size, never unit counts.
p = fl.product(product_id="Q5495005")["data"]
print(p["title"], p["price"], p["launch"])
for size in p["sizes"][:5]:
    print(size["size"], size["available"], size["ship"], size["pickup"],
          size["stores_available"])

# --- Which nearby stores show size 10.0 as available (US).
near = fl.store_availability(product_id="W2288111", size="10.0", zip="10001")["data"]
print(near["stores_with_availability"])
for st in near["stores"][:3]:
    print(st["name_secondary"], st["distance_miles"], st["available"], st["sizes_available"])

# --- The release calendar: monitoring data only.
cal = fl.releases(status="upcoming", brand="Jordan")["data"]
for r in cal["releases"][:5]:
    print(r["launch_at"], r["title"], r["style"], r["retail_price"], r["heat_level"],
          r["reservation"]["status"])

# --- Reviews (slow): 1-98 with full text, sort and star filter.
rv = fl.reviews(product_id="Q5495005", sort="most_helpful", limit=30)["data"]
print(rv["stats"]["average_rating"], rv["stats"]["rating_distribution"])
for review in rv["reviews"][:3]:
    print(review["rating"], review["title"], review["submitted_at"])
```

`search`, `category`, `brand` and `deals` share one grid: 48 items per page
with `total` and `total_pages`, sorted by `relevance`, `price_low_to_high`,
`price_high_to_low`, `new_arrivals`, `top_rated`, `name_az` or `brand_az`.
Filter by `brand` (any case), `gender`, `color`, `price_range`, `on_sale`,
or any facet from `facets` via `filters` as `{facets[].id: value}` (one
value or a list, filters combined with AND). Listings can be a few hours
old: `data_as_of` says when each one was built. A bare brand keyword
(`nike`, `hoka`) is answered with that brand's listing and reported as
`redirected_to`; a keyword the site sends to a landing page without a
product listing is an unbilled 400 pointing to `brand`, `category` or
`deals`. `product` lists every colorway with its price and every size with
`available`, `ship`, `pickup` and `stores_available` (how many stores show
the size as available: a store count, not units); European storefronts add
`lowest_price_30d`. `releases` is the release calendar as monitoring data:
launch date and time, retail price, colorway, style code, heat level, size
run and reservation windows where the storefront runs them; nothing here
enters, reserves or buys a release. `store_availability` covers Foot Locker
banner stores only (no Kids Foot Locker or Champs) and answers yes / no.
Unknown SKUs, categories and brands are a charged 404. No search
suggestions, member (FLX) prices or account data, price history or
checkout: to track prices, poll and store your own.

### 38. Fan Merchandise -- Fanatics

Fanatics merchandise and product data (jerseys, hats, fan gear,
collectibles; not sportsbook odds), namespace `fanatics`, 5 endpoints, 1
credit each: `search`, `product`, `browse`, `deals`, `reviews`. `country`
picks the storefront: `us` (fanatics.com, USD, default), `gb` (GBP), `de`,
`fr`, `es`, `it` (EUR), `jp` (JPY) or `ca` (CAD, `language` en or fr);
titles come in the storefront's language. `site` reads a US league store
(with country us): `fanatics` (default), `nflshop`, `mlbshop`, `nhlshop` or
`mlsstore`; the same product ids work on every store, but department and
filter ids are per store (Jerseys is 8011 on fanatics.com, 14012 on NFL
Shop): take them from the facets of the store you query. `search`, `product`,
`browse` and `deals` take both; `reviews` is US only (fanatics.com). Every
method raises the request timeout to at least 120s; `reviews` raises it to
300s (usually 20-90s, up to about 4 minutes).

```python
from scavio import ScavioClient

client = ScavioClient()
fan = client.fanatics

# --- Search: up to 72 items per page, data_as_of on every listing.
res = fan.search("chiefs jersey", sort="price_low_to_high")["data"]
print(res["total"], res["total_capped"], res["corrected_query"], res["data_as_of"])
for item in res["items"][:5]:
    print(item["id"], item["title"], item["price"], item["regular_price"],
          item["with_code_price"], item["price_label"], item["ship_by"])

# --- Facet values feed filters as {filter: value}; ids feed browse().
for facet in res["facets"][:3]:
    print(facet["id"], facet["label"], [(v["label"], v["filter"], v["value"]) for v in facet["values"][:3]])

# --- A team's hats, or a league store (NFL Shop): same product ids, its own department ids.
hats = fan.browse(team_id=3372, department_id=8008, price_band="25_50")["data"]
print(hats["browse"]["team"], hats["browse"]["department"], hats["total"])
nfl = fan.search("mahomes jersey", site="nflshop")["data"]
print(nfl["site"], nfl["total"])

# --- One product: regular / sale / clearance / with-code price, stock level per size.
p = fan.product(product_id="3892922")["data"]
print(p["title"], p["price"], p["sale_price"], p["clearance_price"], p["with_code_price"])
print(p["coupon"], p["flags"], p["customizable"], p["personalization"])
for size in p["sizes"]:
    print(size["size"], size["available"], size["stock_level"], size["ship_by"],
          size["est_delivery_from"], size["est_delivery_to"])

# --- Sale and clearance listings, other storefronts in local currency.
sale = fan.deals(type="clearance", league_id=25)["data"]
print(sale["count"], sale["total"])
de = fan.deals(country="de")["data"]
print(de["currency"], de["total"], de["data_as_of"])

# --- Reviews (slow): style rollup, so each review names its product.
rv = fan.reviews(product_id="3892922", sort="most_recent", limit=30)["data"]
print(rv["stats"]["average"], rv["stats"]["fit"], rv["ai_summary"])
for review in rv["reviews"][:3]:
    print(review["product_id"], review["rating"], review["fit"], review["text"])
```

`search`, `browse` and `deals` share one grid: 24, 48 or 72 items per page
(default 72) with `total`, `total_capped` (the US site counts at most 9000)
and `total_pages`, sorted by `top_sellers`, `price_low_to_high`,
`price_high_to_low` or `newest` (price sorts use the current `price`, before
any promo code, not `with_code_price`). Each item carries `price`,
`regular_price`, `sale_price`, `clearance_price`, `with_code_price` (the
price with the site-wide promo code shown on the page) and `price_label`
(`coupon` means coupon-eligible; a null `with_code_price` means the code does
not lower that item). Player ids come from the players facet when the page
lists one (e.g. Lakers) or from a product's `player`.
Filter by `gender`, ids (`league_id`, `team_id`, `player_id`,
`department_id`, `brand_id`, `collection_id`; `browse` and `deals`) or any
facet value via `filters` as `{filter: value}`, one value per filter;
`price_band` and `on_sale` are on `browse` (price bands are not on jp). A
league alone is a landing page: combine it with another id or a filter.
`data_as_of` says when Fanatics built each listing; misspellings come back
as `corrected_query`. `product` lists every size with `stock_level` (low /
out: a level, never a unit count), ship-by and delivery estimates, the
current promo code, personalization fields with the team roster (prices
already include personalization), and jersey assurance / authentic flags.
`reviews` returns real text with 4 sorts and a star filter (1-50, default
10), fit / quality / value, and the site's own AI-written summary
(`ai_summary`); Fanatics pools reviews across a style, so check each
review's `product_id`. Unknown products are a charged 404. No search
suggestions, store locator or store stock, Q&A, FanCash, member pricing,
unit counts, price history or checkout: to track jersey sale prices, poll
and store your own.

### 39. Grocery -- Carrefour

Carrefour grocery prices by store, promotions, Nutri-Score and stores,
namespace `carrefour`, 9 endpoints, 1 credit each: `search`, `product`,
`reviews`, `category`, `promotions`, `suggestions`, `stores`,
`store_availability`, `store`. carrefour.fr (France) serves every endpoint;
`search` and `product` also take `country` `ar` (Argentina, ARS), `ro`
(Romania, RON) or `be` (Belgium, EUR, `language` fr or nl; 2 credits). Data
comes back in the market's language: French titles, labels and ingredients
on fr. Without `store` a price is carrefour.fr's national online price; pass
a store ref from `stores()` (`store_ref` or `pickup_refs[].ref`) or
`store_availability()` (`stores[].store.ref`) for that store's shelf price
and assortment. Every method raises the request timeout to at least 120s.

```python
from scavio import ScavioClient

client = ScavioClient()
cf = client.carrefour

# --- Search: national online price, unit price, promotion, Nutri-Score.
res = cf.search("nutella")["data"]
print(res["total"], res["store"], res["price_scope"], res["currency"])
for item in res["items"][:5]:
    print(item["ean"], item["title"], item["price"], item["unit_price_label"],
          item["nutriscore"], item["promotion"])

# --- Stores near a postal code; a store ref scopes prices to that store.
stores = cf.stores(postal_code="69003")["data"]["stores"]
for s in stores[:3]:
    print(s["store_ref"], s["name"], s["banner"], s["distance_km"], s["slug"])
local = cf.search("nutella", store="840093")["data"]
print(local["store"], local["price_scope"], local["total"])

# --- One product: ingredients, allergens, nutrition per 100 g, rating.
p = cf.product(ean="3017620422003")["data"]
print(p["title"], p["price"], p["unit_price"], p["unit"], p["ecoscore"])
print(p["ingredients"], p["allergens"])
for row in p["nutrition"]["per_100"]["values"]:
    print(row["nutrient"], row["quantity"])

# --- Promotions: catalogue, immediate, loyalty-card (member) or festive.
promo = cf.promotions(type="loyalty", category="Boissons")["data"]
for item in promo["items"][:3]:
    d = item["promotion"]
    print(item["title"], d["label"], d["loyalty_only"], d["discounted_price"],
          d["initial_price"], d["ends_at"])

# --- Which nearby stores carry a product (yes / no, no price), store detail with fuel.
av = cf.store_availability("3017620422003", "69003")["data"]
print(av["available_count"], [(s["store"]["ref"], s["available"]) for s in av["stores"][:3]])
st = cf.store(slug="venissieux")["data"]
print(st["store"]["name"], st["store"]["next_slots"])
if st["fuel"]:
    for f in st["fuel"]["prices"]:
        print(f["fuel"], f["price_per_litre"], f["updated_at"])

# --- Verified-purchase reviews, and other markets (search / product only).
rv = cf.reviews("8006530256179", sort="lowest_rated", limit=20)["data"]
print(rv["total"], [(r["author"], r["rating"], r["text"]) for r in rv["reviews"][:2]])
be = cf.search("chocolat", country="be", language="nl")["data"]
print(be["country"], be["language"], be["currency"], be["total"])
```

`search`, `category` and `promotions` share one grid (30 items per page on
fr; ar and ro 24, be 36) with `total`, `total_pages` and every facet; filter
by `brand`, `promotion`, `nutriscore`, `organic`, `carrefour_brands` or
`min_price` / `max_price`, and sort by `relevance`, `price_low_to_high`,
`price_high_to_low`, `unit_price_low_to_high`, `unit_price_high_to_low` or
`top_rated` (ar and ro: relevance and the price sorts; be: relevance). Each
item carries `price`, `unit_price` with `unit_price_label` (per kg / L),
`nutriscore`, `ecoscore` and `promotion` (`type`, `label`, `loyalty_only` for
loyalty-card prices, `discounted_price`, `initial_price`, `quantity`,
`starts_at`, `ends_at`). On multi-buy deals ("Le 2ème à -50%") the prices
cover `quantity` items and `discounted_price` is None when the site does not
price the deal. Store prices differ from national ones (Nutella 400 g: 3.99
national, 3.69 at two stores, 4.61 at another). `reviews` returns 1-50
verified-purchase reviews (default 10) with 4 sorts, a star filter and
`offset` paging; authors appear as published (first name and last initial).
`stores` finds stores by postal code or `lat` / `lng`, optionally with one
`service` (`drive`, `station_service`...). `store` returns services, weekly
hours, drive hours, the next pickup slots as shown and, at stores with a fuel
station, fuel prices per litre with update times. Failed calls are not
charged; a not-found is a charged 404. No Q&A, printed leaflet,
delivery-slot booking, cart, loyalty account data or price history: to track
prices, poll and store your own. Spain, Italy, Poland, Brazil and the Middle
East sites are not covered.

### 40. Marketplace -- Allegro

Allegro offers, every seller's price for one product, sellers and seller
feedback, namespace `allegro`, 7 endpoints, 2 credits each: `search`,
`offer`, `product`, `product_offers`, `seller`, `seller_feedback`,
`category`. Every endpoint takes `country`: `pl` (allegro.pl, PLN, default),
`cz` (allegro.cz, CZK), `sk` (allegro.sk, EUR) or `hu` (allegro.hu, HUF).
Titles, parameters and labels come back in the site's language (Polish on
pl). An offer is one seller's listing (`offer_id`); a catalogue product
(`product_id`) groups many sellers' offers, and `product_offers()` lists every
seller's price for it. sk and hu calls can take up to about a minute; every
method raises the request timeout to at least 120s.

```python
from scavio import ScavioClient

client = ScavioClient()
al = client.allegro

# --- Search: price, price with delivery, sold count, seller, sponsored flag.
res = al.search("laptop", sort="price_low_to_high", condition="new")["data"]
print(res["total"], res["total_pages"], res["currency"], res["language"])
for item in res["items"][:5]:
    print(item["offer_id"], item["title"], item["price"], item["price_with_delivery"],
          item["sold_count"], item["seller"]["login"], item["placement"])

# --- One offer: 30-day lowest price on a discount, stock, delivery, seller.
o = al.offer(offer_id="18801787032")["data"]
print(o["price"], o["original_price"], o["lowest_price_30d"], o["discount_percent"])
print(o["stock"], o["sold_count"], o["seller"]["login"], o["seller"]["company_name"])
for d in o["delivery"][:3]:
    print(d["method"], d["price"], d["eta_text"])

# --- A catalogue product, then every seller's offer for it (price monitoring).
p = al.product(product_id="90d08230-e02a-4210-913d-d417453321b8")["data"]
print(p["title"], p["lowest_price"], p["offer_count"], p["rating"]["average"])
print(p["featured_offer"]["price"], p["featured_offer"]["seller"]["login"])
for r in p["reviews"][:3]:
    print(r["rating"], r["author"], r["text"])
offers = al.product_offers(product_id=p["product_id"],
                           sort="price_with_delivery_low_to_high")["data"]
for of in offers["offers"][:5]:
    print(of["seller"]["login"], of["price"], of["price_with_delivery"],
          of["smart"], of["is_featured"])

# --- A seller's offers, then the seller's feedback score.
s = al.seller("Yupilo_pl", query="lenovo", category="komputery")["data"]
print(s["seller"]["is_business"], [(c["name"], c["slug"]) for c in s["categories"]])
fb = al.seller_feedback("Yupilo_pl")["data"]
print(fb["summary"]["positive_percent"], fb["summary"]["super_seller"],
      fb["summary"]["member_since"])

# --- A category, and another market (Hungarian titles, HUF prices).
cat = al.category(category_id=491, sort="popularity")["data"]
print(cat["category"]["name"], cat["category"]["breadcrumb"], cat["total"])
hu = al.search("laptop", country="hu")["data"]
print(hu["currency"], hu["items"][0]["title"], hu["items"][0]["price"])
```

`search`, `category` and `seller` share one grid: 60 organic offers per page
(sponsored slots on top), up to 100 pages, exact `total` and every facet.
Sort by `relevance`, `price_low_to_high`, `price_high_to_low`,
`price_with_delivery_low_to_high`, `price_with_delivery_high_to_low`,
`popularity`, `ending_soonest` or `newest`; filter by `min_price` /
`max_price`, `condition` (`new` / `used`), `smart`, and on pl only
`buying_format` (`buy_now` / `auction`) and `deals` (Allegro's deals zone,
Black Weeks included while it runs); both pl-only filters are a 400
elsewhere. Each item carries `price`, `price_with_delivery`, `condition`,
`is_auction`, `discount_percent` and `lowest_price_30d`, the seller
(`super_seller`, `positive_feedback_percent`, `is_business`), `sold_count`,
`smart`, `placement` (regular, promoted, sponsored or featured) and `source`
(`allegro_lokalnie` for Allegro Lokalnie offers inside pl results).
`lowest_price_30d` is the EU disclosure Allegro shows next to a discount (the
lowest price in the 30 days before it): None without a discount, and not a
price history. `sold_count` is None on auctions and on cz, sk and hu offer
pages. `offer` returns the auction state (current price, minimum next bid,
ends at, has bids; no bid history), every parameter with GTIN and brand,
delivery methods, returns, warranty and `company_name` for business sellers.
`product` returns `lowest_price`, `offer_count`, the featured (buy box) offer,
the star distribution, review aspects and the first 20 reviews as shown on
the page. `seller` returns id, login, `is_business` and the seller's
categories (`slug` feeds `category`); super seller status, positive percent
and member since come from `seller_feedback` (20 ratings per page, no buyer
identity). Failed calls are not charged; a not-found is a charged 404. No
search suggestions, bidding, buying or checkout, Allegro Lokalnie as its own
source, Smart! account data, seller revenue, seller addresses or tax ids,
price history or reviews past the first 20: to track prices, poll and store
your own.

### 41. Lead Enrichment -- `company.enrich()`

Turn a business website or a Google Maps place_id into contact data,
namespace `company`, 1 endpoint: `enrich(url=None, place_id=None)`. Provide
`url` or `place_id`; one of the two is required (the SDK raises
`ScavioError` before sending when both are missing). Returns the company's
published emails, phone numbers (E.164), social profiles and contact
page, plus the owner or founder's name and title with the page that names
them. 10 credits from a `url`, 20 from a `place_id` (1 when the listing has no
readable website); a website that cannot be reached is not charged, and
`credits_used` in the response is the exact charge. A call reads several pages
and usually takes 10-45s, but a slow site can take about 2 minutes, so
`enrich()` raises the request timeout to at least 180s.

```python
from scavio import ScavioClient

client = ScavioClient()

# --- From a website (10 credits). A bare domain works.
res = client.company.enrich("https://reliantplumbing.com")
co = res["data"]["company"]
print(co["name"], co["domain"], co["emails"], co["phones"])
print(co["socials"].get("facebook"), co["contact_page"])
owner = res["data"]["owner"]  # None when no page names an owner
if owner:
    print(owner["name"], owner["title"], owner["source_url"],
          owner["email"], owner["email_status"])
print(res["credits_used"])

# --- After a Google Maps search: enrich each result by place_id (20 credits).
places = client.google.maps_search("plumbers in Austin")["local_results"]
for place in places[:3]:
    lead = client.company.enrich(place_id=place["place_id"])["data"]
    print(lead["company"]["name"], lead["company"]["website"],
          lead["company"]["emails"], lead["company"]["phones"])
```

`socials` keys are `facebook`, `instagram`, `linkedin`, `x`, `tiktok`,
`youtube` and `pinterest`, present only when found. `owner.email_status` is
`published` when an address on the site matches the owner's name, otherwise
`not_found` with `owner.email` None. Each call reads the home page, up to 3
contact, about or team pages, and the privacy and terms pages. Social profile
links (Facebook, Instagram, LinkedIn...) are rejected as `url` with a 400: pass
the business's own site. When both `url` and `place_id` are sent, `url` is the
site that gets read.

### 42. Classifieds -- OLX

OLX Europe classifieds (used goods, cars, real estate, jobs), namespace
`olx`, 9 endpoints, 1 credit each: `search`, `offer`, `seller`,
`seller_ads`, `filters`, `categories`, `locations`, `suggestions`,
`similar`. OLX Europe only: `country` is `pl` (olx.pl, PLN, default), `ro`
(olx.ro, RON), `pt` (olx.pt, EUR), `bg` (olx.bg, EUR), `ua` (olx.ua, UAH),
`kz` (olx.kz, KZT) or `uz` (olx.uz, UZS); `filters` and `similar` are pl, ro,
pt, bg and ua only. OLX Brasil, olx.in and other OLX-branded sites are not
covered. Titles, params and labels come back in the site's language (Polish
on pl; Russian by default on kz and uz, `language="kk"` / `"uz"` for Kazakh
or Uzbek on `search`, `seller_ads` and `offer`). Every method raises the
request timeout to at least 120s.

```python
from scavio import ScavioClient

client = ScavioClient()
olx = client.olx

# --- Search: promoted ads are interleaved and flagged; 1,000-result cap.
res = olx.search(query="iphone", sort="newest", seller_type="private")["data"]
print(res["total"], res["total_capped"], res["promoted_count"], res["currency"])
for item in res["items"][:5]:
    print(item["id"], item["title"], item["price"]["value"], item["condition"],
          item["location"]["city"], item["refreshed_at"], item["is_promoted"])

# --- Discover a category's filters, then search with them.
f = olx.filters(84)["data"]
for flt in f["filters"][:5]:
    print(flt["key"], flt["label"], flt["kind"], flt["send_as"])
cars = olx.search(category_id=84, filters={"filter_float_year:from": 2018,
                                           "filter_float_milage:to": 100000})["data"]

# --- Places and categories for the location and category filters.
loc = olx.locations("Warszawa")["data"]["locations"][0]
print(loc["city"], loc["city_id"], loc["region_id"])
near = olx.search(query="rower", city_id=loc["city_id"], distance_km=30)["data"]
top = olx.categories()["data"]["categories"]
print([(c["id"], c["name"], c["count"]) for c in top[:5]])

# --- One ad, its seller, the seller's ads and similar ads.
ad = olx.offer(offer_id="1107557408")["data"]
print(ad["title"], ad["price"], ad["category"]["breadcrumb"], ad["seller"])
s = olx.seller(2547532895)["data"]
print(s["is_business"], s["business_name"], s["member_since"], s["active_ads"])
ads = olx.seller_ads(2547532895, sort="price_low_to_high")["data"]
sim = olx.similar(offer_id="1107557408")["data"]
print(ads["total"], sim["count"])

# --- olx.uz: Russian titles by default; y.e. prices come converted to UZS.
uz = olx.search(query="iphone", country="uz")["data"]
for item in uz["items"]:
    p = item["price"]
    if p["original_currency"]:  # e.g. 529 UYE -> 6334404.7 UZS
        print(p["value"], p["currency"], p["original_value"], p["original_currency"])
```

`search` and `seller_ads` share one grid: up to 50 ads per page (default 40;
promoted ads come on top, each flagged `is_promoted` with
`promoted_position`, `include_promoted=False` drops them), and OLX lets
anyone page through the first 1,000 results only (`total_capped`; kz and uz
hide large totals, so `total` is None there). Sort by `relevance`, `newest`
(last refresh, not first posting: sellers can refresh an ad),
`price_low_to_high` or `price_high_to_low`; filter by `min_price` /
`max_price`, `condition`, `seller_type` (`private` / `business`),
`olx_delivery` (not on kz or uz), `with_photos`, `region_id` / `city_id` /
`district_id` with `distance_km`, and the category's own `filter_*` keys
from `filters()`. A query with no exact match returns the closest ads. When
the site converts a price (olx.uz y.e. to UZS, EUR to RON on ro, USD / EUR
to UAH on ua), `price["value"]` is the converted figure and
`original_value` / `original_currency` keep what the seller entered. Jobs
carry `salary`. Private sellers' names, phone numbers, emails, exact map
positions, last-seen times and car VINs are never returned, and phone
numbers and emails in ad text are replaced; `business_name` is set for
business sellers only. OLX shows no seller ratings or reviews. Failed calls
are not charged; a not-found is a charged 404, and an ended ad answers the
same 404 as a missing one ("not found or no longer active"). No view
counts, phone numbers, messaging, delivery prices, checkout, average prices,
notifications or price history: to watch for new listings or track prices,
poll `sort="newest"` and store your own.

### 43. Grocery -- Kroger, QFC, Fred Meyer and Jay C Food Stores

Kroger grocery data, namespace `kroger`, 8 endpoints: `search`, `product`,
`prices`, `stores`, `category`, `deals`, `coupons`, `suggestions`. Every
method takes `banner`: `kroger` (kroger.com, default), `qfc` (QFC, qfc.com:
Washington and Oregon), `fred_meyer` (Fred Meyer, fredmeyer.com: the
Pacific Northwest and Alaska, grocery plus general merchandise, apparel and
home) or `jaycfoods` (Jay C Food Stores, jaycfoods.com: southern Indiana).
Other Kroger banners (Ralphs, King Soopers, Fry's, Harris Teeter,
Smith's...) are not supported yet. Prices are integer cents (`price` 399 =
$3.99) and differ by banner and by store. Every method raises the request
timeout to at least 120s.

```python
from scavio import ScavioClient

client = ScavioClient()
kroger = client.kroger

# --- Search: prices are those of a store the site chooses (returned in store).
res = kroger.search("coffee", banner="qfc")["data"]
print(res["total"], res["count"], res["store"]["location_id"], res["store"]["name"])
for p in res["products"][:5]:
    print(p["upc"], p["name"], p["price"], p["promo_price"], p["price_display"])

# --- A specific store: find it, then price up to 25 UPCs there.
stores = kroger.stores(zip="97201", banner="fred_meyer")["data"]["stores"]
store_id = stores[0]["location_id"]
prices = kroger.prices(store_id, ["0001111050438"])["data"]
for item in prices["items"]:
    print(item["upc"], item["price"], item["promo_price"], item["in_stock"],
          item["stock_level"], item["quantity"], item["aisle"])
print(prices["not_found"])

# --- Product detail, a category listing and this week's digital deals.
milk = kroger.product(upc="0001111050438", banner="fred_meyer")["data"]
print(milk["name"], milk["price"], milk["rating"], milk["store_location"])
beer = kroger.category(taxonomy_id="08190", slug="Import-Beer", banner="qfc")["data"]
deals = kroger.deals(banner="qfc")["data"]
print(beer["category"], beer["total"], deals["deals_week"], deals["total"])

# --- Digital coupons at one store (listed, never clipped) and suggestions.
c = kroger.coupons(store_id="70100011", category="Dairy")["data"]
print(c["total_at_store"], c["has_more"], [x["title"] for x in c["coupons"][:3]])
print(kroger.suggestions("almond mi", banner="qfc")["data"]["suggestions"])
```

`search`, `product`, `category` and `deals` return the prices, promotions,
stock and aisle of a store the site chooses for the request (`store`: it can
change between calls and cannot be picked). For one store's price, stock and
aisle, take a `location_id` from `stores()` and pass it as `store_id` to
`prices()`; QFC store ids start with 705, Fred Meyer ids with 701, and 024
ids are Jay C Food Stores or Kroger stores, told apart by the store's own
record (a Jay C `store_id` works without `banner`). `search`,
`category` and `deals` serve the first page only (up to 24 products) and
cannot be sorted: `page` above 1 is a 400 and is not charged. `in_stock` is
None when the store has no stock record for the item. Ratings are average,
count and star distribution; review text is not available. `stores()` takes
exactly one of `zip`, `query` or `store_id` and returns fuel center
locations, not fuel prices. `coupons()` pages 24 at a time (`has_more`) and
only lists coupons: no account is used and nothing is clipped. `deals()` is
the weekly digital deals list; the printed weekly ad circular is not
available. 2 credits for `search` and `product`, 3 for `prices`, 1 for the
rest. Failed calls are not charged; an unknown UPC or store id is a charged
404.

### 44. Grocery -- Publix weekly ad, BOGO deals and store prices

Publix grocery data, namespace `publix`, 11 endpoints at 1 credit each:
`search`, `product`, `category`, `categories`, `weekly_ad`, `extra_savings`,
`coupons`, `savings_search`, `order_ahead`, `stores`, `suggestions`. Every
price endpoint is store-scoped: pass `store_id`, a Publix store number from
`stores()` (str or int). Prices and promotions differ by store. Every method
raises the request timeout to at least 120s.

```python
from scavio import ScavioClient

client = ScavioClient()
publix = client.publix

# --- Find a store: store_id feeds every other method.
stores = publix.stores(zip="33101", limit=5)["data"]["stores"]
store_id = stores[0]["store_id"]
print(store_id, stores[0]["name"], stores[0]["weekly_ad_break_day"])

# --- This week's ad at that store: BOGO, sale prices, multi-buys.
ad = publix.weekly_ad(store_id, bogo_only=True)["data"]
print(ad["ad"]["start_date"], ad["ad"]["end_date"], ad["count"])
for item in ad["items"][:5]:
    print(item["title"], item["savings_text"], item["deal_type"], item["price"])

# --- Search: price is a number only when Publix shows one (promo or order-ahead).
res = publix.search("chicken", store_id, on_sale=True, sort="savings_amount")["data"]
for p in res["items"][:5]:
    print(p["item_code"], p["title"], p["aisle"], p["price"], p["price_text"], p["promo"])

# --- Pub Subs and the deli / bakery order-ahead menu, with this store's prices.
subs = publix.order_ahead(store_id)["data"]
print([(s["title"], s["price"]) for s in subs["items"][:3]])

# --- Product card plus nutrition facts by Publix item code (not UPC).
sub = publix.product("90355", store_id)["data"]
print(sub["title"], sub["price"], sub["nutrition"][0]["serving_size"])

# --- Extra Savings, digital coupons (listed, never clipped), or one keyword across all.
extra = publix.extra_savings(store_id)["data"]
print(extra["period"], extra["count"])
coupons = publix.coupons(store_id)["data"]
print([(c["title"], c["value"], c["valid_to"]) for c in coupons["items"][:3]])
hits = publix.savings_search("coffee", store_id)["data"]
print([(h["saving_type"], h["title"]) for h in hits["items"][:5]])
```

Publix does not show regular shelf prices online: `price` is a number only
for items on promotion (weekly ad, BOGO, multi-buy, Extra Savings) and for
order-ahead items, and None otherwise; it is never estimated. Multi-buys
("2 for $5.00") carry `bundle` {quantity, price}. A Publix Chicken Tender Sub
was measured at $12.09 in Miami (store 1614) and $11.99 in Atlanta (store
1825). Weekly ads run Thursday to Wednesday in Florida and Wednesday to
Tuesday in Georgia and North Carolina (`weekly_ad_break_day` per store);
English ad only. `search` and `category` serve 48 items per page,
`order_ahead` 60. Products are keyed by Publix item code: Publix does not
publish UPCs, ingredients, allergens or reviews online. `category()` takes
`category_url` or `category_id` (from `categories()`); `stores()` takes `zip`,
`city` with `state`, or `store_id`. No cart or ordering. Failed calls are not
charged; an unknown item code or store id is a charged 404.

### 45. Retail -- IKEA prices by country, stock by store and product data

IKEA product data across 55 markets, namespace `ikea`, 12 endpoints at 1
credit each: `search`, `product`, `reviews`, `category`, `categories`,
`deals`, `suggestions`, `stores`, `stock`, `items`, `compare`, `as_is`.
`compare` costs 1 credit per market that answered. `country` is the market
code (default `us`); `language` one of that market's languages (ca en/fr, be
nl/fr/en, ch de/fr/it/en, us en/es ...). `product` and `reviews` raise the
request timeout to at least 180s, the rest to 120s.

```python
from scavio import ScavioClient

client = ScavioClient()
ikea = client.ikea

# --- IKEA prices by country: one article number on up to 10 markets, each in its own currency.
cmp = ikea.compare("80275887", ["de", "fr", "se", "nl", "es", "it"])["data"]
for m in cmp["markets"]:
    print(m["country"], m["found"], m["currency"], m["price"], m["previous_price"], m["price_tag"])

# --- Search one market, in one of its languages, sorted and filtered.
res = ikea.search("kallax", country="de", sort="price_asc", page_size=48)["data"]
print(res["total"], res["currency"])
for p in res["items"][:5]:
    print(p["item_no"], p["name"], p["type_name"], p["price"], p["price_tag"], p["rating_count"])

# --- Full product: measurements, materials, packaging, assembly PDFs, variants.
prod = ikea.product(item_no="20522046")["data"]
print(prod["name"], prod["type_name"], prod["price"], prod["currency"])
print(prod["packaging"]["number_of_packages"], [v["type"] for v in prod["variants"]])

# --- Stores, then stock level (not a quantity) at one store for up to 100 items.
stores = ikea.stores(country="us", query="Burbank")["data"]["stores"]
stock = ikea.stock(["20522046", "20631663"], stores[0]["store_id"])["data"]
print([(i["item_no"], i["store_availability"]["status"]) for i in stock["items"]])

# --- Deal lists, the 20 newest reviews, and one store's As-is (second-hand) offers.
deals = ikea.deals("new_lower_price", country="gb")["data"]
print(deals["total"], [(d["name"], d["price"], d["previous_price"]) for d in deals["items"][:3]])
reviews = ikea.reviews(item_no="80275887", country="de")["data"]
print(reviews["rating"], reviews["rating_count"], len(reviews["reviews"]))
asis = ikea.as_is("257")["data"]
print(asis["total"], [(o["title"], o["min_price"], o["original_price"]) for o in asis["offers"][:3]])
```

Markets: `search` and `product` cover 55, the 50 ikea.com markets (us ca gb
ie de at ch fr be nl dk se no fi ee lv lt pl cz sk hu hr si rs ro pt es it il
ae sa kw qa bh om jo eg ma in my sg ph th jp kr au nz mx cl co) plus cn
(ikea.cn), pr (Puerto Rico), do (Dominican Republic), es_islands (Canary and
Balearic islands, with `island`) and is (Iceland). `category`, `deals`,
`suggestions` and `items` serve the 50 ikea.com markets plus cn; `reviews`,
`categories`, `stores`, `stock` and `compare` the 50 ikea.com markets; `as_is`
us, gb, de, fr, se, jp, nl, es, it, pl, au, ch and at. Ukraine, Greece,
Cyprus, Bulgaria, Hong Kong, Taiwan, Indonesia and Turkey are not available.
Data comes in the market's language and prices in its own currency, never
converted: on 2026-11-13 KALLAX 80275887 was EUR 49.99 in de and nl, EUR
59.99 in fr and SEK 599 in se. Some markets (us, ca, jp, au, kr, in, my, sg,
ph ...) sell the same product under a different article number, so `found`
is False there. `reviews` returns the 20 most recent reviews the product page
shows (no paging, sort or star filter). Ratings are what each market's site
shows: many markets share one pool (KALLAX: 8,241 in Germany, Spain, Sweden),
others have their own (France 2,760, Italy 1,887) and some show none (Estonia,
Latvia, Lithuania, Israel, Iceland). `stock` is a level per store (in_stock_high, in_stock_low, out_of_stock), not
a quantity. A product call can take up to about 100 seconds. Puerto Rico,
Dominican Republic and the islands return the first 40 search results only,
and franchise products (pr, do, es_islands, is) return basic detail. Pass
article numbers as str to keep leading zeros. Failed calls are not charged;
an unknown article number, category or store id is a charged 404.

### 46. Retail -- Wayfair prices, sale and was price, reviews and delivery

Wayfair product data for wayfair.com, wayfair.ca (English or French),
wayfair.co.uk and wayfair.ie, plus Wayfair's US sites AllModern, Birch Lane,
Joss & Main and Perigold. Namespace `wayfair`, 4 endpoints at 1 credit each:
`search`, `product`, `category`, `deals`. `country` is the market (`us`
default, `ca`, `gb`, `ie`), `language` is `en` or `fr` on `ca`, and `site`
picks a US banner site (`search`, `product`, `category`). The request timeout
is raised to at least 120s.

```python
from scavio import ScavioClient

client = ScavioClient()
wayfair = client.wayfair

# --- Search: sort by price or rating, filter by sale, closeout, open box, brand id, rating.
res = wayfair.search("office chair", sort="price_asc", on_sale=True)["data"]
print(res["total"], res["total_is_approximate"], res["currency"], res["redirected_to"])
for p in res["items"][:5]:
    print(p["sku"], p["name"], p["price"], p["was_price"], p["price_label"], p["badge"])

# --- One product: price, sale price, was price, badge, stock, options, 5 reviews,
# and the delivery estimate for a ZIP (us and ca only).
prod = wayfair.product(sku="W005006988", zip="10001")["data"]
print(prod["price"], prod["sale_price"], prod["was_price"], prod["percent_off"], prod["badge"])
print(prod["rating"], prod["review_count"], prod["rating_histogram"], len(prod["reviews"]))
print([(d["name"], d["date_min"], d["text"]) for d in prod["delivery"]])

# --- Option choices carry no price: one call per option_id for its price and stock.
for choice in prod["options"][0]["choices"][:3]:
    opt = wayfair.product(sku="W005006988", option_id=choice["option_id"])["data"]
    print(choice["name"], opt["price"], opt["was_price"], opt["stock_status"])

# --- A category's grid (48 per page), another market, and the current sale events.
cat = wayfair.category(category_id="413892", sort="rating")["data"]
print(cat["category"]["name"], cat["total"], len(cat["items"]))
uk = wayfair.search("sofa", country="gb")["data"]
print(uk["currency"], [(i["name"], i["price"]) for i in uk["items"][:3]])
events = wayfair.deals()["data"]
print(events["count"], [e["title"] for e in events["events"][:5]])
```

Prices are numbers in the market's currency (USD, CAD, GBP, EUR), never
converted. `was_price` is Wayfair's strikethrough price: Wayfair's terms state
it is the manufacturer's suggested price or the highest price Wayfair offered
or sold the item at in the past, and its Sale label means a discount against a
price in the previous 90 days. Wayfair shows no price history, so poll
`price`, `sale_price`, `was_price` and `badge` on a schedule to build one.
`product` returns the 5 reviews the page shows plus the rating histogram and
review summary (no review paging). Keyword pages return 30 results (category
pages 48) and `total` is approximate. `brand` takes brand ids
(`items[].brand.id`), not names. `zip` delivery estimates are us and ca only.
`deals` lists sale events (event id, title, URL, image) without expanding
them: use `on_sale`, `closeout` or `open_box` on `search` or `category` for
products. Wayfair no longer sells in Germany or Austria. Failed calls are not
charged; an unknown SKU or category is a charged 404.

### 47. Retail -- Ashley Furniture prices, Regular Price, reviews, deals and stores

Ashley Furniture product data for ashleyfurniture.com, plus search and product
on Ashley's licensed storefronts in Canada, Mexico, the Philippines, Saudi
Arabia and Turkey. Namespace `ashley`, 6 endpoints: `search`, `product`,
`category`, `deals`, `stores`, `store`. `search` and `product` cost 2 credits
on `us` (the default) and `mx` and 1 credit on `ca`, `ph`, `sa` and `tr`;
`category`, `deals`, `stores` and `store` are us only at 2 credits. The
request timeout is raised to at least 120s.

```python
from scavio import ScavioClient

client = ScavioClient()
ashley = client.ashley

# --- Search (us): 48 per page, exact total, sort by price, newest, rating or name.
res = ashley.search("sofa", sort="price_asc")["data"]
print(res["total"], res["priced_for"])  # {'zipcode': ..., 'price_zone': ...}
for p in res["items"][:5]:
    print(p["sku"], p["name"], p["price"], p["regular_price"], p["discount_percent"])

# --- One product: price vs Regular Price, badges, stock, the first 10 reviews and Q&A.
prod = ashley.product(sku="5950418")["data"]
print(prod["price"], prod["regular_price"], prod["priced_for"], prod["stock"]["status"])
print(prod["rating"], prod["review_count"], prod["rating_histogram"], len(prod["reviews"]))

# --- A category grid (30 per page) with facet filters, and a deal event.
cat = ashley.category(path="furniture/living-room/sofas", filters={"facetUpholsteryDesign": "Chaise"})["data"]
print(cat["category"]["name"], cat["total"], [f["id"] for f in cat["facets"]])
deals = ashley.deals(event="black_friday", sort="price_desc")["data"]
print(deals["event_name"], deals["total"])

# --- Stores near a point (coordinates only), then one store's address and hours.
near = ashley.stores(40.7506, -73.9972, radius=25)["data"]
store = ashley.store(store_id=near["stores"][0]["store_id"])["data"]
print(store["name"], store["phone"], store["address"], store["hours"][0])

# --- A licensed storefront: search, then product by handle (not sku).
mx = ashley.search("sofa", country="mx")["data"]
item = ashley.product(handle=mx["items"][0]["handle"], country="mx")["data"]
print(mx["currency"], item["name"], item["price"], item["regular_price"])
```

Prices are numbers in the market's currency (USD, CAD, MXN, PHP, SAR, TRY),
never converted. `regular_price` is Ashley's own Regular Price, which Ashley's
terms define as its highest advertised price in store and online, offered to
customers using special long-term financing. Ashley prices vary by region and
there is no ZIP input: every us answer returns `priced_for` (`zipcode`,
`price_zone`), the ZIP and price zone Ashley priced that answer for, so two
calls can come back priced for different zones and consecutive pages can
overlap slightly. `product` returns the first 10 reviews the page shows plus
the rating histogram, customer photos and Q&A (no review paging). Search facets
are informational: filter with `category`. On the licensed storefronts
`search` returns up to 10 matches (`tr` its first results page) with no paging
or sort, and `product` takes `handle` or `url`, not `sku`. `deals` events are
`black_friday`, `clearance` and `hot_buys`. `stores` takes coordinates only (no
ZIP or city lookup) and lists stores alphabetically; call `store` for the
address, phone and hours. Failed calls are not charged; an unknown item number,
category or store is a charged 404.

### 48. Retail -- Maisons du Monde promo prices, reviews, store stock and marketplace sellers

Maisons du Monde (furniture and home decor) for France, Belgium (French or
Dutch), Luxembourg, the Netherlands, Germany, Spain, Italy, Portugal and
Switzerland (French, German or Italian). Namespace `maisonsdumonde`, 9
endpoints, 1 credit each: `search`, `product`, `category`, `deals`, `reviews`,
`stores`, `store`, `availability`, `seller`. Pick the market with `country`
(default `fr`) and, on Belgium and Switzerland, the language with `language`.
The request timeout is raised to at least 120s.

```python
from scavio import ScavioClient

client = ScavioClient()
mdm = client.maisonsdumonde

# --- Search: 40 per page with the exact total; price next to the crossed-out price.
res = mdm.search("table")["data"]
print(res["total"], res["currency"])
for p in res["items"][:5]:
    print(p["id"], p["name"], p["price"], p["was_price"], p["discount_percent"], p["sold_by"])

# --- The same product on another storefront: Switzerland is priced in CHF.
fr = mdm.product(id="204172")["data"]
ch = mdm.product(id="204172", country="ch", language="de")["data"]
print(fr["price"], fr["was_price"], fr["currency"], ch["price"], ch["was_price"], ch["currency"])
print([m["country"] + "/" + m["language"] for m in fr["markets"]])

# --- Black Friday, or one category's discounted items at 30% off or more.
bf = mdm.deals(country="de")["data"]
cat = mdm.deals(category="canapes-n4dc562d7bb509362a3a2102db4cbf90b6454f1f", min_discount=30)["data"]
print(bf["event"]["name"], bf["total"], cat["total"])

# --- Reviews: pooled across markets, translated into the request language.
rev = mdm.reviews("186339", sort="rating_asc")["data"]
print(rev["rating"], rev["rating_histogram"], rev["reviews"][0]["source_market"])
more = mdm.reviews("186339", sort="rating_asc", cursor=rev["next_cursor"])["data"]

# --- Stores near a postcode, then one item's stock at a store and the delivery from-price.
near = mdm.stores("75011")["data"]
stock = mdm.availability("204172", near["stores"][0]["id"])["data"]
print(stock["in_stock"], stock["quantity"], [(d["type"], d["from_price"]) for d in stock["delivery"]])

# --- A marketplace seller (fr, de, es, it) and only items sold by Maisons du Monde.
seller = mdm.seller(seller_id="2066")["data"]
print(seller["seller"]["name"], seller["seller"]["rating"], seller["total"])
own = mdm.search("chaise", sold_by="mdm", on_sale=True)["data"]
```

Prices are numbers in the market's currency, never converted, and can differ
by market: measured on 2026-11-14 on about 170 discounted sofas, Luxembourg,
the Netherlands, Germany, Spain, Italy and Portugal matched France on every
item, Belgium differed on 19, and Switzerland is priced separately in CHF
(round mirror 204172: 74.99, now 37.45 EUR on every euro market; 91.90, now
45.95 CHF). Read each market you report. `was_price` is the
crossed-out price shown next to a discount and `discount_percent` the page's
own percent off; `eco_participation` (fr) is the French furniture recycling
fee included in the price. Maisons du Monde shows no 30-day lowest price and no
price history, so poll to track changes. `search`, `product`, `category`,
`deals` and `reviews` serve all nine markets; `stores`, `store` and
`availability` serve fr, be, de, es, it, pt and ch (not nl or lu); `seller`
and the `seller` / `sold_by` filters serve the marketplace markets fr, de, es
and it. Search tiles carry `sold_by` but not the seller name (`product` has
it). The German site does not sort keyword results, so a sorted search on
`de` comes back in relevance order with a note. Reviews have no star filter
and no id, title or verified flag; a product with no reviews is a charged 404.
Home delivery is a from-price per product and market (no postcode-exact
cost). `availability` covers Maisons du Monde items only (marketplace items
are not stocked in stores). `deals` events are `black_friday` (every market
while it runs) and `second_chance` (fr: used and returned items). No search
suggestions. Failed calls are not charged; a not-found is charged.

### 49. Marketplace -- Trendyol seller prices, buy box, reviews, coupons and rankings

Trendyol (Turkey's largest online marketplace) and its international
storefronts across Europe, the Gulf and Azerbaijan: 35 markets. Namespace
`trendyol`, 12 endpoints, 1 credit each: `search`, `product`, `category`,
`brand`, `reviews`, `questions`, `seller`, `deals`, `coupons`, `rankings`,
`suggestions`, `delivery`. Pick the market with `country` (default `tr`) and
the language with `language` (default the market's first). The request
timeout is raised to at least 120s.

```python
from scavio import ScavioClient

client = ScavioClient()
ty = client.trendyol

# --- One product: the buy-box seller and every other seller's price and score.
p = ty.product(content_id=975557855)["data"]
bb = p["buy_box"]
print(p["name"], p["currency"], bb["seller"]["name"], bb["seller"]["score"], bb["price"])
for o in p["other_sellers"]:
    print(o["seller"]["name"], o["seller"]["score"], o["price"], o["original_price"], o["lowest_price_badge"])

# --- Search: 36 per page; sponsored cards are flagged and repeat across pages.
res = ty.search("telefon", sort="price_asc", lowest_price_days=30)["data"]
print(res["total"], res["total_capped"], res["count"], res["sponsored_count"])
organic = [i for i in res["items"] if not i["sponsored"]]

# --- An international storefront: its own price list and language.
ro = ty.search("rochie", country="ro", language="ro")["data"]
print(ro["currency"], ro["items"][0]["name"], ro["items"][0]["price"])

# --- Reviews (masked authors only) and answered seller questions.
rev = ty.reviews(content_id=975557855, sort="newest")["data"]
print(rev["rating"], rev["rating_histogram"], rev["reviews"][0]["author"])
qa = ty.questions(content_id=975557855)["data"]

# --- Coupons belong to each seller's listing (tr only); pass another seller's id.
cp = ty.coupons(content_id=1164743007)["data"]
print([(c["discount"], c["discount_type"], c["min_basket"], c["valid_until"]) for c in cp["coupons"]])

# --- Top-100 rankings, flash deals (tr only) and a delivery estimate for Istanbul / Sisli.
top = ty.rankings(56, ranking="best_seller")["data"]
flash = ty.deals(type="flash")["data"]
dl = ty.delivery(content_id=975557855, city_id=133, district_id=54)["data"]
print([(l["seller"], l["delivery"]) for l in dl["listings"][:3]])
```

Markets and languages: tr (TRY; tr, en or ar), de and at (EUR; de), fr, be,
hr, dk, ee, fi, it, lv, lt, nl, pt, si, es, se and lu (EUR; en), bg (EUR; bg
or en), gr (EUR; el or en), sk (EUR; sk or en), cz (CZK; cs or en), hu (HUF;
hu or en), pl (PLN; pl or en), ro (RON; ro or en), rs (RSD; sr or en), ua
(UAH; uk or en), md (MDL; ro or en), ae (AED; en or ar), sa (SAR; ar or en),
qa, kw, om and bh (QAR, KWD, OMR, BHD; ar or en) and az (AZN; tr). `deals`
and `coupons` are tr only; `rankings` is not on the 15 English-language EU
storefronts (fr, be, hr, dk, ee, fi, it, lv, lt, nl, pt, si, es, se, lu),
which have no ranking lists; `delivery`'s `city_id` / `district_id` are tr
only (Istanbul 133, Sisli 54; there is no city list). Every other endpoint
serves all 35. The international storefronts have their own price lists, not
a currency conversion of the Turkish price (measured on 2 products on
2026-11-15), and their items are sold by Trendyol itself or by other sellers
(check `buy_box` and `other_sellers`). Trendyol's developer
FAQ says the buy box is chosen by algorithm metrics, not price alone, so
compare `buy_box` with `other_sellers`. `lowest_price_badge` is the site's
"lowest price of the last N days" tag (7, 10, 14, 30 or 90 days): a day
count, not a numeric 30-day lowest price, and there is no price history, so
poll to track changes. Search lists at most 138 pages and `total` stops at
100,000 (`total_capped`); search cards give favourites and orders as the
site's rounded text. Reviews carry the site's masked author only and no
seller e-mail, tax number or address is returned. Failed calls are not
charged; a not-found is charged.

### 50. Games -- Nintendo eShop regional prices, sales, deals, releases and DLC

The Nintendo eShop and My Nintendo Store in 46 countries. Namespace
`nintendo`, 6 endpoints, 1 credit each: `search`, `product`, `prices`,
`deals`, `releases`, `dlc`. Pick the market with `country` (default `us`) and
the language with `language` (default the market's first). The request
timeout is raised to at least 120s (Americas searches take about 8 to 13s).

```python
from scavio import ScavioClient

client = ScavioClient()
nd = client.nintendo

# --- One game's price, sale price and sale end in each eShop country of its region.
# Item ids (nsuid) are per eShop region: look the game up in the region first.
p = nd.product(nsuid="70010000095431")["data"]["product"]  # an Americas id
for cc in ("us", "ca", "mx", "br", "ar", "cl", "co", "pe"):
    row = nd.prices([p["nsuid"]], country=cc)["data"]["prices"][0]
    print(cc, row["currency"], row["price"], row["regular_price"], row["sale_price"], row["sale_end"])

# --- A European id priced in Poland and Sweden (the English catalog, local prices).
for cc in ("pl", "se"):
    d = nd.prices(["70010000096802", "70010000063715"], country=cc)["data"]
    print(cc, d["currency"], [(r["nsuid"], r["price"]) for r in d["prices"]], d["not_found"])

# --- Search: Europe and Japan have an nsuid per item; Americas tiles carry a slug only.
gb = nd.search("mario", country="gb", sort="price_asc", platform="switch_2")["data"]
print(gb["total"], gb["total_pages"], [(i["nsuid"], i["title"], i["price"]) for i in gb["items"][:3]])
us = nd.search("mario")["data"]
first = nd.product(slug=us["items"][0]["slug"])["data"]["product"]

# --- Deals: Americas = Nintendo's featured sale pages; Europe / Japan = every game on sale.
deals = nd.deals(sort="ending_soon")["data"]
print([s["sale"] for s in deals["sales"]], [(i["title"], i["discount_percent"], i["sale_end"]) for i in deals["items"][:3]])

# --- New and upcoming releases, and a game's DLC with prices.
new = nd.releases(country="gb")["data"]
dlc = nd.dlc(slug="super-smash-bros-ultimate-switch")["data"]
print(dlc["game"]["title"], dlc["count"], [(x["title"], x["type"], x["price"]) for x in dlc["dlc"][:3]])
```

Markets and languages: Americas us (USD), ca (CAD; en or fr), mx (MXN; es),
br (BRL; pt), ar (ARS), cl (CLP), co (COP) and pe (PEN) (es); Europe in the
market's language: gb (GBP) and ie (EUR) (en), de and at (EUR; de), ch (CHF;
de, fr or it), fr, be (fr or nl), nl, lu (fr), it, es and pt (EUR), au (AUD),
nz (NZD) and za (ZAR) (en); pl (PLN), cz (CZK), se (SEK), no (NOK), dk (DKK),
fi, sk, hu, ro, bg, gr, hr, si, ee, lv, lt, mt and cy (EUR) have no Nintendo
site of their own and read the English European catalog with that country's
own prices; jp (JPY; ja). `prices` also serves kr (KRW), hk (HKD), tw (TWD)
and il (EUR, European item ids). ph (no Philippines item ids published yet),
ru (no eShop), uk (use gb) and countries with no eShop data answer 400.

Item ids (`nsuid`) are per eShop region: Americas, Europe (EU / EFTA, GB, AU,
NZ, ZA, IL), Japan, Korea, and Hong Kong + Taiwan (Taiwan uses Hong Kong ids).
An id from one region is `not_found` in another and there is no cross-region
title mapping: look the game up with `search` or `product` in that region,
then call `prices` for any country of the region (up to 50 ids per call).
Prices are always the requested country's eShop price in its currency;
`sale_start` and `sale_end` are the eShop's own sale window. Nintendo shows
no price history or historical low: poll `prices` to build one. Americas
`deals` are Nintendo's featured sale pages, not every discounted game (check
any id with `prices`); Europe and Japan `deals` are every game on sale.
Americas `search` sorts by relevance or newest only and takes no filters, and
the Americas `releases` lists are one page; an unsupported sort or filter
answers 400, never silently dropped. No user reviews (Nintendo's stores have
none; age ratings only), no best-seller charts and no autocomplete. Failed
calls are not charged; a not-found is charged.

### 51. Fashion -- H&M prices by country, member prices, online stock by size and stores

H&M in 47 countries. Namespace `hm`, 9 endpoints: `search`, `product`,
`stock`, `stores`, `category`, `deals`, `new_arrivals`, `suggestions`,
`production`. `product` costs 2 credits, every other endpoint 1. Pick the
market with `country` (default `us`) and the language with `language`
(default the market's first). The request timeout is raised to at least 120s
(`product` can take up to about a minute).

```python
from scavio import ScavioClient

client = ScavioClient()
hm = client.hm

# --- One article's price in several markets: article codes are the same everywhere.
for cc in ("gb", "ca", "ch", "pl", "se"):
    p = hm.product(article_code="1347936009", country=cc)["data"]
    print(cc, p["currency"], p["price"], p["regular_price"], p["sale_price"], p["member_price"])

# --- Online stock by size (not store stock), for every colour of the product.
st = hm.stock(article_code="1310382004")["data"]
print(st["sizes_in_stock"], "/", st["sizes_total"])
for c in st["colors"]:
    print(c["article_code"], c["name"], [(s["label"], s["in_stock"], s["few_left"]) for s in c["sizes"]])

# --- Search, a category grid (category ids are the same in every market) and the sale grid.
res = hm.search("jeans", country="de", language="de", sort="price_asc")["data"]
print(res["total"], [(i["article_code"], i["title"], i["price"]) for i in res["items"][:3]])
dresses = hm.category("ladies_dresses", country="gb")["data"]
sale = hm.deals(country="gb", department="men")["data"]  # may be empty between sales
print(sale["total"], [(i["title"], i["sale_price"], i["discount_percent"]) for i in sale["items"][:3]])

# --- Stores in a city, then that store's assortment.
store = hm.stores(city="New York")["data"]["stores"][0]
print(store["store_code"], store["name"], store["opening_hours"][0])
in_store = hm.search("jeans", store=store["store_code"])["data"]

# --- New arrivals, suggestions and where an article is made.
new = hm.new_arrivals(country="se", language="sv")["data"]
print([s["text"] for s in hm.suggestions("hoodie")["data"]["suggestions"]])
made = hm.production(article_code="1310382004")["data"]
print(made["production_countries"], [s["name"] for c in made["countries"] for s in c["suppliers"]])
```

Markets and languages: us (USD), ca (CAD; en or fr), mx (MXN; es), gb (GBP),
ie (EUR), de and at (EUR; de), ch (CHF; de, fr or it), fr, be (nl or fr), nl,
it, es, pt (EUR), se (SEK), fi (EUR; fi or sv), dk (DKK), no (NOK), pl (PLN),
cz (CZK), sk (EUR), hu (HUF), ro (RON), bg (EUR), gr (EUR), rs (RSD), tr
(TRY), ua (UAH), il (ILS; he), hk and mo (HKD; zh or en), tw (TWD; zh or en),
jp (JPY), kr (KRW), in (INR), my (MYR), ph (PHP), sg (SGD), vn (VND), au
(AUD), each in its own language; and hr, cy, ee, lv, lt, lu and si on H&M's
shared English EUR store (answers say store `eu`). Every endpoint serves all
47 except `product` (not mo, tw or the shared EU store countries: use
`search` or `stock` there) and `stores` (not mo: H&M lists no stores there).
Countries where H&M runs a separate site (ae, eg, id, th, br, cn) or has no
online store, ru, and uk (use gb) answer 400 before anything is charged.

Article codes are global: the same 10-digit code (7-digit product code +
3-digit colour) in every market, so one code compares a price across markets
with one call per `country`. `price` is what a non-member pays now;
`member_price` is H&M's member price as shown to signed-in members;
`prior_price` is the earlier price H&M shows next to an EU markdown; `product`
adds `price_disclosure` where H&M shows one. `stock` is online stock per
size: H&M publishes no per-size store stock (`search` with `store` lists a
store's assortment). `product` carries the rating and the latest reviews H&M
shows (up to 10, with fit feedback): there is no full review list. Category
ids are the same in every market, and a category returns everything H&M files
under that id, which can be more than the site's curated page. H&M runs sales
in seasons, so `deals` may return an empty grid between sales. No price
history (poll to track changes), no checkout or member-only cart prices, and
H&M's sibling brands (COS, Weekday, & Other Stories, Monki, ARKET) are not
covered. Failed calls are not charged; a not-found is charged.

### 52. Fashion -- Zara prices by country, stock by size online and in stores

Zara in 102 storefronts. Namespace `zara`, 12 endpoints: `search`,
`product`, `materials`, `stock`, `stores`, `store_stock`, `categories`,
`category`, `deals`, `new_arrivals`, `prices`, `suggestions`. Pick the
market with `country` (default `us`) and the language with `language`
(default Zara's own default for the market). The request timeout is raised
to at least 120s.

```python
from scavio import ScavioClient

client = ScavioClient()
zara = client.zara

# --- Zara prices by country: one reference in up to 10 markets per call, each in its own currency.
p = zara.prices("4591/381", countries=["us", "gb", "es", "de", "fr", "it", "jp", "kr", "mx", "pl"])["data"]
for m in p["markets"]:
    print(m["country"], m["currency"], m["price"], m["old_price"], m["title"])
print("not sold in:", p["not_sold"])

# --- Search, then the product page (product_id + seo_slug) and its online stock by size.
res = zara.search("blazer")["data"]
print(res["total"], [(i["display_reference"], i["title"], i["price"]) for i in res["items"][:3]])
item = res["items"][0]
prod = zara.product(product_id=item["product_id"], slug=item["seo_slug"])["data"]
for c in prod["colors"]:
    print(c["name"], c["price"], [(s["name"], s["availability"]) for s in c["sizes"]])
st = zara.stock("588478514")["data"]
print(st["sizes_in_stock"], "/", st["sizes_total"])

# --- Materials and origin, as the product page states them.
mat = zara.materials("588478514")["data"]
print(mat["composition"], mat["origin"])

# --- Stores near a point, then units per size in those stores (sales floor vs stockroom).
stores = zara.stores(40.7128, -74.006)["data"]["stores"]
ids = [s["store_id"] for s in stores[:8]]
units = zara.store_stock("553306790", store_ids=ids)["data"]
print(units["stores_with_stock"], units["stores_without_stock"])

# --- Category tree, one category, the SPECIAL PRICES list and new arrivals.
tree = zara.categories(section="woman")["data"]
dresses = zara.category("2420896", sort="price_asc")["data"]
deals = zara.deals(section="woman")["data"]  # empty (not an error) where a market has no special-prices list
new = zara.new_arrivals(country="gb", section="woman")["data"]
print(zara.suggestions("jea")["data"]["suggestions"])
```

Credits are what each request spent (`credits_used` in the response): 2 per
call for `search`, `materials`, `stock`, `stores`, `categories` and
`category`; `product` 2 (4 when opened by `reference` or when the slug is
another market's or language's, 6 for both); `store_stock` 2 with
`store_ids`, 4 with `lat` + `lng`; `deals` 4 (2 when the market has no
special-prices category); `new_arrivals` 4; `prices` 2 per market that
answered; `suggestions` 2 (4 when the English fallback runs). China (`cn`,
Zara's separate site) costs 1 credit per call instead of 2.

Markets: the 102 Zara storefronts with an online store of their own, each in
its own currency and Zara's own languages (205 market-languages; the first
listed is Zara's default), e.g. us (USD; en, es), ca (CAD; en, fr), mx, br,
gb (GBP; the United Kingdom), ie, de, at, fr, be, nl, lu, it, es (es, en, eu,
gl, ca), pt, ch (CHF; en, fr, de, it), se, dk, no, fi, pl, cz, sk, hu, ro, bg,
gr, hr, si, rs, tr, ua, il, ae, sa, kw, qa, bh, om, jo, lb, eg, ma, tn, dz, in,
jp (JPY; ja, en), kr (KRW; ko, en), cn (CNY; zh, en), hk, mo, tw (zh-Hant,
en), sg, my, ph, th, id, vn, kh, au, nz, za and the rest of Latin America and
Europe Zara sells online in; ic is the Canary Islands, xe Abu Dhabi, Al Ain
and Ras Al Khaimah, xk Kosovo. The full list with currencies and languages is
in the `country` docstring. Every endpoint serves all 102 except `stores` and
`store_stock` (not ao or iq: Zara lists no stores there), `new_arrivals` (not
dz) and `suggestions` (not ad, al, am, az, ba, dz, mk, mo, uz or xk).
Belarus, uk (use gb) and the countries Zara serves only from its worldwide
store answer 400 before anything is charged.

References are global on Zara's international site, so `prices` compares
one reference across markets in a single call. A colour's product id is
usually the same across markets but can differ, and China (`cn`) runs its
own ids, so match across markets with the reference.
Prices are numbers in the market's own currency, never converted;
`old_price` is set only on a markdown. Zara runs seasonal sales and lists
special prices between them: `deals` resolves each market's special-prices
list live and answers an empty list (not an error) where a market has none
for the section; in fr, be, lu, mc and iq Zara lists special prices without a
previous price. `stock` is online stock per size; `store_stock` is units in
physical stores. `materials` gives composition, care and the country of
production as Zara states it (France shows traceability steps; no factory
names). Category ids are shared across the northern-hemisphere catalogue;
au, za and br run their own (get them from `categories`). No reviews (Zara
shows none), no price history (poll `prices`), and Inditex's other brands
(Pull&Bear, Massimo Dutti, Bershka, Stradivarius, Oysho, Zara Home, Lefties)
are not covered. Failed calls are not charged; a not-found is charged.

### 53. Fashion -- ASOS prices by country and currency, stock by size, reviews

ASOS in 235 countries. Namespace `asos`, 11 endpoints: `search`, `product`,
`stock`, `reviews`, `suggestions`, `category`, `categories`, `brands`,
`deals`, `new_arrivals`, `markets`. Pick the country with `country` (default
`gb`) and the currency with `currency` (default ASOS's own default for the
country). 1 credit per call. The request timeout is raised to at least 120s.

```python
from scavio import ScavioClient

client = ScavioClient()
asos = client.asos

# --- One product's price and online stock by size in several stores and currencies.
# Product ids are the same on every store. Countries on the same store + currency share one
# price list, except Ireland (its own euro prices on ASOS's European store).
for country, currency in [("gb", None), ("us", None), ("fr", None), ("au", None), ("ae", "AED")]:
    p = asos.product(product_id="210309625", country=country, currency=currency)["data"]
    print(p["store"], p["currency"], p["price"], p["previous_price"], p["rrp"], p["is_marked_down"])
    print([(v["size"], v["in_stock"], v["low_stock"]) for v in p["variants"]])

# --- Price and online stock of up to 100 ids in one call (variant ids; product() has the sizes).
st = asos.stock(["205338218", "206956133", "209793673"], country="de")["data"]
for prod in st["products"]:
    print(prod["product_id"], prod["price"], [(v["variant_id"], v["in_stock"]) for v in prod["variants"]])
print("not sold here:", st["not_found"])

# --- Search (at most 2,088 results reachable: max_reachable), then filter with facet ids.
res = asos.search("jeans", sort="price_asc", gender="women", range="petite")["data"]
print(res["total"], res["max_reachable"], [(i["product_id"], i["title"], i["price"]) for i in res["items"][:3]])

# --- Reviews: gb, us, au, europe and international share one English pool; es, it, nl, se,
# dk and pl add own-language reviews; fr and de show only French or German. ASOS's labelled
# AI summary; no reviewer names.
rv = asos.reviews("210309625", sort="newest", page_size=50)["data"]
print(rv["summary"]["average"], rv["summary"]["count"], rv["ai_summary"])

# --- Brands: brand_id is a category id, so pass it to category().
brands = asos.brands(gender="women")["data"]["brands"]
brand_page = asos.category(str(brands[0]["brand_id"]), sort="newest")["data"]

# --- Navigation, the SALE and NEW IN lists, suggestions and the markets table.
tree = asos.categories(country="it")["data"]
sale = asos.deals(country="us", gender="men")["data"]
new = asos.new_arrivals(country="au")["data"]
print(asos.suggestions("dre", country="de")["data"]["suggestions"])
mk = asos.markets(country="il")["data"]
print(mk["selected"]["currencies"], mk["count"])
```

Markets: the 235 countries in ASOS's own country selector, served by 13 ASOS
stores. Eleven have a site of their own in their own language: gb (GBP), us
and pr (USD), fr and mc (EUR, French; the French overseas territories in USD),
de and at (EUR, German), es and ad (EUR, Spanish), it, sm and va (EUR,
Italian), au (AUD), dk (DKK), nl (EUR), pl (PLN) and se (SEK). ASOS's European
store (33 countries, English: ie, pt, be, fi, gr, cz, hu, ro, no ...) and its
international store (170 countries, English: ca, mx, in, za, ch, nz, ae, sa,
hk, il, jp, kr, sg, tw, cn ...) serve the rest. `currency` takes any currency
ASOS offers the country (245 country-currency combinations, e.g. ae AED or
GBP, il ILS, GBP or USD, jp USD or GBP); `markets` lists them. Every endpoint
serves every combination except `suggestions` on pl (ASOS's Polish store
answers no suggestions). Russia and Belarus (ASOS is not selling there), uk
(use gb) and countries ASOS does not list answer 400 before anything is
charged.

Product and category ids are the same on every store (titles come back in the
store's language). Countries served by the same ASOS store in the same
currency share one price list, except Ireland, which has its own euro prices on
ASOS's European store (measured 2026-11-16 on all 245 country-currency
combinations); which products are offered still differs by country. `price` is
the lowest size price when ASOS prices sizes differently (variants carry each
size's price). Prices are numbers in
the requested currency, never converted: `price`, `previous_price` (ASOS's
"was"), `rrp`, `lowest_price_30d` where ASOS shows it, `is_marked_down`,
`is_outlet`, `discount_percent` and `discount_basis` (`previous_price` or
`rrp`). `stock` is online stock per variant (ASOS has no physical stores) and
carries variant ids, not size names: `product` carries the sizes. Which reviews
come back depends on the store: gb, us, au and ASOS's European and
international stores share one English review pool; es, it, nl, se, dk and pl
add reviews written in their own language to that pool; fr and de show only
reviews written in French or German (each review carries its language). Up to
50 per page, sorted by relevance, newest, oldest or rating, filtered by star
rating; syndicated reviews are labelled. Keyword search serves at most 2,088
results whatever `total` says (`max_reachable`); category, `deals` and
`new_arrivals` lists page through everything. The `search` brand filter takes
brand facet ids from a search answer; `brands` returns category ids to pass to
`category`. `deals` is ASOS's sale category per gender, `new_arrivals` its new-in
category. No outlet (ASOS's outlet categories are empty), no promo codes
(shown only to signed-in shoppers) and no price history (poll `stock`). Failed
calls are not charged; a not-found is charged.

### 54. Marketplace -- Mercari sold prices, listings, items and sellers, US and Japan

Mercari US (mercari.com, USD, English) and Mercari Japan (jp.mercari.com, JPY,
Japanese). Namespace `mercari`, 11 endpoints: `search`, `item`, `category`,
`categories`, `brands`, `brand`, `deals`, `trending`, `seller`,
`seller_reviews`, `shop`. Pick the market with `country` (`us`, the default,
or `jp`). 1 credit per call. The request timeout is raised to at least 240s
(Mercari Japan calls are slower than US: typically 10-20s, up to about a minute).

```python
from scavio import ScavioClient

client = ScavioClient()
mercari = client.mercari

# --- Asking prices vs sold prices for the same query, from one endpoint.
# status="sold" returns sold listings (sold and in transit) with their prices. On us,
# sold results come most recently sold first and match the keyword loosely: check titles.
on_sale = mercari.search("nintendo switch")["data"]
sold = mercari.search("nintendo switch", status="sold", sort="recently_sold")["data"]
print(on_sale["total"], [(i["title"], i["price"]) for i in on_sale["items"][:3]])
print(sold["total"], [(i["title"], i["price"], i["status"]) for i in sold["items"][:3]])

# --- One listing: price, the seller's earlier price, sold_at, shipping, likes, seller summary.
# Grids carry no likes and no sold time; item() has both. Sold items keep full data;
# sold_at is set when Mercari shows it (some sold items carry none).
it = mercari.item("m38943035688")["data"]
print(it["price"], it["original_price"], it["discount_percent"], it["status"], it["sold_at"])
print(it["shipping"], it["likes"], it["seller"])

# --- Mercari Japan: Japanese as sellers wrote it, prices in yen; comments on the item.
jp = mercari.search("ポケモンカード", country="jp")["data"]
jp_item = mercari.item("m65962821601", country="jp")["data"]
print(jp["page_size"], jp["max_page"], [c["text"] for c in jp_item["comments"][:3]])

# --- Categories, brands and their listings (ids are per market).
electronics = mercari.categories(parent_id="7")["data"]["categories"]
in_cat = mercari.category("797", status="sold")["data"]
nike = mercari.brands(query="nike")["data"]["brands"]
nintendo = mercari.brand("4591", sort="price_asc")["data"]

# --- US only: the deals filter (price dropped) and Mercari's trending keywords and brands.
deals = mercari.deals()["data"]
trending = mercari.trending()["data"]
print([(k["keyword"], k["rank_change"]) for k in trending["keywords"][:5]])

# --- Japan only: seller profile with good / normal / bad ratings, reviews, Mercari Shops shop.
seller = mercari.seller("477123966")["data"]
reviews = mercari.seller_reviews("477123966")["data"]
shop = mercari.shop("LThudSk3aoGvKcW6R3sA6m")["data"]
print(seller["seller"]["ratings"], reviews["summary"], shop["shop"]["name"])
```

Markets per endpoint: `search`, `item`, `category`, `categories`, `brands` and
`brand` on us and jp; `deals` and `trending` us only; `seller`,
`seller_reviews` and `shop` jp only. A market an endpoint does not serve,
Mercari UK (closed: `gb` / `uk`) and any other value answer 400 before
anything is charged. Item, category, brand and seller ids are per market: an
id from us is not valid on jp.

`status` is `on_sale` (default), `sold` (sold and in transit) or `all`, so
asking and sold prices for the same query come from one call each. On us,
Mercari orders sold results most recently sold first whatever relevance asks
(price sorts apply) and matches the keyword more loosely than on-sale results,
so check titles before comparing prices. Search depth: us 50 per page up to
page 20 (later pages can repeat earlier items: dedupe by `item_id`), jp 120
per page up to page 91; `total` stops at 10,000 on us and 15,000 on jp (that
many or more). On us, `free_shipping` is set only when you filter by
`shipping`; `item()` has `shipping.payer`. Sorts: relevance, newest, price_asc, price_desc, plus `likes` on jp
and `recently_sold` on us; jp `newest` follows Mercari Japan's own order,
where relisted items move up. Prices are numbers, US dollars on us and whole
yen on jp; `original_price` is the seller's earlier price when above `price`,
with `discount_percent` against it (never set on jp results). `brands` covers about 28,800 US and 52,600
Japanese brands in pages of 1,000; `categories` answers one level at a time on
us and the full tree (or one parent's children) on jp. `seller_reviews`
returns the most recent 100 reviews with no reviewer names; `shop` is the
Mercari Shops shop profile only (for its products use `search` with
`shops_only=True` or `item`). Not available: US seller profiles and reviews,
US search suggestions, Japanese trending and price-drop history. Failed calls
are not charged; a not-found is charged.

### 55. Marketplace -- bol.com competitor prices, lowest-priced seller offers, sellers and deals

bol.com, the Netherlands and Belgium (EUR). Namespace `bolcom`, 9 endpoints:
`search`, `product`, `offers`, `seller`, `seller_products`, `category`,
`brand`, `deals`, `campaign`. 2 credits per call; `product(ean=...)` is 4
(a search plus the product page, billed on what it actually cost). Pick the
storefront with `country` and `language`: nl-nl (`country="nl"`, the
default, Dutch), be-nl (`country="be"`, Dutch) or be-fr (`country="be"`,
`language="fr"`, French). The request timeout is raised to at least 240s.

```python
from scavio import ScavioClient

client = ScavioClient()
bolcom = client.bolcom

# --- Competitor prices on one product: the buy box, cheapest / fastest, offer counts.
# product_id is a 16-digit STRING: never pass it as an int.
p = bolcom.product("9300000239314960")["data"]
bb = p["buy_box"]
print(p["ean"], bb["price"], bb["reference_price"], bb["reference_price_type"], bb["seller"]["name"])
print(p["offer_count"], p["cheapest_new"], p["fastest_new"])

# --- The 10 lowest-priced offers on that product (price, condition, shipping cost, seller rating),
# with counts by condition for all its offers; has_more when bol has more (no paging).
# The list does not mark the buy box: compare offer_id with buy_box["offer_id"].
offers = bolcom.offers("9300000240171936")["data"]
print(offers["counts"], offers["has_more"], [(o["seller"]["name"], o["price"], o["condition"]) for o in offers["offers"]])

# --- By EAN (4 credits), on the French-language Belgian storefront.
by_ean = bolcom.product(ean="4242005483976", country="be", language="fr")["data"]
print(by_ean["requested_ean"], by_ean["product_id"], by_ean["storefront"])

# --- Search: up to page 10, filters, sponsored items flagged; list items carry no EAN.
res = bolcom.search("airpods", sort="price_asc", condition="new", delivery="tomorrow")["data"]
print(res["total"], res["max_page"], [(i["title"], i["offer"]["price"], i["sponsored"]) for i in res["items"][:5]])

# --- Sellers: rating out of 10, up to four sub-ratings, public trader data; and what they sell.
seller = bolcom.seller("1770745")["data"]["seller"]
print(seller["rating"], seller["rating_details"], seller["positive_percent"], seller["business"])
catalog = bolcom.seller_products("1767374", country="be")["data"]

# --- Category, brand (brand_id, not the brand_facet_id search filter), deals, promotions.
cat = bolcom.category("8440", sort="price_asc", deals_only=True)["data"]
apple = bolcom.brand("5070005")["data"]
deals = bolcom.deals()["data"]
promo = bolcom.campaign(deals["day_deal"]["campaign_id"])["data"]
```

Every endpoint serves all three storefronts. Product, EAN, category, seller
and offer ids are the same on every storefront; prices, offers and stock can
differ between the Netherlands and Belgium. On be-fr bol's own texts are
French, some partner titles and the review topics stay Dutch, and review texts
are bol's translation (`is_translated`). `reference_price_type` is `rrp` (the supplier's
recommended price) or `most_shown_price` (bol's most-shown non-promotional
price over the last 90 days); `discount_percent` is against it.
`brand_facet_id` (the `search` / `category` filter, a value id from the brand
facet: Apple 4294862300) and `brand_id` (items' `brand.brand_id`, `brand()`:
Apple 5070005) are different id spaces. Search stops at page 10 (about 280
results) and sorts by relevance (default), popularity, price_asc, price_desc,
rating or wishlist, with no newest sort; sorting by anything but relevance can
narrow bol's result set, and price sorts follow bol's own ordering (small
inversions against the live buy-box price occur). `seller_products`,
`category`, `brand` and `campaign` default to popularity, page 1 to 500, and do
not offer relevance; a campaign item's offer is its buy box, which does not
always carry the campaign's label. `deals` links the day deal on the asked
storefront. `product` returns the first 10 reviews as bol shows them, pooled
across the product family, with no reviewer names, plus bol's own AI review
topics. Deal products carry `seller_id` only. Not available: search
suggestions, review paging, seller review texts, price history or 30-day
lowest price, pickup points, bol Select member prices and a variant selector.
Failed calls are not charged; a not-found is charged.

### 56. Fashion -- Uniqlo prices by country, stock by size online and in stores, reviews with fit

Uniqlo in 41 markets. Namespace `uniqlo`, 12 endpoints: `search`,
`product`, `stock`, `store_stock`, `stores`, `reviews`, `suggestions`,
`category`, `deals`, `new_arrivals`, `categories`, `prices`. Pick the market
with `country` (default `us`) and the language with `language` (default the
market's local language). 1 credit per call; `store_stock` is 2 when resolved
from `product_id` + `color` + `size` (1 with `l2_id`), and `prices` is 1 per
market that answered. The request timeout is raised to at least 240s.

```python
from scavio import ScavioClient

client = ScavioClient()
uniqlo = client.uniqlo

# --- Uniqlo prices by country: one product id in up to 10 markets per call, each in its own currency.
p = uniqlo.prices("E479000-000")["data"]  # default jp, us, gb, de, fr, kr, au, ca, sg, th
for m in p["markets"]:
    print(m["country"], m["currency"], m["price"], m["promo_price"], m["on_sale"], m["title"])
print("not sold in:", p["not_sold"])

# --- On us, jp, kr and ca (and some items on sg, my, in) a drop is a FLAG: promo_price equals price there.
prod = uniqlo.product("E479000-000")["data"]
print(prod["title"], prod["price"], prod["promo_price"], prod["limited_offer"], prod["price_flags"])

# --- The same id on a European storefront, in its own language.
de = uniqlo.product("E479000-000", country="de", language="de")["data"]

# --- Online stock per colour x size, then one variant in the stores near a point.
st = uniqlo.stock("E479000-000")["data"]
print(st["variants_in_stock"], "/", st["variants_total"])
v = st["variants"][0]
print(v["l2_id"], v["color"]["name"], v["size"]["name"], v["status"], v["quantity"], v["quantity_capped"])
near = uniqlo.store_stock(40.758, -73.9855, l2_id="08665900", price_group="00")["data"]  # 1 credit; send the variant's price group
print(near["stores_with_stock"], "of", near["total_stores"])
same = uniqlo.store_stock(40.758, -73.9855, product_id="E479000-000", color="COL04", size="INS022")  # 2 credits

# --- Reviews with fit (1 tight .. 5 loose) and the purchased size.
rev = uniqlo.reviews("E479000-000", sort="most_helpful")["data"]
print(rev["rating"])
for r in rev["reviews"]:
    print(r["rating"], r["fit"], r["fit_label"], r["purchased_size"], r["height_range"], r["title"])

# --- Search, the category tree, one category, deals, new arrivals, stores and suggestions.
res = uniqlo.search("heattech", sort="price_asc")["data"]
print(res["total"], [(i["product_id"], i["title"], i["price"]) for i in res["items"][:3]])
tree = uniqlo.categories(gender="women")["data"]
jeans = uniqlo.category("22210,23296,23339")["data"]
offers = uniqlo.deals(type="limited_offer")["data"]
new = uniqlo.new_arrivals(country="jp", gender="men")["data"]
stores = uniqlo.stores(lat=40.758, lng=-73.9855)["data"]
print(uniqlo.suggestions("jea")["data"]["suggestions"])

# --- Greater China (tw, hk, cn): search + product, with Uniqlo's own codes there.
tw = uniqlo.search("牛仔褲", country="tw")["data"]
twp = uniqlo.product("u0000000055478", country="tw")["data"]
```

Markets by endpoint:
- **Every endpoint:** us (USD, en), jp (JPY, ja), kr (KRW, ko).
- **`search` + `product`:** tw (TWD), hk (HKD), cn (CNY), Uniqlo's Greater
  China sites, in Chinese, with their own product codes (not valid elsewhere).
- **`product` + `prices`:** au, be (nl, fr, en), ca (en, fr), de, dk (en), es,
  fr, gb (GBP; `uk` accepted), id, in, it, my, nl, ph, se (en), sg, th, vn, and
  Uniqlo's EU store (EUR, English) for at, bg, cz, ee, fi, gr, hr, hu, ie, lt,
  lu, lv, pl, pt, ro, si and sk.

Countries with no Uniqlo online store (ch, no, nz, mx, tr, ae, il, ru), a
market an endpoint does not serve and a language a market does not serve
answer 400 before anything is charged. The full list with currencies and
languages is in `product()`'s `country` docstring.

Product ids (`E479000-000`) are global on uniqlo.com, so `prices` compares
one id across markets in a single call. Prices are numbers in the market's
own currency, never converted. On us, jp, kr and ca (and on some items sg,
my and in) Uniqlo marks a drop with flags only, so `promo_price` equals
`price`; in Europe, Australia and most of Southeast Asia `promo_price` is
below `price`. `on_sale`, `limited_offer` and `price_flags` carry the flags.
Only a limited-time offer has a window: quote Uniqlo's own label in
`price_flags.name` (e.g. "until 11/18"), not a date read from `end`; a sale
flag carries a start but no end, and Select Colors/Sizes Only carries no
dates.

`price_group`: `product` and `prices` default to `"00"`, Uniqlo's regular
price list. Search can list the same `product_id` a second time in price
group `"01"`, mostly Uniqlo's Select Colors/Sizes Only sale price for some
colours / sizes; pass `price_group="01"` to `product` to read that price and
the colours / sizes it covers. `prices` compares group `"00"` unless
`price_group` is sent.

`stock` is online stock per variant (Uniqlo caps the quantity it shows at
11); `store_stock` is the status per store near a point, with no unit counts.
Send `store_stock` the price group the variant came from (`price_group`,
default `"00"`): a variant of price group 01 asked as 00 reads out of stock
in every store. Search
sorts are featured, newest, price_asc, price_desc and top_rated on us, jp,
kr, and best_selling instead of top_rated on tw, hk, cn. Review totals are
pooled per region (the European markets share one pool); reviews carry no
reviewer names or locations. No price history (poll `prices` and store your
own) and no store-level prices. GU is a separate brand and not a separate
platform here; Uniqlo's own listings can include GU collaboration items (kr
limited offers did). Failed calls are not charged; a not-found is charged.

### 57. Marketplace -- Depop resale prices, shop sold prices, shops and reviews

Depop (depop.com) across its 9 storefronts. Namespace `depop`, 14 endpoints:
`search`, `product`, `category`, `brand`, `explore`, `suggestions`, `shop`,
`shop_products`, `shop_sold`, `shop_reviews`, `shops_search`, `categories`,
`brands`, `similar`. Pick the buyer market with `country`: us (USD, the
default), gb (GBP; `uk` accepted), au (AUD), ie (EUR), ca (CAD), nz (NZD), de
(EUR), fr (EUR), it (EUR). `search`, `category`, `brand` and `explore` cost 1
credit (5 on nz); `product` 1 on us, 2 on gb, au, ie, ca, de, fr, it and 6 on
nz; everything else 1. The request timeout is raised to at least 240s
(storefront pages can take up to about a minute).

```python
from scavio import ScavioClient

client = ScavioClient()
depop = client.depop

# --- What listings ask in one buyer market: the first 24 results per query.
# Depop serves no next page: narrow with filters, sort or a price range.
res = depop.search("levis 501", country="gb", sort="price_asc", conditions=["used_excellent"])["data"]
print(res["count"], res["total_count"], res["currency"])
for item in res["items"][:3]:
    p = item["price"]  # numbers as a buyer in the market sees them; total = Scavio's sum of the parts
    # buyer_market_price False: priced in another currency, shown unconverted
    print(item["title"], item["buyer_market_price"], p["currency"], p["price"], p["buyer_fee"], p["tax"], p["shipping"], p["total"])

# --- One listing priced for a buyer in a market, plus the seller's own price.
# Listing ids are global: the same listing from another market shows that buyer's fee, tax and shipping.
# seller.country is the seller account's country (list items carry no seller country).
item = depop.product("f0omem-levis-550-38x36-blue-jeans-662f")["data"]
print(item["price"], item["listing_price"], item["seller"]["reviews_rating"], item["seller"]["items_sold"])

# --- What a shop's items sold for. Depop has no keyword sold search: sold prices come per shop,
# and Depop shows no sale date (updated_at is the listing's last update). status is "sold" (sold on
# Depop) or "marked_as_sold" (the seller marked it sold, which may be outside Depop).
sold = depop.shop_sold("flomem")["data"]
for s in sold["items"][:3]:
    print(s["title"], s["status"], s["price"]["price"], s["price"]["currency"], s["discount_percentage"], s["updated_at"])
more = depop.shop_sold("flomem", cursor=sold["next_cursor"]) if sold["has_more"] else None

# --- Shop profile, listings for sale, reviews (no reviewer names), shop search.
shop = depop.shop("flomem")["data"]
print(shop["reviews_rating"], shop["reviews_total"], shop["items_sold"], shop["last_seen"])
for_sale = depop.shop_products("flomem")["data"]
reviews = depop.shop_reviews("flomem", role="seller")["data"]
shops = depop.shops_search("y2k")["data"]["shops"]

# --- Category tree (paths feed category(), ids feed search filters), brands, browse.
tree = depop.categories(language="en")["data"]["departments"]
jeans = depop.category("mens/bottoms/jeans", country="de")["data"]
brands = depop.brands("c")["data"]["brands"]          # slug feeds brand(), id feeds brand_ids
carhartt = depop.brand("carhartt", sort="price_desc")["data"]
nineties = depop.explore("90s-menswear")["data"]      # more_slugs lists the market's other pages
hints = depop.suggestions("carh")["data"]["suggestions"]
similar = depop.similar(1002884801)["data"]["items"]  # us only
```

Markets per endpoint: `search`, `product`, `category`, `brand`, `explore` and
`suggestions` on all nine; `similar` us only; `shop`, `shop_products`,
`shop_sold`, `shop_reviews`, `shops_search`, `categories` and `brands` are
global (no `country`). Any other country answers 400 before anything is
charged.

The market is the buyer's country: search shows that market's sellers, and
prices are what a buyer there pays as Depop shows them (`price`,
`original_price`, `buyer_fee`, `tax` with `tax_type`, `shipping` with
`shipping_boundary`, `total` (Scavio's sum of price, buyer fee, tax and
shipping), `headline_price` (the price Depop itself headlines: us leaves out
shipping, gb includes the fee and shipping)). `original_price` is the
seller's own original price and can be far above `price`; `shipping` is what
the buyer pays (product's `shipping.national_cost` is the seller's domestic
rate and can differ). `price.currency` is the listing's currency: usually the
market's, but some sellers list in another one; list items carry
`buyer_market_price`, False for those, which Depop shows unconverted (product
too). List items carry no seller country; product has `seller.country`. On us, Depop returns a buyer fee on some calls and not on others for the
same listing, so read what comes back. Sorts are relevance, `price_asc` and
`price_desc` (newest and most popular are not available). Depop's interface
is English in every storefront; titles and descriptions are what sellers
wrote (often German, French or Italian on de, fr, it), and `categories`
answers group and product type names in en, en-US, de, fr or it. Not
available: results past the first 24, keyword sold search, trending
searches, views, join date, Top Seller badge, offers / bundles, price history,
`similar` outside us. Failed calls are not charged; a not-found is charged.

### 58. Marketplace -- Poshmark sold prices, listings, closets and Love Notes

Poshmark on poshmark.com (us, USD) and poshmark.ca (ca, CAD); both
storefronts are English. Namespace `poshmark`, 15 endpoints: `search`,
`sold`, `product`, `category`, `brand`, `closet`, `closet_listings`,
`love_notes`, `closets_search`, `categories`, `brands`, `suggestions`,
`parties`, `party_listings`, `similar`. Pick the market with `country` (us is
the default). 1 credit per call on every endpoint. The request timeout is
raised to at least 240s.

```python
from scavio import ScavioClient

client = ScavioClient()
posh = client.poshmark

# --- Sold prices by keyword: the price shown on the sold listing and the date Poshmark
# marked it sold. Up to 480 sold listings per query and filter combination (10 pages of 48):
# narrow with filters or split by price range to reach more.
sold = posh.sold("coach bag", department="Women", category="Bags", condition="good")["data"]
print(sold["count"], sold["total"], sold["currency"], sold["has_more"])
for item in sold["items"][:3]:
    print(item["title"], item["price"]["amount"], item["price"]["currency"], item["sold_at"])
under_100 = posh.sold("coach bag", price_max=100, page=2)["data"]

# --- Active listings: original price the seller entered, first price and price drops.
res = posh.search("lululemon align", country="ca", sort="price_drop")["data"]
for item in res["items"][:3]:
    print(item["title"], item["price"], item["original_price"], item["first_price"], item["price_drop_percent"])

# --- One listing in full (listing ids are global: it opens from either market in its own currency).
listing = posh.product("6ad80f0dce5b0ace7ee9abd7")["data"]
print(listing["price"], listing["shipping"], listing["seller"]["items_sold"], listing["seller"]["love_notes"])

# --- Closets: stats, listings (available or sold) and the latest 100 Love Notes.
closet = posh.closet("thriftedbyher")["data"]
print(closet["posh_ambassador"], closet["followers"], closet["items_sold"], closet["orders_shipped"])
closet_sold = posh.closet_listings("thriftedbyher", availability="sold")["data"]
notes = posh.love_notes("thriftedbyher")["data"]
print(notes["count"], notes["total"], notes["notes"][0]["comment"])
closets = posh.closets_search("vintage")["data"]["closets"]

# --- Browse: category tree, category and brand grids, top brands, suggestions, parties, similar.
tree = posh.categories()["data"]["departments"]
bags = posh.category("Women", category="Bags", availability="sold")["data"]
coach = posh.brand("Coach", sort="just_in")["data"]
top = posh.brands()["data"]["brands"]
hints = posh.suggestions("lulu")["data"]["suggestions"]
parties = posh.parties(status="scheduled")["data"]["parties"]
if parties:
    shared = posh.party_listings(parties[0]["party_id"])["data"]
similar = posh.similar("6ad80f0dce5b0ace7ee9abd7")["data"]["items"]
```

Search, sold, category, brand, brands, suggestions, parties, party listings
and similar return that market's own listings in its currency. Listing ids
and closets are global: a listing opens from either market in its own
currency (no conversion), and closet listings are read in the seller's home
market. Any other country answers 400 before anything is charged.

On a sold listing, `price` is the price shown on the sold listing (Poshmark
says a sold listing reflects the final order price; offers are private and
not returned) and `sold_at` is the date Poshmark marked it sold.
`original_price` is the original price the seller entered; `first_price` is
the price it was first listed at, which can be below `price` when the seller
raised the price. `total` is Poshmark's approximate count; active search
reaches about 5,000 listings per query (105 pages of 48), sold search 480 per
query and filter combination. Conditions: `new_with_tags`,
`new_with_tags_or_boutique`, `boutique`, `like_new`, `good`, `fair`. Sorts:
relevance, `just_shared`, `just_in`, `price_asc`, `price_desc`,
`price_drop`, `most_liked`. `items_sold` is Poshmark's display string (e.g.
`700+`). Seller usernames only: no real names, cities, likers, comment
authors or Love Note buyers. Not available: sold results beyond 480 per query
and filter combination, Love Notes beyond the latest 100, Posh Shows,
trending searches, the full brand directory (top 50; brand inputs take any
name), offers, bundles, price history. Failed calls are not charged; a
not-found is charged.

### 59. Marketplace -- thredUP prices, estimated retail, sold listings and deals

thredUP's US store (thredup.com, English, USD; thredUP ships to the US and
Canada from it), so there is no `country` param. Namespace `thredup`, 12
endpoints: `search`, `sold`, `product`, `category`, `brand`, `deals`,
`rescue_boxes`, `categories`, `brands`, `suggestions`, `trending`,
`similar`. 1 credit per call on every endpoint. List calls take 15 to 45
seconds; the request timeout is raised to at least 240s.

```python
from scavio import ScavioClient

client = ScavioClient()
tu = client.thredup

# --- Prices: the price, the estimated original retail, % off, condition and who priced it.
res = tu.search("denim jacket", seller_type="thredup", condition=["excellent", "new_with_tags"])["data"]
print(res["sort"], res["count"], res["total"], res["total_capped"], res["has_more"])
for item in res["items"][:3]:
    print(item["title"], item["price"], item["estimated_retail"], item["percent_off"], item["seller_type"], item["condition"])

# --- One item in full: the flaws thredUP noted, measurements, materials, characteristics.
item = tu.product(241601590)["data"]
print(item["price"], item["estimated_retail"], item["percent_off"], item["condition_notes"], item["measurements"], item["materials"])

# --- Sold listings: filters only (brand and / or category, no keyword), with the price the
# item last listed at. thredUP shows no sold date.
sold = tu.sold(brand="Coach", department="handbags")["data"]
for s in sold["items"][:3]:
    print(s["title"], s["price"], s["estimated_retail"], s["condition"], s["status"])

# --- Category and filter values: sizing ids feed `size`, tags feed `category`.
cats = tu.categories(department="women")["data"]
small = [s["size"] for s in cats["sizes"] if s["label"] == "S"]
dresses = tu.category("women", "dresses", size=small, sort="price_low")["data"]

# --- Brands, deals, Rescue boxes, suggestions, trending, similar.
coach = tu.brands(query="coach")["data"]["brands"]
madewell = tu.brand("Madewell", category="jeans")["data"]
clearance = tu.deals("clearance", department="women")["data"]
drops = tu.deals("price_drops", brand="Madewell")["data"]
boxes = tu.rescue_boxes()["data"]["boxes"]
for box in boxes[:2]:
    print(box["name"], [(b["items"], b["price"], b["state"]) for b in box["bundles"]])
hints = tu.suggestions("made")["data"]["suggestions"]
trending = tu.trending()["data"]["searches"]
similar = tu.similar(241601590)["data"]["items"]
```

`estimated_retail` is the estimated original retail: thredUP's own estimate
on items thredUP prices, entered by the seller on Direct Listing items.
`percent_off` is computed from the price and the estimated retail
(`round((1 - price / estimated_retail) * 100)`), `None` when the estimated
retail is missing or not above the price. `seller_type` is `thredup`,
`direct_listing` (peer sellers) or `dropship` (partner listings); `status`
is `available`, `reserved` or `sold`. Conditions: `new_with_tags`,
`excellent`, `very_good`, `good`, `flawed`. Departments: `women` (default),
`girls`, `boys`, `handbags`, `shoes`, `designer`, `plus`, `juniors`,
`maternity`, `accessories`; thredUP has no men's department.

List endpoints answer 119 items per page, pages 1 to 21 (about 2,500 items
per query and filter combination); `total` caps at 10,000 (`total_capped`
True means 10,000+). Free text is matched loosely (semantic), so use `brand`
for one brand. `size` takes sizing ids from `categories`, not labels;
`condition`, `color` and `material` take up to 5 values. The price filter
is approximate (thredUP matches a base price). Every answer reports the
`sort` applied: `default`, `recommended`, `relevance`, `newest`,
`price_high`, `price_low`, `price_drop`. Not available: product reviews
(thredUP shows none), seller shops, sold dates, men's clothing, price
history. No seller or consignor names or ids are returned. Failed calls are
not charged; a not-found is charged.

### 60. Fashion -- Fashion Nova sale prices, compare-at prices, sizes in stock, reviews

Fashion Nova in 104 countries. Namespace `fashionnova`, 7 endpoints:
`search`, `product`, `collection`, `categories`, `suggestions`, `reviews`,
`similar`. 1 credit per call on every endpoint. Pick the storefront with
`country` (default `us`) and the language with `language` (`en` default,
`es` in 67 countries). Review calls take 20 to 60 seconds; the request timeout
is raised to at least 240s on every endpoint.

```python
from scavio import ScavioClient

client = ScavioClient()
fn = client.fashionnova

# --- Sale prices: price, compare-at (struck-through) price, percent off, final sale, sizes in stock.
res = fn.search("bodycon dress", country="us", sort="best_selling")["data"]
print(res["currency"], res["total"], res["total_pages"], res["has_more"])
for item in res["items"][:3]:
    print(item["title"], item["price"], item["compare_at"], item["percent_off"],
          item["final_sale"], item["sizes_in_stock"])

# --- One style in one colour: every size with its SKU, price, compare-at and quantity.
jeans = fn.product("san-diego-sculpting-stretch-flare-jeans", color="black-wash", country="gb")["data"]
print(jeans["currency"], jeans["price"], jeans["compare_at"], jeans["percent_off"], jeans["promo"])
for size in jeans["sizes"][:3]:
    print(size["size"], size["sku"], size["price"], size["quantity"], size["low_stock"])
print(jeans["rating"], jeans["site_ai_review_summary"])  # Fashion Nova's own AI review summary

# --- Spanish storefront: titles, descriptions and attributes in Spanish, prices in MXN.
mx = fn.product("san-diego-sculpting-stretch-flare-jeans", country="mx", language="es")["data"]

# --- Collections (up to about 10,000 products, pages 1-166): sale, best-sellers, new, back-in-stock ...
sale = fn.collection("sale", country="ca", filters={"occasion": "Vacation"})["data"]
print(sale["total"], sale["total_pages"], sale.get("unrecognized_filters"))

# --- Navigation (collection handles), suggestions, reviews (one pool per style), similar (US store).
tree = fn.categories(division="women")["data"]["categories"]
hints = fn.suggestions("dress")["data"]["queries"]
reviews = fn.reviews("san-diego-sculpting-stretch-flare-jeans", sort="most_recent", star=5)["data"]
for r in reviews["reviews"][:3]:
    print(r["rating"], r["title"], r["fit"], r["size_purchased"], r["usual_size"])
similar = fn.similar("san-diego-sculpting-stretch-flare-jeans", limit=24)["data"]["items"]
```

Markets: the 104 countries in Fashion Nova's own country selector, each in
its own currency (37 currencies: us USD, ca CAD, gb GBP, au AUD, mx MXN, jp
JPY, ae AED, the euro countries EUR ...; `zz` is the site's International
storefront in USD). `language="es"` is served in 67 countries (not the US
store). A country or language Fashion Nova does not run answers 400 before
anything is charged. `categories` and `suggestions` are the same in every
storefront, `reviews` is one pool per style (not per colour) shared by every
market and mostly English (no `country`; `language` per review says which;
`size_purchased` / `usual_size` are the reviewer's free text), and `similar`
answers from the US store in USD.

Prices are numbers in the storefront's currency, never converted: `price`
(the lowest size price), `compare_at` (the site's struck-through price),
`percent_off` (computed by Scavio: `round((1 - price / compare_at) * 100)`),
`on_sale`, `price_with_code` (the price with Fashion Nova's current code as
the page computes it, 40% off the compare-at price), `code_lowers_price`
(`False` when that code price is not below `price`: the code does not lower
it; `None` without a code price) and `final_sale`. `badge` is the site's label
and can read a different percent than the computed `percent_off`. In the 27 EEA countries (at, be, cy, cz,
de, dk, ee, es, fi, fr, gr, hu, ie, is, it, lt, lu, lv, mt, nl, no, pl, pt,
ro, se, si, sk) Fashion Nova shows VAT-inclusive prices and no compare-at
price, so `compare_at` and `percent_off` are `None` there. The same jeans read
on 2026-11-19: us 18 USD (compare-at 34.99, 49% off), ca 27 CAD (51), gb 17
GBP (32), au 31 AUD (60), mx 338 MXN (656), fr 20.95 EUR (no compare-at).
`sizes[].quantity` is the stock Fashion Nova's page shows per size, not a
guaranteed inventory count.

`search` is semantic and matched loosely: its `total` moves between calls, a
later page can repeat a few items, and it shows its first 18 pages of 60 (6
under a sort other than `featured`); narrow with filters. `collection` lists
up to about 10,000 products (pages 1 to 166; `total` can be larger,
`total_pages` is approximate, `has_more` follows the site's page count), and
consecutive pages can repeat a few products: dedupe by `product_id` + `color`.
Filters: `size`, `color`, `price_min` / `price_max` (whole units of the
storefront's currency), `division` (`women`, `curve`), `category`, and
`filters` for any other facet by `facets[].name`; a facet the list does not
offer matches nothing and is listed in `unrecognized_filters` (present only
then). Sorts:
`featured`, `best_selling`, `price_low`, `price_high`, `newest`. `reviews`:
`highest_rated` (default), `most_recent`, `most_helpful`, `lowest_rated`,
`star` 1-5, 10 per page, pages 1 to 8, totals as returned; reviewer names are
never returned. Not available: stores (Fashion Nova lists none), a brand
directory or brand filter (`brand` is the store's vendor field; collab and
licensed brand names appear in titles), price history (poll and store the
answers), gift cards, new-arrival dates. Failed calls are not charged; a
not-found is charged.

### 61. Retail -- Argos store stock, prices, was prices, reviews

Argos (argos.co.uk, UK, GBP). Namespace `argos`, 10 endpoints: `search`,
`product`, `store_stock`, `stores`, `reviews`, `questions`, `categories`,
`category`, `deals`, `suggestions`. 2 credits per call on every endpoint. One
store, so there is no `country` (Argos Ireland closed in 2023). The request
timeout is raised to at least 240s on every endpoint.

```python
from scavio import ScavioClient

client = ScavioClient()
ar = client.argos

# --- Store stock: which Argos stores near a UK postcode can hand over each product, and when.
stock = ar.store_stock(["8377058", "7163184"], "SW1A 1AA")["data"]
for store in stock["stores"][:3]:
    print(store["name"], store["type"], store["distance_miles"])
    for p in store["products"]:
        print("  ", p["product_id"], p["state"], p["available_from"])  # e.g. collect_tomorrow
for p in stock["delivery"]["products"]:
    print(p["product_id"], p["state"], p["fast_track"])  # e.g. next_day

# --- Prices: price, was price, save (computed), the site's offer text and badges.
res = ar.search("air fryer", seller="argos", sort="price_low")["data"]
print(res["total"], res["total_pages"], res["page_size"], res["tu_clothing_excluded"])
for item in res["items"][:3]:
    print(item["name"], item["price"], item["was_price"], item["save"], item["offer_text"],
          item["badges"], item["seller"])

# --- One product: EAN, badges with dates, specs, variants, care plans, first 10 reviews.
kettle = ar.product("8377058")["data"]
print(kettle["template"], kettle["ean"], kettle["price"], kettle["was_price"], kettle["badges"])

# --- Reviews: up to 100 per page, 5 sorts, star filter, syndicated reviews flagged.
reviews = ar.reviews("7163184", sort="most_helpful", rating=[1, 2], limit=100)["data"]
print(reviews["total"], reviews["summary_source"], reviews["summary"])  # Argos's own AI summary
for r in reviews["reviews"][:3]:
    print(r["rating"], r["title"], r["syndicated"], r["syndication_source"])

# --- Stores, Q&A, departments, categories, deal collections, suggestions.
stores = ar.stores("M1 1AE")["data"]["stores"]
one = ar.stores(store=stores[0]["store"])["data"]
qa = ar.questions("8377058")["data"]["questions"]
tree = ar.categories()["data"]["departments"]
kettles = ar.category("29560", sort="rating")["data"]
bf = ar.deals("black_friday")["data"]
top = ar.deals("top_100", page=1)["data"]
hints = ar.suggestions("lego")["data"]["suggestions"]
```

Store stock is availability, not unit counts. Each store answers a collection
state per product: `collect_now`, `collect_today`, `collect_tomorrow`,
`collect_later`, `out_of_stock`, `not_available`, with `available_from` and the
site's message; `delivery` answers `same_day` (Fast Track), `next_day`,
`later` (Argos's "Delivery within N days", with `days`), `out_of_stock` or
`not_available`; quote delivery from `state` and `message` (`available_from`
is the date Argos returns, as given). `postcode` is where stores are
searched (up to 10 stores within 50 miles); `delivery_postcode` (default
`postcode`) is where delivery is checked. Store types: `argos_store` (a
standalone Argos store), `inside_sainsburys` (an Argos counter inside a
Sainsbury's store), `collection_point` (a collect-only point, no shop). Trusted Seller items are never
stocked in stores (400).

Prices are numbers in GBP as Argos shows them: `price`, `was_price` (the
site's was price), `save` (computed by Scavio as `was_price - price`),
`offer_text` (the site's own words, e.g. Half Price) and `badges` as given
(e.g. `Black_Friday`, `price_guarantee`). `seller` is `argos` or
`trusted_seller` (Argos's marketplace; the page names no seller, so
`seller_name` is `None` there). `search`, `category` and `deals` return 24 per
page, pages 1 to 200 (`total_pages` says how deep the list goes; `top_100` is
2 pages of 60; Argos stops counting at 10,000, flagged by `total_capped`); Tu Clothing items are left out and counted in
`tu_clothing_excluded`. Filters: `brand`, `category`, `seller`, `offers`,
`new_in`, `colour`, `price_min` / `price_max`, `rating_min` and `filters` (any
facet by `facets[].name`); sorts `relevance`, `price_low`, `price_high`,
`rating`. `reviews`: `newest` (default), `oldest`, `most_helpful`,
`highest_rating`, `lowest_rating`, `rating` star filter, up to 100 per page
with every review reachable; reviewer names, locations, ages and genders are
never returned. Not available: unit counts, price history (poll and store the
answers), a brand directory (brand is a filter), Argos Ireland, card or
checkout prices, Argos Pay terms. Failed calls are not charged; a not-found is
charged.

### 62. Retail -- Media Expert Black Week prices, Omnibus 30-day low, store stock

Media Expert (mediaexpert.pl, Poland, PLN). Namespace `mediaexpert`, 13
endpoints: `search`, `product`, `store_stock`, `stores`, `reviews`,
`category`, `categories`, `brands`, `brand`, `promotions`, `outlet`, `seller`,
`suggestions`. Billed on actual cost, 1 to 3 credits per call
(`credits_used` reports each one). One store, so there is no `country`;
names, specifications, labels and reviews come back in Polish, as Media
Expert writes them. The request timeout is raised to at least 240s on every
endpoint.

```python
from scavio import ScavioClient

client = ScavioClient()
me = client.mediaexpert

# --- Prices: price, old price, the Omnibus 30-day low Media Expert shows, the code price.
p = me.product("8128227")["data"]
print(p["name"], p["price"], p["old_price"], p["omnibus_lowest_30d"], p["currency"])
print(p["code_price"], p["discount_shown"], p["discount_percent"])  # code_price: {price, code, valid_from, valid_to} or None

# --- Store stock: Media Expert's stock indicator at the 40 stores nearest a city or postcode.
stock = me.store_stock("8128227", "Warszawa")["data"]
print(stock["count"], stock["in_stock_count"], stock["collect_in_1h_count"])
for s in stock["stores"][:3]:
    print(s["name"], s["distance_km"], s["stock_level"], s["collect_in_1h"], s["order_to_store_day"])

# --- Search: 30 per page (up to 50); many single words redirect to a category page.
res = me.search("telewizor")["data"]
print(res["redirected_to"], res["total"], res["total_capped"], res["page_size"])
for item in res["items"][:3]:
    print(item["product_id"], item["name"], item["price"], item["old_price"],
          item["omnibus_lowest_30d"], item["code_price"], item["seller"])

# --- Reviews by sku (items[].sku): up to 100 per page, verified-purchase and promotional flags.
reviews = me.reviews("709727", sort="newest", verified=True, limit=100)["data"]
print(reviews["total"], reviews["average_rating"], reviews["verified_purchases"])
for r in reviews["reviews"][:3]:
    print(r["rating"], r["title"], r["verified_purchase"], r["incentivized"])

# --- Black Weeks promotion lists, categories, brands, outlet, marketplace sellers, stores.
lists = me.promotions(black_weeks=True)["data"]["lists"]
bw = me.promotions(lists[0]["list"])["data"]
tree = me.categories(depth=2)["data"]["categories"]
washers = me.category("agd/pralki-i-suszarki/pralki", filters=["bosch"])["data"]
brands = me.brands("sams")["data"]["brands"]
samsung = me.brand("samsung")["data"]
outlet = me.outlet()["data"]
seller = me.seller("autobi")["data"]
stores = me.stores("Warszawa")["data"]["stores"]
hints = me.suggestions("pral")["data"]["suggestions"]
```

Credits, as `credits_used` reports them: `product`, `stores`, `brands`,
`reviews` and `suggestions` cost 1; `store_stock` and `categories` cost 2;
`search` costs 3 for a search page (Media Expert loads search lists lazily,
so the rest of the page takes one more lookup) or 1 when Media Expert answers
the term with a full category page; `category`, `brand`, `outlet`, `seller`
and a promotion list's products cost 1 unsorted and 3 with a sort or a lazily
loaded list (the promotion lists themselves and the outlet's groups cost 1).

Prices are numbers in PLN: `price`, `old_price` (Media Expert's
struck-through price), `omnibus_lowest_30d` (the lowest price of the last 30
days that Media Expert shows next to a promotion, under the EU Omnibus
Directive), `code_price` `{price, code, valid_from, valid_to}` (the price with
a discount code), `discount_shown` (Media Expert's own figure) and
`discount_percent` (computed by Scavio). Store stock is Media Expert's stock
indicator, a bucket (seen: 0, 2, 9, 20), not a unit count, with
`collect_in_1h` (Odbierz za godzinę) and `order_to_store_day` when the item is
not on the shelf. Send `product_id`, not `offer_id` (an offer id is refused
before anything is charged); marketplace items (sold and shipped by a
marketplace seller, `seller.marketplace` True) are never stocked in stores (a
charged 400) and have no Media Expert reviews. Lists return 30 per page by
default (`limit` 5, 10, 15, 20, 30 or 50), up to 100 pages, and stop counting
at 5,000 (`total_capped`). Price sorts are Media Expert's own order, which
follows promotional and code prices, so re-sort a page for a strict order.
There is no price filter; `filters` takes `facets[].values[].filter`.
`reviews`: `most_helpful` (default), `least_helpful`, `newest`, `oldest`,
`highest_rating`, `lowest_rating`, `rating_min` / `rating_max`, `verified`;
no reviewer identity is returned. Not available: Q&A (Media Expert has none),
leaflets, price history (poll and store the answers), unit counts, checkout
prices, other countries or languages. Failed calls are not charged; a
not-found is charged.

### 63. Retail -- Action weekly deal prices by country, stores and opening hours

Action (action.com), the European non-food discount store, on 19 storefronts
in 16 countries. Namespace `action`, 16 endpoints, 1 credit each: `search`,
`product`, `products`, `category`, `categories`, `brand`, `brands`,
`new_arrivals`, `weekly_deals`, `collection`, `suggestions`, `stores`,
`store`, `reviews`, `webshop_search`, `webshop_product`. Every endpoint takes
`country` (nl by default, be, fr, lu, de, at, ch, it, es, pt, pl, cz, sk, ro,
hr, si) and, for be and ch, `language` (be nl or fr; ch de, fr or it). The
request timeout is raised to at least 240s on every endpoint.

```python
from scavio import ScavioClient

client = ScavioClient()
ac = client.action

# --- This week's deals: Action's week id and validity dates (Wednesday to Tuesday).
deals = ac.weekly_deals()["data"]
print(deals["week_id"], deals["label"], deals["valid_from"], deals["valid_to"], deals["total"])
for item in deals["items"][:3]:
    print(item["product_code"], item["title"], item["price"], item["regular_price"],
          item["deal"]["valid_to"])

# --- One article number everywhere, priced per market: one call per country.
codes = ["3225277", "3011615", "3225488"]
for country in ("nl", "de", "pl"):
    res = ac.products(codes, country=country)["data"]
    print(country, res["currency"], res["not_sold"],
          [(i["product_code"], i["price"]) for i in res["items"]])

# --- The 20 stores nearest a city or postcode, with 7 dated days of opening hours (no stock).
stores = ac.stores("Amsterdam")["data"]
for s in stores["stores"][:3]:
    print(s["store_id"], s["name"], s["country_code"], s["address"]["postcode"], s["hours"][0])
one = ac.store(stores["stores"][0]["store"])["data"]

# --- Search, one product, reviews (nl, de, fr, pl only), the webshop (nl and be only).
res = ac.search("kerst", sort="price_asc")["data"]
p = ac.product("3225277", country="be", language="fr")["data"]
reviews = ac.reviews("3224838", scope="all", sort="newest")["data"]
web = ac.webshop_search("stofzuiger")["data"]
ean = ac.webshop_product(web["items"][0]["ean"])["data"]
print(ean["stock_level"], ean["order_limit"], ean["shipping_cost"], ean["availability"])

# --- Categories, own brands, new arrivals, the Black Friday collection, suggestions.
tree = ac.categories(depth=2)["data"]["categories"]
home = ac.category("wonen/woonaccessoires")["data"]
brands = ac.brands()["data"]["brands"]
max_more = ac.brand("max-more")["data"]
new = ac.new_arrivals(country="de")["data"]
bf = ac.collection("black-friday")["data"]
hints = ac.suggestions("opberg")["data"]["suggestions"]
```

Prices are numbers in the market's currency (EUR; CHF on ch, PLN on pl, CZK
on cz, RON on ro), never converted: `price`, `regular_price` (Action's
struck-through price), `unit_price` (as shown), `discount_percent` (computed by
Scavio) and `price_note` (Action's note on the struck-through price, e.g. the
EU 30-day lowest price in Poland). Article numbers (`product_code`) are the
same in every market and prices are set per market. Titles and labels come
back in the storefront's language, as Action writes them (Dutch on the default
nl storefront). Lists return 24 products a page (23 on weekly deals) up to page
200, with `total` and `total_pages`; sorts `relevance`, `price_asc`,
`price_desc`, `newest`; filters `category_filter`, `price_range`,
`brand_filter`, `new_only` take values from `facets`.

`weekly_deals`: `week_id` (e.g. Promo2026Week47), Action's `label` and ISO
`valid_from` / `valid_to` dates; a deal week runs Wednesday to Tuesday and the
assortment changes weekly; Belgium adds Action Plus `loyalty_deals`. `brands`
lists Action's own brands (about 54 private labels). `stores` gives the 20
nearest stores to a city, postcode or `lat` / `lng` (they may cross a border:
`country_code` per store; `distance_km` only for `lat` / `lng`). Action does not
publish store stock. `reviews` exist on nl, de, fr and pl only (other countries
answer 400, not charged), scope `local` (default, that storefront's language),
`international` or `all` (`offset + limit` up to 100); no reviewer identity is
returned. `webshop_search` and `webshop_product` read shop.action.com (nl-nl,
nl-be, fr-be): EAN, online `stock_level` (not store stock), `order_limit`,
`shipping_cost`, release and end dates; EANs come only from the webshop. Not
available: store stock, price history (poll and store the answers), leaflets,
checkout, other countries. Failed calls and refused inputs are not charged; a
not-found (an article the market does not sell, an unknown slug or EAN) is
charged.

### 64. Retail -- HEMA store stock, dated promotions and prices by market

HEMA (hema.com), the Dutch variety store, on its four webshops (nl, be in
Dutch or French, fr, de), with stores also in Luxembourg and Austria.
Namespace `hema`, 13 endpoints, 1 credit each: `search`, `product`,
`category`, `categories`, `new_arrivals`, `sale`, `offers`, `campaign`,
`suggestions`, `store_stock`, `stores`, `store`, `reviews`. Every endpoint but
`store` takes `country` (nl by default, be, fr, de; lu and at only on
`store_stock` and `stores`) and, for be, `language` (nl or fr). The request
timeout is raised to at least 240s on every endpoint.

```python
from scavio import ScavioClient

client = ScavioClient()
hm = client.hema

# --- HEMA store stock: sellable units per store for up to 12 articles near a city or postcode.
st = hm.store_stock(["15300147", "10860090"], query="Utrecht")["data"]
print(st["location"]["formatted_address"], st["summary"])
for s in st["stores"][:3]:
    print(s["store_id"], s["name"], s["distance_km"],
          [(x["sku"], x["sellable_units"], x["stock_level"]) for x in s["stock"]])

# --- One article in full: EAN, variants and the dated price schedule with upcoming promotions.
p = hm.product("15300147")["data"]
print(p["ean"], p["price"], p["promotion"])
for row in p["price_schedule"]:
    print(row["valid_from"], row["valid_to"], row["price"], row["promotion"])

# --- One article number everywhere, priced per market: one call per country.
for country in ("nl", "be", "fr", "de"):
    print(country, hm.product("15300147", country=country)["data"]["price"])

# --- Weekly offers (nl, be): the validity label, ISO date, week and promotion cards.
offers = hm.offers()["data"]
print(offers["label"], offers["valid_to"], offers["week"], offers["section_count"])

# --- Search, a category, campaigns, stores, one store, reviews.
res = hm.search("bougie", country="be", language="fr", sort="price_asc")["data"]
baby = hm.category("baby/babykleding", filters={"maincolour": "zwart"})["data"]
xmas = hm.campaign("christmas", country="de")["data"]
stores = hm.stores("Utrecht")["data"]["stores"]
one = hm.store("0013", sku="15300147")["data"]
reviews = hm.reviews("10860090", sort="highest")["data"]
print(reviews["review_pool"], reviews["total_text_reviews"], reviews["total_ratings"])
```

Prices are numbers in EUR: `price`, `was_price` (HEMA's struck-through
price, as shown), `price_from` (a from-price across sizes or colours),
`unit_price` and `discount_percent` (computed by Scavio from the was price).
Names, labels and promotion texts come back in the market's language, as HEMA
writes them (Dutch on the default nl market, e.g. "2+1 gratis"). Article
numbers (`sku`) are the same in every market and prices are set per market;
HEMA notes that online prices can differ from store prices. Lists return 24
products a page up to page 100, with `total` and `total_pages`; sorts
`relevance`, `price_asc`, `price_desc`, `newest`, `best_selling` (a from-price
tile is placed by one of its variants' prices); `filters` take
`{facets[].facet: value or [values]}` (up to 6), plus `new_only`, `price_min`
and `price_max`. A keyword HEMA sends to a landing page (e.g. kerst) comes back
as that page's product carousels with `redirected_to` set.

`product` returns the EAN, colour / size variants with stock flags, the dated
`price_schedule` (upcoming promotions included), online stock,
`sellable_in_store` and the order limit. `store_stock` gives, per store, the
sellable units HEMA's store service reports and the stock level (full,
regular or limited), shelf locations, hours, address and distance: stock as
HEMA reports it, not a promise that the shelf has it. `stores` lists a
country's stores or the ones near a place; `store` reads one store by id (any
HEMA country), with one article's stock when `sku` is given. `offers` (nl, be)
returns HEMA's validity label as shown, the ISO `valid_to`, the week and the
promotion cards with their list paths (no products on that page). `campaign`
takes `christmas` (all markets) or `sinterklaas` (nl, be). `sale` serves nl,
be and de (France has none). `reviews` are HEMA's own product reviews, pages 1
to 5 (8, then 30 more a page), sorted `newest` or `highest`; nl, fr and de read
the Dutch pool, be its own; no reviewer identity is returned. No brands
endpoint (HEMA sells its own brand). Not available: price history (poll and
store the answers), checkout or ordering, the photo service and cake
ordering, other countries (no UK or Spain). Failed calls and refused inputs
are not charged; a not-found (an article number HEMA does not have, an
unknown store id, a place the store finder cannot find) is charged.

### 65. Auto Parts -- AutoZone parts prices by vehicle, core charges, warranty, stores

AutoZone (autozone.com), the US auto parts retailer, plus autozone.com.br and
autozone.com.mx. Namespace `autozone`, 12 endpoints: `search`, `product`,
`category`, `brand`, `vehicles`, `reviews`, `stores`, `store`, `categories`,
`clearance`, `rebates`, `store_stock`. 1 credit per call; 2 on `search` and
`product` with `country="br"` and on `store_stock` (Brazil only). `country` is
us by default; br on `search`, `product`, `vehicles`, `stores`, `store` and
`categories`; mx on `vehicles`, `stores`, `store` and `categories` only.
`category`, `brand`, `reviews`, `clearance` and `rebates` are us only and take
no `country`. The request timeout is raised to at least 240s on every
endpoint.

```python
from scavio import ScavioClient

client = ScavioClient()
az = client.autozone

# --- Parts that fit one vehicle: the same part type unfiltered, then for a 2018 Ford F-150.
pads = az.category("/brakes-and-traction-control/brake-pads")["data"]
fit = az.category("/brakes-and-traction-control/brake-pads",
                  vehicle={"year": 2018, "make": "Ford", "model": "F-150"})["data"]
print(pads["total"], fit["total"], fit["priced_for"])
for it in fit["items"][:3]:
    print(it["part_number"], it["name"], it["price"], it["core_charge"], it["warranty"],
          it["fitment"]["vehicle_fit"])

# --- Vehicle names come from the selector, one level at a time.
makes = az.vehicles(level="makes", year=2018)["data"]["makes"]
models = az.vehicles(level="models", year=2018, make_id=54)["data"]["models"]

# --- Another brand's part number finds the parts AutoZone matches to it.
xref = az.search("PH3614")["data"]
print(xref["total"], xref["oem_part_number"], xref["oem_brand"])

# --- One product in full: price, deal, core charge, warranty, pickup and ratings.
p = az.product("1399158")["data"]
print(p["priced_for"], p["price"], p["deal_price"], p["core_charge"], p["warranty"])
print(p["availability"]["store_pickup"], p["rating"]["average"])

# --- Reviews, the store directory, one store, clearance and rebates.
reviews = az.reviews("1399158", sort="most_recent")["data"]
states = az.stores()["data"]["states"]
houston = az.stores(state="tx", city="houston")["data"]["stores"]
barre = az.store("vt/barre/18-overlook-dr.html")["data"]
rebates = az.rebates()["data"]["rebates"]

# --- Brazil: search and one product at a Brazilian store you choose (BRL, Portuguese text).
br = az.search("pastilha de freio", country="br")["data"]
stock = az.store_stock("9403", id="100112748")["data"]
print(stock["priced_for"], stock["price"], stock["in_store"])
```

Every price is AutoZone's price for the store AutoZone assigns to the request,
named in `priced_for` (`store_number`, `address`, `city`, `state`, `zip`).
AutoZone prices differ by store, core charges too, so the same part can cost
more or less elsewhere and two calls can be priced for different stores; there
is no store or ZIP input on us. Items carry `price`, `was_price` (AutoZone's
struck-through price, as shown), `deal_price`, `discount_percent` (computed by
Scavio from the was price), `core_charge` (the refundable deposit AutoZone adds
on parts like batteries until the old part is returned; 0 when none),
`warranty` and availability per fulfilment option (store pickup, ship to home,
next day, same day). Lists (`search`, `category`, `brand`, `clearance`) return
the first 24 results with AutoZone's `total` and no paging: narrow with one
facet filter (`filters={facets[].facet: value}`), `brand`, `min_price` /
`max_price` or `sort` (`relevance`, `price_asc`, `price_desc`). List items carry
no rating (`product` does).

`search` takes keywords, AutoZone part numbers and other brands' part numbers
(cross-reference); AutoZone runs ranking tests (`ranking_variant`), so totals
and order can differ between two identical calls. `category` with `vehicle`
returns the parts that fit at year / make / model level (names as `vehicles`
lists them); items AutoZone ties to an engine read `fitment.vehicle_fit`
NEEDS_BASE_VEHICLE. `product` adds specifications, features, safety data
sheets, the deal label and the rating distribution; it carries no per-vehicle
fit list. `reviews` (us) are 10 a page at full depth, sorts `default`,
`most_recent`, `most_helpful`, a `stars` filter, AutoZone's review summary on
page 1 and the reviewer's vehicle as written; no reviewer identity is returned.
`stores` walks the directory (states, then cities, then a city's stores) and
`store` reads one store by slug; there is no stores-near-a-ZIP search.
`store_stock` is Brazil only: one product at a Brazilian store you choose with
its in-store quantity; Brazil `search` and `product` are priced for store 7602
Sao Paulo (Interlagos). Not available: results past the first 24, stores near
a ZIP, stock at a chosen US or Mexican store, search suggestions, VIN lookup,
engine-level fitment, repair guides, AutoZonePro / commercial pricing, Mexico
prices, price history (poll and store the answers), checkout. Failed calls and
refused inputs are not charged; a not-found (an unknown item id, vehicle,
brand, state, city or store) is charged.

### 66. Grocery -- Instacart prices by store at a ZIP, price compare, delivery vs in-store

Instacart (instacart.com), the US and Canada grocery delivery and pickup
marketplace, plus instacart.ca. Namespace `instacart`, 11 endpoints:
`retailers`, `search`, `cross_search`, `product`, `price_compare`,
`categories`, `category`, `deals`, `stores`, `suggestions`, `reviews`. 1
credit per call; `search` 3 (2 when the page fits in Instacart's first
answer); `cross_search` 3 for up to 5 stores, 4 for 6 to 10. `country` is us
by default; ca (CAD, `zip` a Canadian postal code) on every method except
`cross_search` and `reviews`, which are us only and take no `country`.
`language="fr"` (Canada) returns French names, aisles and price text as
Instacart shows them in Quebec; `suggestions` are English only. Every method
but `reviews` takes a `zip`. The request timeout is raised to at least 240s
on every endpoint.

```python
from scavio import ScavioClient

client = ScavioClient()
ic = client.instacart

# --- Every store serving a ZIP: the slug is the retailer input of the other methods.
stores = ic.retailers("10001")["data"]
print(stores["count"], stores["no_markups_count"])
for r in stores["retailers"][:5]:
    print(r["slug"], r["name"], r["delivery_eta"], r["no_markups"], r["accepts_ebt"])

# --- One product priced at every store delivering to the ZIP, low to high.
cmp = ic.price_compare("16408559", "10001")["data"]
print(cmp["stores_checked"], cmp["count"])
for p in cmp["prices"][:5]:
    print(p["retailer_name"], p["price"], p["was_price"], p["no_markups"])

# --- One store's search, then the same product's delivery and in-store price.
res = ic.search("yogurt", "jewel-osco", "60540", sort="price_asc", limit=10)["data"]
print(res["priced_for"]["pricing_label"], res["total"])
for it in res["items"][:3]:
    print(it["product_id"], it["name"], it["size"], it["price"], it["unit_price"], it["deal"])
delivery = ic.product("16408559", "10001", retailer="wegmans")["data"]
instore = ic.product("16408559", "10001", retailer="wegmans", service_type="instore")["data"]
print(delivery["priced_for"], delivery["item"], instore["item"])
print(delivery["ingredients"], delivery["warnings"], delivery["key_nutrients"])

# --- One query across up to 10 stores (us), a store's deals, aisles and pickup locations.
cross = ic.cross_search("milk", "10001", max_retailers=3)["data"]
deals = ic.deals("jewel-osco", "60540", limit=10)["data"]["items"]
tree = ic.categories("wegmans", "10001")["data"]["categories"]
produce = ic.category("produce", "wegmans", "10001", limit=10)["data"]["items"]
pickup = ic.stores("jewel-osco", "60540", limit=5)["data"]["stores"]

# --- Suggestions and reviews (us).
sugg = ic.suggestions("eg", "60540", retailer="jewel-osco")["data"]["suggestions"]
reviews = ic.reviews("16408559")["data"]

# --- Canada in French: CAD prices and French names at a Montreal store.
fr = ic.search("lait", "metro", "H2X1Y4", country="ca", language="fr", limit=10)["data"]
print(fr["currency"], fr["priced_for"]["pricing_label"], fr["items"][0]["price_text"])
```

Every price is Instacart's price for that store, ZIP and service type, named
in `priced_for` (`retailer_slug`, `service_type`, `zip` and the retailer's
`pricing_label` as Instacart shows it, e.g. Costco "Prices are higher than
your local warehouse."). Retailers set their Instacart prices, which can be
above their in-store prices, so an Instacart delivery price is not the
store's shelf price; `service_type="instore"` returns Instacart's in-store
prices where it shows them, and `pickup` the pickup price. Items carry
`price`, `price_text`, `was_price` (the regular price next to a sale price),
`discount_percent` (computed by Scavio from the was price), `deal` (Instacart's
offer badge, e.g. Buy 2, get 3 free), `unit_price`, `loyalty_price`, stock as
Instacart reports it and dietary labels. `retailers` marks `no_markups`
(Instacart's "No markups" label: in-store prices online) and EBT per store.

`product_id` is the same at every store, so a search result feeds `product`,
`price_compare` and `reviews` directly. `price_compare` returns Instacart
delivery prices only, with no unit price or stock (`product` gives them per
store). `cross_search` prices up to 10 stores in Instacart's order, up to 20
items each. `product` returns ingredients, warnings / allergens as given and
the key nutrients Instacart lists, not a full nutrition panel. `deals` is the
store's Sales collection (no coupons). `stores` lists pickup locations nearest
first, with 7 days of hours for the 5 nearest. `reviews` (us) are 15 a page
with a syndication `source` and an `incentivized` flag; no reviewer identity
is returned. A ZIP with no Instacart service area answers an empty list and a
note. Not available: delivery and service fees or order minimums as numbers
(Instacart shows them at checkout), coupons, Instacart+ member prices,
account, order or cart data, price history (poll and store the answers),
`cross_search` and `reviews` in Canada, French `suggestions`. For direct
shelf prices see the `kroger`, `costco`, `aldi`, `publix` and `wholefoods`
namespaces. Failed calls and refused inputs are not charged; a not-found (an
unknown ZIP, product id or category, or a store that does not serve the ZIP)
is charged.

### 67. Auto Parts -- O'Reilly Auto Parts part-number cross-reference with prices, store stock

O'Reilly Auto Parts (oreillyauto.com), the US auto parts retailer, plus
O'Reilly's Mexican store directory. Namespace `oreilly`, 14 endpoints:
`search`, `cross_reference`, `product`, `vehicles`, `compatibility`,
`category`, `categories`, `brand`, `store_stock`, `stores`, `store`,
`suggestions`, `rebates`, `deals`. 2 credits per call; `product` by
`line_code` + `part_number` 4 (by link 2); `cross_reference` 2 with
`part_type_id` + `manufacturer`, 4 with one of them or when several
manufacturers use the number, 6 with neither when one manufacturer matches;
`brand` index (no brand) 4; `store_stock` and `stores` by `zip` 4 (by
`latitude` + `longitude`, or the directory, 2); `deals` 4. Only `stores` and
`store` take `country` (us by default, or mx for the Mexican store directory,
in Spanish); every other method is us only and takes no `country`. The request
timeout is raised to at least 240s on every endpoint. Pair it with the
`autozone` namespace for a two-store parts price check on the same part.

```python
from scavio import ScavioClient

client = ScavioClient()
o = client.oreilly

# --- Another brand's part number in, O'Reilly's matching parts out, priced.
xref = o.cross_reference("PH3614", part_type_id="02269", manufacturer="FRAM")["data"]
print(xref["total"], xref["replacing_brands"], xref["priced_for"])
for it in xref["items"][:3]:
    print(it["line_code"], it["part_number"], it["name"], it["price"], it["core_charge"])
# Without manufacturer: when several brands use the number, the answer is the lists to
# choose from (part_types, manufacturers) with no items; send manufacturer next.
first = o.cross_reference("PH3614")["data"]
print(first["part_types"], first["manufacturers"])

# --- Parts that fit one vehicle: resolve the base_vehicle_id, then search with it.
v = o.vehicles(level="resolve", year=2015, make_id=23076, model_id=31549)["data"]["vehicle"]
pads = o.search("brake pads")["data"]
fit = o.search("brake pads", vehicle={"base_vehicle_id": v["base_vehicle_id"]})["data"]
print(pads["total"], fit["total"], fit["vehicle"])
vin = o.vehicles(level="vin", vin="1HGCM82633A004352")["data"]["vehicle"]

# --- One product in full: price, core charge, deals, rebates, rating, 10 most recent reviews.
p = o.product(line_code="BB", part_number="SC1001")["data"]
print(p["priced_for"], p["price"], p["core_charge"], p["rating"], len(p["reviews"]))
print(o.compatibility("BB", "SC1001", make="Ford")["data"]["models"][:2])

# --- Which stores near a ZIP can hand over the part (states, not unit counts).
stock = o.store_stock("SSB", "48PLT", zip="60540")["data"]
for s in stock["stores"][:3]:
    print(s["store_id"], s["distance_miles"], s["availability"])

# --- Stores near a ZIP, the directory (us and mx), one store, rebates and deals.
near = o.stores(zip="77002")["data"]["stores"]
gdl = o.stores(state="jal", city="guadalajara", country="mx")["data"]["stores"]
store = o.store("4973")["data"]
rebates = o.rebates()["data"]["rebates"]
deals = o.deals()["data"]["offers"]
```

Every price is O'Reilly's price for the store O'Reilly assigns to the request,
named in `priced_for` (`store_id`, `address`, `city`, `state`, `zip`).
O'Reilly prices differ by store, so two calls can be priced for different
stores; there is no store or ZIP input for prices. Items carry `price`,
`regular_price`, `sale_price`, `discount_percent` (computed by Scavio from the
regular price when on sale), `core_charge` (the refundable deposit O'Reilly
adds on parts like batteries until the old part is returned; 0 when none),
`warranty`, `fit_notes` for the requested vehicle, deals and availability per
fulfilment option (store pickup with O'Reilly's pickup time, ship to home).
Lists (`search`, `category`, `brand`, `cross_reference`) return 24 a page and
O'Reilly serves 20 pages (`page` 1-20; above 20 is a 400, not charged); sort
`relevance`, `price_desc`, `price_asc`, `best_selling` or `brand`; filter by
`brand`, `availability` (`store_pickup`, `home_delivery`) or up to 4 attribute
facets. List items carry no rating (`product` does).

`vehicle` takes `{"base_vehicle_id": ...}` from `vehicles(level="resolve")`;
O'Reilly pins year, make and model with it, and submodel and engine show in
`fit_notes`. `vehicles(level="vin")` decodes a 17-character VIN to year, make
and model with the submodel and engine ids. On `product`, `vehicle_fit.fits` is
True when O'Reilly gives the part's application for the vehicle and None
otherwise, never False: check fit with a vehicle `search` or `category`, or
`compatibility`. `cross_reference` maps another brand's or an OE part number to
O'Reilly's parts; it can return 0 matches. `product` returns the 10 most recent
reviews (date, title, text, rating; no reviewer identity) with no paging, sort
or star filter. `store_stock` reports availability states (in store now, store
pickup, pickup time), not unit counts. `stores` returns the 25 nearest stores
within 50 miles of a ZIP or a point with hours, holiday adjustments and
services, or walks the directory by state (+ city) on us and mx. Not available:
unit counts in store stock, a chosen store for prices, reviews past the 10 most
recent, Q&A, Mexico prices or catalog, Canada, license-plate lookup, the weekly
ad, repair guides or trouble codes, O'Reilly Pro / First Call Online
commercial pricing, price history (poll and store the answers), checkout.
Failed calls and refused inputs are not charged; a not-found (an unknown
product, VIN, category, brand, state, city or store) is charged.

### 68. Hardware -- Ace Hardware prices by store, units on hand at nearby stores, weekly ad

Ace Hardware (acehardware.com), the US hardware cooperative. Namespace
`acehardware`, 11 endpoints: `search`, `product`, `store_stock`, `store`,
`stores`, `category`, `categories`, `brand`, `deals`, `weekly_ad`,
`paint_colors`. 1 credit per call; `search` 2 (3 when Ace redirects the search
to a category and the list options are applied to it); `product` 2 (with or
without `store`); `store_stock` 1 per 5 stores (1 store 1, 25 stores 5,
`nearby` 6); `stores` with `details` 1 lookup per store (25 stores 6). An
occasional call costs 2 instead of 1; `credits_used` in the response is what
was charged. US only, so no method takes `country`. The request timeout is
raised to at least 240s on every endpoint. Pair it with the `homedepot` and
`lowes` namespaces for a local hardware price check on the same item (brand +
model).

```python
from scavio import ScavioClient

client = ScavioClient()
ace = client.acehardware

# --- The same item priced for three Ace stores (store numbers are 5-digit strings).
for store in ("10665", "18250", "03085"):
    p = ace.product("72779", store=store)["data"]
    print(store, p["priced_for"], p["price"], p["msrp"])
# Without a store, priced_for names the price list Ace used (CORP is Ace's online price).
print(ace.product("72779")["data"]["priced_for"])

# --- Exact units on hand at chosen stores, or at one store and its 25 nearest.
stock = ace.store_stock("72779", stores=["18250", "17309"])["data"]
for s in stock["stores"]:
    print(s["store_id"], s["units_in_stock"], s["location_code"], s["distribution_center"])
nearby = ace.store_stock("72779", store="18250", nearby=True)["data"]  # 6 credits
print(nearby["count"], nearby["in_stock_count"], nearby["total_units"])

# --- One store, the stores nearest it, and its weekly ad.
store = ace.store("18250")["data"]
print(store["name"], store["address"], store["features"], store["nearest_stores"][:3])
near = ace.stores("03085", details=True, limit=4)["data"]["stores"]
ad = ace.weekly_ad("18250")["data"]
print(ad["title"], ad["valid_from"], ad["valid_to"], ad["total_pages"])
for it in ad["items"][:3]:
    print(it["heading"], it["title"], it["price_text"], it["item_numbers"])
page2 = ace.weekly_ad("18250", page=2, ad_group=ad["ad_group"])["data"]

# --- Lists: search, a category, a brand, deals (listing prices, not a store's price).
hits = ace.search("brass hose nozzle")["data"]
drills = ace.category("/departments/tools/power-tools/cordless-drills", sort="price_asc")["data"]
weber = ace.brand("weber")["data"]
deals = ace.deals(offer="sale")["data"]
print(hits["total"], drills["total"], weber["total"], [p["code"] for p in deals["promotions"]])
tree = ace.categories()["data"]["categories"]
pinks = ace.paint_colors(query="pink")["data"]["colors"]
print([(c["name"], c["brand"], c["hex"]) for c in pinks[:3]])
```

Ace stores are independently owned and operated, and the same item can be
priced differently at different stores (Ace's terms: pricing varies by
location). `product` with `store` returns the price as Ace shows it for that
store, with `priced_for` {`store_id`, `price_list`}; without a store,
`priced_for` names the price list Ace used (`CORP` is Ace's online price).
Captured 2026-11-23: item 72779 (Ace ice melt, 40 lb) at $35.99 for store
10665 (New York), $21.99 for 18250 (Chicago) and $18.99 for 03085 (Kalona,
Iowa). `msrp` is reported as Ace gives it and can be below a store's price.
Listing prices (`search`, `category`, `brand`, `deals`) are the price Ace shows
in its listing (`price_list` per item), not a store's price; for a store's
price call `product` with `store`. Lists return 15, 30 (default), 50, 100 or
200 a page, sorted `relevance`, `price_asc`, `price_desc`, `name_asc`,
`name_desc`, `newest` or `oldest`, filtered by `brand`, `offer` (`sale`,
`ace_rewards`, `buy_and_get`, `buy_more_save`), `on_sale` or facet `filters`.

Store numbers are 5 digits with leading zeros kept (`"03085"`), shown in every
Ace store page link (acehardware.com/store-details/<number>); there is no store
search by ZIP or city, and `stores` lists the 25 stores Ace names as nearest to
one store. `store_stock` returns exact units on hand as Ace reports them
(`units_in_stock`, `soft_units`, the shelf `location_code` and the regional
distribution centre's units); Ace answers 0 for a store number or product it
does not know, exactly as for one out of stock. `weekly_ad` returns one store's
circular with `valid_from` / `valid_to` and items with the ad's own price text.
`deals` adds Ace's site-wide promotions with codes and start / end dates.
`paint_colors` lists about 5,300 colours (Benjamin Moore, Clark+Kensington,
Magnolia Home) with hex and RGB. Not available: review or Q&A text (rating and
count only), search suggestions, ZIP or city store search, pickup or delivery
dates, price history (poll and store the answers), Ace Rewards member prices,
Ace Handyman, rentals, Ace-licensed stores outside the US, checkout. Failed
calls and refused inputs are not charged; a not-found (an unknown product,
category, brand or store) is charged.

### 69. Farm and Ranch -- Tractor Supply prices by store and price zone, store stock, fulfilment

Tractor Supply (tractorsupply.com), the US rural lifestyle retailer. Namespace
`tractorsupply`, 12 endpoints: `search`, `product`, `store_prices`,
`store_stock`, `fulfillment`, `stores`, `store`, `category`, `categories`,
`brand`, `deals`, `promotions`. 1 credit per call; `product` 2 on the first
call for a store not yet looked up; `store_prices` 1 per 5 lookups (each
store's price, a store's details when not yet known, the item: 25 new stores
cost 11). `credits_used` in the response is what was charged. US only, so no
method takes `country`. The request timeout is raised to at least 240s on
every endpoint. Pair it with the `acehardware`, `walmart` and `chewy`
namespaces for a price check on the same item.

```python
from scavio import ScavioClient

client = ScavioClient()
tsc = client.tractorsupply

# --- The same bag of feed priced for two stores (store or zip is required).
for store in ("1933", "1923"):
    p = tsc.product("2340147", store=store)["data"]
    print(store, p["priced_for"]["zone"], p["price"], p["mapp"])

# --- One item at up to 25 stores in one call, or at the stores nearest a ZIP.
sp = tsc.store_prices("2340147", stores=["1933", "1923"])["data"]
print(sp["price_range"])
for s in sp["stores"]:
    print(s["store_id"], s["city"], s["state"], s["zone"], s["price"])

# --- Exact units per store, with stock in transit and its pickup date.
stock = tsc.store_stock("2340147", zip="59301")["data"]
print(stock["count"], stock["in_stock_count"], stock["total_units"], stock["in_transit_units"])
for s in stock["stores"]:
    print(s["store_id"], s["distance_miles"], s["units"], s["status"], s["in_transit"])

# --- Pickup and delivery options for one item at one store and a ZIP.
f = tsc.fulfillment("2340147", "1933", "59330")["data"]
print(f["pickup"], [(o["type"], o["delivery_date"]) for o in f["delivery_options"]])

# --- Stores near a ZIP, one store, an item's promotions.
for s in tsc.stores("59301")["data"]["stores"]:
    print(s["store_id"], s["name"], s["zone"], s["services"][:3])
print(tsc.store("1933")["data"]["hours_text"])
for promo in tsc.promotions("3609112")["data"]["promotions"]:
    print(promo["name"], promo["starts"], promo["ends"])

# --- Lists priced for one store: search, a category, a brand, deals.
hits = tsc.search("layer pellets", store="1933")["data"]
feed = tsc.category("/tsc/catalog/poultry-feed", store="1933", sort="price_asc")["data"]
brand = tsc.brand("Producer's Pride", store="1933")["data"]
sale = tsc.deals(store="1933")["data"]
print(hits["total"], feed["total"], brand["total"], sale["total"])
tree = tsc.categories()["data"]["categories"]
```

Tractor Supply prices by store, so `search`, `product`, `category`, `brand` and
`deals` need `store` (a Tractor Supply store number) or `zip` (the nearest
store Tractor Supply lists for it is used); there is no default store. Every
price answer carries `priced_for` {`store_id`, `zone`, `city`, `state`, `from`,
`zip`}. Tractor Supply's terms note that prices may vary in different
geographic markets, and the same item can be priced differently at different
stores. Captured 2026-11-24: Producer's Pride 16% Layer Pellets, 50 lb (item
2340147) at $14.49 for store 1933 (Glendive, MT, zone 81) and $20.19 for store
1923 (Port Orchard, WA, zone 92). Some items carry a manufacturer's minimum
advertised price (`mapp`) and show one price everywhere. Item numbers are 7
digits (`items[].item_number`) and are the input of `product`, `store_prices`,
`store_stock`, `fulfillment` and `promotions`. Lists return 24 (default), 48,
96 or 200 a page, pages 1-100, sorted `popular`, `rating`, `name_asc`,
`name_desc`, `price_asc`, `price_desc`, `recent` or `new_arrivals`, filtered
by `brand`, `on_sale`, `new`, `pickup`, `rating` or facet `filters`.

`store_stock` returns units as Tractor Supply reports them (not a promise),
the status and in-transit units with the pickup date Tractor Supply gives.
`fulfillment` returns pickup units and the delivery options (standard, same
day, ship to store) with delivery dates and order cut-offs. `stores` lists the
stores nearest a ZIP with address, hours, price zone, services (propane,
trailer rental, PetVet, pet wash, ...) and dated store events. `promotions`
lists an item's promotions with start and end dates. Not available: review or
Q&A text (rating and count only), search suggestions, the weekly ad, a
clearance list, price history (poll and store the answers), Neighbor's Club
member prices, live chick availability, Petsense, checkout. Failed calls and
refused inputs are not charged; a not-found (an unknown item, category, brand,
store or a ZIP with no store) is charged.

### 70. Arts and Crafts -- Michaels store stock near a ZIP, prices with Reg. labels, variants

Michaels (michaels.com), the US and Canada arts and crafts retailer. Namespace
`michaels`, 11 endpoints: `search`, `product`, `store_stock`,
`store_inventory`, `stores`, `store`, `category`, `categories`, `brand`,
`deals`, `suggestions`. 2 credits per call; `category` and `deals` 4 when the
category is a `/shop/` link or path (one more call finds its code path; a code
path costs 2). `credits_used` in the response is what was charged. `country`
is `"us"` (default, www.michaels.com, USD) or `"ca"` (canada.michaels.com,
CAD); `language` is `"en"` (default) or `"fr"` (with `"ca"` only). `stores`,
`categories` and `suggestions` are US only and take no `country`. The request
timeout is raised to at least 240s on every endpoint. Pair it with the
`walmart` and `amazon` namespaces (and the
[Etsy API](https://scavio.dev/etsy-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme))
for a price check on the same item.

```python
from scavio import ScavioClient

client = ScavioClient()
mi = client.michaels

# --- One skein's units at the Michaels stores near a ZIP, as Michaels reports them.
stock = mi.store_stock("10228177", "10001")["data"]
print(stock["count"], stock["in_stock_count"], stock["total_units"])
for s in stock["stores"]:
    print(s["store_id"], s["name"], s["distance_miles"], s["units"], s["pickup_text"], s["virtual"])

# --- Up to 30 SKUs at one store.
inv = mi.store_inventory("1191", ["10228177", "10816737"])["data"]
print([(i["sku"], i["units"]) for i in inv["items"]], inv["not_reported"])

# --- A product: price next to Michaels' own Reg. label, promotions with their dates,
#     every colour with its price and UPC, online stock (not a store's), Pro-pack price.
p = mi.product("10228177")["data"]
print(p["price"], p["was_price_text"], p["online_stock"], p["pro_pack"])
for promo in p["promotions"]:
    print(promo["text"], promo["starts"], promo["ends"])
for v in p["variants"][:5]:
    print(v["sku"], v["options"], v["price"], v["was_price"], v["upc"])

# --- The same item in Canada (CAD), in English or French.
ca = mi.product("10816737", country="ca")["data"]
print(ca["market"]["currency"], ca["price"], ca["was_price_text"])

# --- Lists: search, a category, a brand, deals (Sale, New, Clearance, Great Buy).
hits = mi.search("yarn", sort="price_asc", on_sale=True)["data"]
for it in hits["items"][:5]:
    print(it["sku"], it["name"], it["price"], it["was_price_text"], it["seller_type"])
canvas = mi.category("/shop/art-supplies/artist-canvas")["data"]
cricut = mi.brand("Cricut")["data"]
xmas = mi.deals(query="christmas")["data"]
print(hits["total"], canvas["total"], cricut["total"], xmas["total"])

# --- Stores near a ZIP (US), one store, departments, suggestions.
for s in mi.stores("60657")["data"]["stores"][:3]:
    print(s["store_id"], s["name"], s["distance_miles"], s["services"])
print(mi.store("1040")["data"]["hours_text"])
tree = mi.categories()["data"]["categories"]
print([t["term"] for t in mi.suggestions("yarn")["data"]["suggestions"]])
```

Prices are national per country: the store does not change them, it matters
for stock. Captured 2026-11-24: Cricut Explore 5 in Teal & Essential Bundle
(SKU 10816737) at $199.00 next to Michaels' "Reg.$249.00" on www.michaels.com
and CAD 269.99 next to "Reg.$349.99" on canada.michaels.com. `was_price_text`
keeps Michaels' own label and `discount_percent` is arithmetic on the two
prices. `promotions` carry Michaels' own offer text with its start and end
dates, as given. `store_stock` returns units as Michaels reports them for
pickup, not a promise (Soft Classic Solid Yarn by Loops & Threads, SKU
10228177: 85 units at store 1191, New York); virtual or pop-up stores appear
with 0 units and `virtual: true`. `online_stock` on a product is Michaels'
online stock, not a store's. Search and the list methods mix Michaels items
and Marketplace items (`seller_type`); Marketplace items carry a seller id, no
seller name. A UPC search answers with the product group's lead SKU. With
`country="ca"` a category is a code path (search facets list them). Lists
return up to 100 a page (default 40), sorted `best_match`, `best_sellers`,
`new_arrivals`, `price_asc`, `price_desc` or `rating`, filtered by `brand`,
price, rating, store pickup, same-day, ship to me, sale, new, clearance, great
buy, `seller` or facet `filters` ({key: [values]}). Not available: review or
Q&A text (rating and count only), the weekly ad, coupons, classes and events,
aisle locations, Marketplace seller names, custom framing, price history (poll
and store the answers), checkout. Failed calls and refused inputs are not
charged; a not-found (an unknown product, category, brand or store) is charged.

### 71. Sneakers and Sportswear -- Nike sale prices, sizes with GTIN, release calendar

Nike (nike.com, including Jordan Brand). Namespace `nike`, 8 endpoints:
`search`, `product`, `category`, `brand`, `deals`, `releases`, `release`,
`reviews`. 1 credit per call; `credits_used` in the response is what was
charged. `country` is a two-letter storefront code (default `"us"`,
www.nike.com; 62 storefronts in 42 countries, `"cn"` is www.nike.com.cn) and
`language` picks the storefront language where a country has several (`ch`:
de, en, fr, it; `be`: nl, de, en, fr; `ca`: en, fr; `us`: en, es; `jp`: ja,
en). `releases` and `release` are not offered on `vn`, `cn` or `jp` in
English; `reviews` is not offered on `cn`. The request timeout is raised to at
least 240s on every endpoint. Nike has no public API for catalog, prices or
launches. Pair it with the `footlocker`, `dicks`, `amazon` and `ebay`
namespaces for a price check on the same style code.

```python
from scavio import ScavioClient

client = ScavioClient()
nk = client.nike

# --- One product: price next to Nike's full price and discount percent as Nike gives them,
#     every size with its GTIN and Nike's status (sizes, not stock levels), colorways.
p = nk.product("DD1503-103")["data"]
print(p["name"], p["price"], p["full_price"], p["discount_percent"], p["currency"], p["status"])
for s in p["sizes"][:5]:
    print(s["label"], s["localized_label"], s["gtin"], s["status"])
for c in p["colorways"][:3]:
    print(c["style_color"], c["color"], c["price"], c["full_price"])

# --- The same style color on other storefronts, each in its own currency.
for country in ("gb", "fr", "jp"):
    hits = nk.search("DD1503-103", country=country)["data"]
    print(country, [(i["style_color"], i["price"], i["currency"]) for i in hits["items"][:1]])

# --- Lists: search, a listing, Jordan / ACG / SB, the Sale listing (first page only: 24 groups).
hits = nk.search("dunk low", sort="price_low")["data"]
for it in hits["items"][:5]:
    print(it["style_color"], it["name"], it["price"], it["full_price"], it["promotions"])
token = hits["facets"][0]["options"][0]["filter"]
narrowed = nk.search("dunk low", filter=token)["data"]
mens = nk.category("mens-shoes-nik1zy7ok")["data"]
jordan = nk.brand("jordan")["data"]
sale = nk.deals(gender="women")["data"]
print(hits["total"], narrowed["total"], mens["total"], jordan["total"], sale["total"])

# --- The launch calendar: price, release start, method and a per-size level for launch items.
cal = nk.releases()["data"]
for l in cal["launches"][:3]:
    print(l["style_color"], l["name"], l["price"], l["release_start"], l["method"])
    print([(s["size"], s["level"], s["available"]) for s in l["sizes"][:4]])
bred = nk.release("IX8180-001")["data"]
print(bred["thread"]["title"], bred["count"])

# --- A review summary: totals, averages, Nike's own summary and the 3 newest reviews.
r = nk.reviews("CW2288-111")["data"]
print(r["total_reviews"], r["average_rating"], r["average_size_rating"], r["review_summary"])
```

Prices are per storefront and differ between markets, also inside the euro
zone. Captured 2026-11-24: the Nike Dunk Low (style color DD1503-103) at
$78.97 next to a $120 full price (34%) on www.nike.com, £54.99 next to £109.99
(50%) on nike.com/gb, €59.99 next to €119.99 (50%) on nike.com/fr and ¥17,050
on nike.com/jp. `price`, `full_price` and `discount_percent` are as Nike gives
them; `promotions` carry Nike's offer text with its start and end dates (UTC),
as given. Search and the list methods return Nike's first page only (the 24
product groups Nike's page shows first; `total` and `total_pages` as Nike
gives them); `search` takes one facet token in `filter` (a token from a
filtered answer already carries the filters applied there), the list methods
up to 6. Product sizes carry a GTIN and Nike's status, not a stock level.
Launch items carry `method` (LINE or DRAW, as Nike labels it) and a per-size
`level` (HIGH, MEDIUM, LOW or OOS as Nike gives it); before a launch Nike can
show LOW on every size. Read-only data: no entry or purchase. Reviews are the
summary and the 3 newest reviews, no paging and no reviewer names. Not
available: store locator, in-store or pickup stock, stock levels for regular
products, review paging or Q&A, search suggestions, pages past the first,
member prices, gift cards, Nike Factory store prices, Converse, checkout.
Failed calls and refused inputs are not charged; a not-found (an unknown
product, listing or launch) is charged.

### 72. Office Supplies -- Staples ink and paper prices, price per unit, store stock near a ZIP

Staples (staples.com, the US office supply retailer; Staples Canada at
staples.ca). Namespace `staples`, 12 endpoints: `search`, `product`,
`category`, `categories`, `deals`, `coupons`, `store_stock`, `stores`,
`store`, `reviews`, `questions`, `trending`. 1 credit per call;
`credits_used` in the response is what was charged. `country` is `"us"`
(default, www.staples.com, USD) or `"ca"` (www.staples.ca, Staples Canada,
CAD) and `language` is `"en"` (default) or `"fr"` (with `"ca"` only), on
`search` and `product`; every other method is US only (no `country`). The
request timeout is raised to at least 240s on every endpoint. Staples has no
public API for its catalog, prices or store stock (Staples Business Advantage
connects contract buyers' purchasing systems). Pair it with the `amazon`,
`walmart`, `target` and `bestbuy` namespaces for a price check on the same
item.

```python
from scavio import ScavioClient

client = ScavioClient()
st = client.staples

# --- Search: 40 a page, Staples' own price per unit ($5.00/Ream, $0.10 Cost Per Page).
hits = st.search("copy paper", sort="price_low")["data"]
print(hits["total"], hits["total_pages"])
for it in hits["items"][:5]:
    print(it["item_id"], it["name"], it["price"], it["was_price"], it["price_per_unit_text"])
token = hits["facets"][0]["values"][0]["filter"]
narrowed = st.search("copy paper", filters=[token], brand="Hammermill")["data"]

# --- One product: price per unit, pack size, page yield, Staples' promotion texts with their
#     expiry, coupon codes, plus delivery dates for a ZIP and pickup units at one store.
p = st.product("122374", zip="60540", store="1633")["data"]
print(p["name"], p["price"], p["was_price"], p["price_per_unit"], p["price_per_unit_unit"])
print(p["pack_size"], p["page_yield"], p["offer_expires"], [x["text"] for x in p["promotions"]])
print(p["availability"]["pickup"], [(o["mode"], o["date_text"]) for o in p["availability"]["options"]])

# --- Units of one item at the stores near a ZIP that have it for pickup, as Staples reports them.
ss = st.store_stock("2724258", "60540")["data"]
print(ss["name"], ss["count"], ss["total_units"])
for s in ss["stores"]:
    print(s["store_number"], s["address"]["city"], s["distance_miles"], s["units"], s["pickup_text"])

# --- Canada: Staples Canada's top matches and its products, in English or French (CAD).
ca = st.search("hp 67", country="ca")["data"]
for it in ca["items"]:
    print(it["item_id"], it["handle"], it["name"], it["price"], it["currency"])
cp = st.product(handle=ca["items"][0]["handle"], country="ca")["data"]
print(cp["name"], cp["price"], cp["currency"], cp["barcode"])

# --- Reviews (up to 100 a page) and customer questions with their answers.
rv = st.reviews("24430099", limit=100, sort="newest")["data"]
print(rv["total"], rv["rating"], rv["review_summary"])
for r in rv["reviews"][:3]:
    print(r["rating"], r["title"], r["verified_purchase"], r["incentivized"])
qa = st.questions("990119", sort="most_answered")["data"]
for q in qa["questions"][:3]:
    print(q["text"], [a["text"] for a in q["answers"][:1]])

# --- Deals, coupons, stores, categories, trending.
deals = st.deals(query="laptop")["data"]
coupons = st.coupons()["data"]
print([(c["code"], c["headline"], c["ends"]) for c in coupons["coupons"][:3]])
stores = st.stores(city="Chicago, IL")["data"]
paper = st.categories(category="SC1676")["data"]
listing = st.category("CL140691", sort="rating")["data"]
print(deals["total"], stores["count"], paper["count"], listing["total"], st.trending()["data"]["terms"])
```

Prices are national: the ZIP changes delivery availability and dates, the
store changes pickup units, neither changes the price. Captured 2026-11-24:
Hammermill Copy Plus (item 122374, 10 reams) at $49.99 next to Staples'
Regular $83.19, at "$5.00/Ream", with "Offer Expires on 11/28/2026"; the HP
64XL Black High Yield cartridge (item 2724258, "Prints Up to 600 Pages") at
Staples' own "$0.10 Cost Per Page", in stock at 7 stores near ZIP 60540 with
63 units in all (12 at store 1633, Naperville, "Ready in 30 mins"). `price`
and `was_price` are as Staples shows them (`was_price` is Staples' Regular
price, given only when above the price); `discount_percent` is computed by
Scavio from the two. `store_stock` lists only the stores that have the item;
an empty list means no nearby store has it or it is not offered for store
pickup. Staples returns a `threshold` value beside the units; it is passed
through as given. staples.com publishes no UPC (`model` is the manufacturer
part number); Staples Canada products carry a `barcode`. Canada search returns
Staples Canada's top matches (about 5, no paging, sort or filters). Reviews
carry no reviewer names and are pooled across an item's sizes and packs. Not
available: the weekly ad, search suggestions, print and tech service prices,
ink recycling rewards, Rewards member prices, price match requests, Staples
Business Advantage contract prices, price history (poll and store the
answers), checkout. Failed calls and refused inputs are not charged; a
not-found (an unknown item, class, department or store) is charged.

### 73. Dollar Stores -- Dollar Tree case prices, unit prices, store stock

Dollar Tree (dollartree.com, the US and Canada discount variety store
chain). Namespace `dollartree`, 10 endpoints: `search`, `product`,
`category`, `categories`, `brand`, `deals`, `store_stock`, `stores`, `store`,
`reviews`. 1 credit per call, `stores` 5; `credits_used` in the response is
what was charged. Every method is US only (www.dollartree.com, USD; no
`country`) except `store`, which also takes `country="ca"` (Dollar Tree
Canada store pages, English, no prices): Dollar Tree Canada has no shopping
site. The request timeout is raised to at least 240s, and to 300s on
`store_stock`, `stores` and `reviews`. Dollar Tree has no public API for its
catalog, prices or store stock (suppliers work through its vendor portal and
EDI). Pair it with the `dollar_general`, `walmart`, `target` and `instacart`
namespaces for a price check on the same item.

```python
from scavio import ScavioClient

client = ScavioClient()
dt = client.dollartree

# --- Search: 48 a page, unit price next to Dollar Tree's own case price and case pack.
hits = dt.search("paper plates", sort="price_low")["data"]
print(hits["total"], hits["total_pages"])
for it in hits["items"][:5]:
    print(it["item_id"], it["name"], it["price"], it["case_price"], it["case_pack"], it["minimum_quantity"])
facet_id = hits["facets"][0]["values"][0]["id"]
narrowed = dt.search("paper plates", filters=[facet_id], price_point=1.25)["data"]

# --- One item: unit price, case price, case pack, minimum order, split-case rules, online stock.
p = dt.product("221159")["data"]
print(p["name"], p["price"], p["case_price"], p["case_pack"], p["minimum_quantity"], p["split_case"])
print(p["banner_code"], p["split_case_fee"])  # raw Dollar Tree fields, as given
print(p["online_stock"], p["upcs"][:3])

# --- Units at one store plus its nearby stores (store number required; slow: tens of seconds).
near = dt.stores("60540")["data"]  # 5 credits
store_number = near["stores"][0]["store_number"]
ss = dt.store_stock("221159", store_number)["data"]
print(ss["store"]["units"], ss["nearby_in_stock"], len(ss["nearby_stores"]))
home = ss["ship_to_home"]  # max_order_units: the most units orderable for delivery, not cases x case_size
print(home["dc_number"], home["cases"], home["max_order_units"], home["eta"], ss["ship_to_store"]["eta"])

# --- Store pages (US, or Canada with country="ca"), with hours and services.
s = dt.store(slug="ny/new-york/2182-3rd-avenue")["data"]
print(s["store_number"], s["address"]["city"], s["accepts_ebt"], s["more_choices"])
ca = dt.store(slug="on/toronto/2340-eglinton-ave-west", country="ca")["data"]

# --- Newest reviews (up to about 98 per call), with syndication flags.
rv = dt.reviews("206652")["data"]
print(rv["rating"], rv["review_count"], rv["count"])
for r in rv["reviews"][:3]:
    print(r["rating"], r["title"], r["syndicated"], r["syndication_source"])

# --- Categories, a category listing, a brand, and the deal listings.
tree = dt.categories()["data"]
listing = dt.category("3804024826", sort="price_low")["data"]
dixie = dt.brand("Dixie")["data"]
more = dt.deals(type="more_choices")["data"]
print(tree["total_categories"], listing["total"], dixie["total"], more["total"])
```

Prices are Dollar Tree's online unit prices from one national online price
list (the same at every store and ZIP measured); Dollar Tree notes that prices
and availability may vary between stores and online, and in-store shelf
prices are not published online. Online orders are by the case. Captured
2026-11-24: item 221159 (9-in. White Paper Plates, 40-ct. Packs) at $1.50 a
unit, `case_pack` 30, `case_price` $45.00, `minimum_quantity` 5; item 380886
(Heavy-Duty 10-in Ultra Paper Plates, 10-pc Pack) at $1.50 a unit, 24 to a
case, $36.00 a case. A case pack or case price Dollar Tree gives as 0 is
`None`, never computed; stores sell single units. `split_case.available` is
computed by Scavio as `minimum_quantity < case_pack` (Dollar Tree's own flag
reads N on every item); on `product`, `split_case_fee` is Dollar Tree's raw
field as given (its meaning is not published, so it is not a fee) and
`banner_code` is Dollar Tree's banner code (DT or FD), not a store-brand flag.
`store_stock` needs a store number (a ZIP alone does not pick a store): item
221159 showed 116 units at store 5126 (New York) and 63 nearby stores, 59 of
them with stock; `ship_to_home` came from distribution centre 99006 with 2,374
cases of 30 and `max_order_units` 75,570 (the most units orderable for
delivery, the same at every store). `store.status` can be `None`, and some
rural stores list no nearby stores.
`store_stock`, `stores` and `reviews` are slow (usually 10-35 s, up to about
2.5 minutes). Search matches item numbers, not UPCs. Reviews are the newest
only (no other sort, no star filter, no Q&A, no reviewer names); many are
syndicated from brand sites and flagged. More Choices is Dollar Tree's
multi-price assortment. Not available: search suggestions, the weekly ad,
deal validity dates, Quick Order / bulk ordering, gift cards, Canada products
and prices, price history (poll and store the answers), checkout. Failed calls
and refused inputs are not charged; a not-found (an unknown item, category,
brand or store) is charged.

### 74. Tires -- Discount Tire tire prices by store, vehicle fitment, store stock

Discount Tire (discounttire.com, the US tire and wheel retailer, America's
Tire in parts of CA, PA, NJ and NY). Namespace `discounttire`, 15 endpoints:
`search`, `vehicle`, `vehicle_tires`, `product`, `model`, `store_stock`,
`stores`, `store`, `reviews`, `store_reviews`, `wheels`, `browse`,
`categories`, `suggestions`, `appointments`. 1 credit per call;
`credits_used` in the response is what was charged. Every method is US only
(www.discounttire.com, USD; no `country`): Discount Tire and America's Tire
are one catalog. The request timeout is raised to at least 240s. Discount
Tire has no public product API (it runs an affiliate programme through CJ,
and fleet customers use an account portal). Pair it with the `walmart`,
`sams_club` and `amazon` namespaces for the same tire (match on
manufacturer part number or GTIN), and with `autozone` and `oreilly` for
parts. See the [Discount Tire API page](https://scavio.dev/discounttire-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
dt = client.discounttire

# --- Tires in one size at one store: price per tire, promotions with end dates, units there.
hits = dt.search("225/65R17", store="1009", sort="price_low")["data"]
print(hits["store"]["name"], hits["total"])
for it in hits["items"][:5]:
    print(it["item_number"], it["name"], it["price"], (it["stock"] or {}).get("units"), it["promotions"])
# No set-of-four price field: 4 x price is arithmetic, label it as such.
print("4 tires (arithmetic):", 4 * hits["items"][0]["price"])

# --- The same tire at another store, chosen by ZIP (the nearest store is used and echoed).
p = dt.product("108547", zip="85251")["data"]
print(p["store"]["store_code"], p["store"]["brand"], p["price"], p["gtin"], p["manufacturer_part_number"])
print(p["tire"]["load_index_speed"], p["tire"]["utqg"], p["tire"]["tread_depth"])

# --- Vehicle fitment, one step per call: years -> makes -> models -> trims -> size options -> fitment.
makes = dt.vehicle(year=2022)["data"]["options"]
models = dt.vehicle(year=2022, make="Ford")["data"]["options"]        # [{vehicle_id, model}]
trims = dt.vehicle(vehicle_id="17361")["data"]["options"]             # [{trim_id, trim}]
sizes = dt.vehicle(vehicle_id="17361", trim_id="52455")["data"]["options"]  # [{assembly_id, ...}]
fit = dt.vehicle(vehicle_id="17361", trim_id="52455", assembly_id="0000E28B")["data"]["fitment"]
print(fit["front_size"], fit["rear_size"], fit["staggered"], fit["optional_sizes"][:1])

# --- Tires that fit the vehicle at one store, original equipment flagged.
vt = dt.vehicle_tires("17361", "52455", "0000E28B", store="1009")["data"]
print(vt["total"], [i["name"] for i in vt["items"] if i["original_equipment"]])
# Staggered vehicles come back as front / rear sets, each tire with its own price.
sets = dt.vehicle_tires("16990", "51166", "0000DI40", store="1009")["data"]
first = sets["items"][0]
print(first["front"]["price"], first["rear"]["price"], first["price_note"])
# Treadwell ranking: Discount Tire's own estimates, as given.
tw = dt.vehicle_tires("17361", "52455", "0000E28B", store="1009", ranking="treadwell")["data"]

# --- Exact units at the stores near a ZIP (5 stores per page).
ss = dt.store_stock("108547", "85251", radius=25)["data"]
for s in ss["stores"]:
    print(s["store_code"], s["distance_miles"], s["stock"][0]["units"], s["stock"][0]["message"])

# --- Every size of a model, wheels, browse, categories, suggestions.
m = dt.model("michelin-defender-2", store="1009")["data"]
print(m["item_count"], m["price_range"])
wheels = dt.wheels(diameter=20, width=9, bolt_pattern="6-135", store="1009")["data"]
allseason = dt.browse(category="all-season-tires", store="1009")["data"]
cats = dt.categories()["data"]
sugg = dt.suggestions("michelin")["data"]

# --- Stores, one store, reviews, and the read-only appointment calendar.
stores = dt.stores("85251")["data"]
store = dt.store("1009")["data"]
print(store["brand"], store["hours"][:2])
rv = dt.reviews("108547", sort="most_helpful")["data"]
print(rv["rating"], rv["review_count"], rv["total_pages"])
srv = dt.store_reviews("1009")["data"]
cal = dt.appointments("1009")["data"]
print([(d["date"], d["bookable"], d["slot_count"]) for d in cal["days"]])
```

Prices, stock and promotions are per store: `search`, `vehicle_tires`,
`product`, `model`, `wheels` and `browse` take `store` (a store code from
`stores`) or `zip` (the nearest store is used), and every answer names the
store used in `store`. Price can differ between stores and is not different
at every store: measured 2026-11-25, Michelin Defender 2 225/65R17 (item
108547) was $206 a tire at 9 stores in 8 states and $205 at an America's Tire
store in New Jersey; across 45 tires, the stores measured in Texas, Florida
and Washington showed no differences, a California store 1, a Michigan store
3 and the New Jersey store 13 of 32. `price` is per tire or wheel: Discount
Tire publishes no set-of-four price. Promotions are Discount Tire's own title
and text with its end date (`ends`, ISO 8601 UTC, and `ends_text` as given);
no start date. Captured 2026-11-25: the 2022 Ford F-150 XLT Crew Cab 2WD
(`vehicle_id` 17361, `trim_id` 52455, `assembly_id` 0000E28B) runs 245/70R17
and had 157 tires at store 1009; the 2022 Corvette Stingray (245/35R19 front,
305/30R20 rear) had 93 front / rear sets (a set is 2 front + 2 rear).
Treadwell ranking fields are Discount Tire's own estimates, as given. Store
stock is the exact unit count per store; a store with 0 units can still say
"Available as soon as <date>". Reviews are Discount Tire's own, fully paged,
with no reviewer names. Appointments are read only: Scavio never books; slot
`start` and `end` are the store's local time (YYYY-MM-DDTHH:MM, no time
zone). Not available: the deals page text, road hazard and certificate prices,
financing, installation and fee amounts, the Treadwell chat, fleet accounts,
Tire Rack, price history (poll and store the answers), checkout and booking.
Failed calls and refused inputs are not charged; a not-found (an unknown
item, model, category, brand or store) is charged.

### 75. Tools and equipment -- Vevor prices per storefront, deals, shipping by state

VEVOR (vevor.com, the tools and equipment seller with storefronts in 13
countries). Namespace `vevor`, 11 endpoints: `search`, `product`, `shipping`,
`reviews`, `questions`, `suggestions`, `categories`, `category`,
`collections`, `deals`, `prices`. 1 credit per call, `prices` 3;
`credits_used` in the response is what was charged. Every method except
`prices` takes `country` (default `us`) and `language` (default the
storefront's first); `prices` takes `sku` only and asks every storefront. The
request timeout is raised to at least 240s. VEVOR has no public product API
(it runs an affiliate programme through Awin and other networks; the Pro
Member, Dealer & Distributor and dropshipping programmes are sign-up forms,
not APIs). VEVOR also sells on other marketplaces: pair it with the `amazon`,
`walmart`, `home_depot`, `tractorsupply`, `tiktok_shop` and `ebay` namespaces
for the same item (match on model or SKU evidence), and with `harbor_freight`
as an alternative store, not the same item. See the
[Vevor API page](https://scavio.dev/vevor-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
vv = client.vevor

# --- Search in the storefront language: 60 items a page, price, was price during a deal, stock.
hits = vv.search("welder")["data"]
print(hits["market"], hits["total"], hits["has_more"])
for it in hits["items"][:5]:
    print(it["sku"], it["name"], it["price"], it["was_price"], it["currency"], it["deal_ends"], it["stock_units"])
# Each storefront language has its own search index: search de in German.
de = vv.search("schweissgeraet", country="de", sort="price_low", in_stock=True)["data"]

# --- One product: deal window, variants with their own price and stock, specs.
p = vv.product("DHJMIGMMAMIGLL6WNV5")["data"]
print(p["price"], p["was_price"], p["deal"], p["stock_units"])
for v in p["variants"]:
    print(v["sku"], v["attributes"], v["price"], v["stock_units"])

# --- Shipping: the state drives the fee and delivery date in the US (province in Canada).
ship = vv.shipping("DHJMIGMMAMIGLL6WNV5", state="AK", zip="99501")["data"]
print(ship["fee"], ship["currency"], ship["free_shipping"], ship["delivery"])

# --- The same SKU on all 13 storefronts, each in its own currency (3 credits).
pr = vv.prices("GYQXJBMQJQYPKEO1LV0")["data"]
for s in pr["storefronts"]:
    print(s["country"], s["status"], s["price"], s["currency"], s["was_price"], s["stock_units"])

# --- Reviews (one pool shared across storefronts, many languages), questions.
rv = vv.reviews("CKKMJ3300LBSAPPKZV1", page_size=100, sort="newest")["data"]
print(rv["rating"], rv["review_count"], [(r["language"], r["country"]) for r in rv["reviews"][:3]])
qa = vv.questions("DHJMIGMMAMIGLL6WNV5")["data"]

# --- Category tree, one category, Best Sellers, Daily Deals, suggestions.
tree = vv.categories()["data"]
ice = vv.category("40035", sort="price_low")["data"]
print(ice["title"], ice["total"], ice["total_is_lower_bound"])
best = vv.collections(type="best_sellers")["data"]
daily = vv.deals(type="daily_deals")["data"]
sugg = vv.suggestions("ice")["data"]
```

Storefronts (`country`, `language`): `us` (www.vevor.com, USD; en, es), `ca`
(www.vevor.ca, CAD; en, fr), `gb` (www.vevor.co.uk, GBP), `au`
(www.vevor.com.au, AUD), `de`, `fr`, `es`, `it`, `nl` (EUR, each in its own
language), `pl` (PLN), `mx` (MXN, es), `no` (www.vevor.co.no, EUR) and `eu`
(eur.vevor.com, VEVOR's storefront for the other European countries, EUR; en,
sv, da, fi, no, pt, cs, el, sk, hu, ro). The same SKU has its own price on each
storefront: measured 2026-11-25, one SKU (GYQXJBMQJQYPKEO1LV0) was 195.01 USD
on www.vevor.com, 233.90 CAD on www.vevor.ca, 175.90 GBP on www.vevor.co.uk,
170.90 EUR on www.vevor.de, 261.99 EUR on www.vevor.co.no and 721.90 PLN on
www.vevor.pl. Price and stock do not change by ZIP; the shipping fee and
delivery date change by US state (`state`, required for `us`) or Canadian
province (`province`, required for `ca`): a welder to Alaska (AK 99501) had a
$130 fee, contiguous states were measured free. `was_price` is given only while
a VEVOR deal is active (`deal.starts` / `deal.ends` as VEVOR gives them) or
when VEVOR's page shows its own strikethrough price, otherwise `None`: never
compute a discount from it. Search and listing totals are exact up to 100 and
then read "100+" (`total_is_lower_bound`). Reviews are one pool shared across
storefronts and a product's variants, so they come in many languages, fully
paged up to 100 a page, with no reviewer names. Not available: coupon codes
(VEVOR shows them only after a claim), the pickup store, Pro or bulk prices,
financing, the ships-from warehouse, VEVOR's listings on other marketplaces
(use those namespaces), price history (poll and store the answers), checkout.
Failed calls and refused inputs are not charged; a not-found (an unknown SKU
or category, or a SKU the storefront does not sell) is charged.

### 76. Liquidation auctions -- Nellis Auction lot prices, bid history, sold prices

Nellis Auction (nellisauction.com, the liquidation auction marketplace with
pickup warehouses in Las Vegas, Phoenix, Houston, Philadelphia, Denver and
Dallas). Namespace `nellis`, 4 endpoints: `search`, `item`, `locations`,
`categories`. 1 credit per call; `credits_used` in the response is what was
charged. `search`, `locations` and `categories` take `location` (default
`las-vegas`); `item` takes an `id` or a `url`. The request timeout is raised
to at least 240s. Nellis Auction has no public API. Pair a lot with the
`amazon` and `walmart` namespaces for the same item's new price and with
`ebay` for sold prices (match on title and brand: Nellis shows no UPC). See the
[Nellis Auction API page](https://scavio.dev/nellis-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
nl = client.nellis

# --- Open auctions in one shopping location: current bid, bids, Estimated Retail Price, close time.
hits = nl.search("robot vacuum")["data"]
print(hits["location"], hits["total"], hits["has_more"])
for it in hits["items"][:5]:
    print(it["id"], it["title"], it["current_bid"], it["bid_count"], it["retail_price"], it["closes"])
# Another location, most bids first, 48 a page.
phx = nl.search("vacuum", location="phoenix", sort="bids_high", page_size=48)["data"]

# --- One lot, open or sold: final price of a sold lot (before the premium), bid history.
lot = nl.item("141100004")["data"]
print(lot["market_status"], lot["final_price"], lot["retail_price"], lot["buyer_premium_percent"])
for b in lot["bid_history"]:
    print(b["time"], b["amount"], b["status"])

# --- Pickup warehouses with hours, and live category / brand / auction-event counts.
wh = nl.locations(location="las-vegas")["data"]
for w in wh["locations"]:
    print(w["name"], w["city"], w["state"], w["hours"]["monday"])
cats = nl.categories(location="houston", category="Electronics")["data"]
print(cats["total_open_items"], cats["subcategories"][:3])
```

Shopping locations (`location`): `las-vegas`, `phoenix`, `houston`,
`philadelphia` (pickup in Delran, NJ), `denver` and `dallas` (run by Lots Of
Auctions), with 13 pickup warehouses in all. Search lists open auctions only,
as Nellis's own search does; a closed or sold lot is read by id with `item`,
and a sold lot's `final_price` is the winning bid before Nellis's buyer's
premium and tax. `retail_price` is Nellis's own "Estimated Retail Price", as
Nellis labels it, not an MSRP. The buyer's premium is, in Nellis's words,
"typically 15% but may vary based on the auction event"
(`buyer_premium_percent` per lot). Captured 2026-11-25: a sold lot (id
141100004, Estimated Retail Price 9.99) closed at a final price of 6 after 5
bids. Bids move live: `current_bid`, `bid_count` and `closes` are as of the
fetch. `bid_history` gives time, amount and Winning or Outbid, with no bidder
names. Not available: closed or sold lots in search, search suggestions,
shipping (pickup only), UPC or model numbers, buy-now, reserve prices, live
bid updates, bidding, watchlists and checkout. Failed calls and refused inputs
are not charged; a not-found (an unknown id, or a category with no open lots)
is charged.

### 77. Skincare -- Dermstore prices, offers by brand, US vs Canada

Dermstore (dermstore.com, the US skincare and beauty retailer, shipping to
the US and Canada). Namespace `dermstore`, 7 endpoints: `search`, `list`,
`product`, `suggestions`, `offers`, `brands`, `categories`. 1 credit per
call; `credits_used` in the response is what was charged. Every method takes
`country` (`us` default, prices in USD; `ca`, Dermstore's own Canadian dollar
prices, not converted). The request timeout is raised to at least 240s.
Dermstore has no public API; its affiliate programme runs on Awin and offers
product feeds to approved publishers. Pair a product with the `sephora`,
`ulta` and `amazon` namespaces for the same product and size elsewhere (match
on UPC, or brand + name + size). See the
[Dermstore API page](https://scavio.dev/dermstore-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
dm = client.dermstore

# --- Search: price, RRP, Dermstore's offer text per product.
hits = dm.search("uv clear spf 46")["data"]
print(hits["market"], hits["total"], hits["has_more"])
for it in hits["items"][:5]:
    print(it["sku"], it["name"], it["price"], it["rrp"], it["discount_percent"], it["offer"])
# The same search in Canada: Dermstore's own CAD prices.
ca = dm.search("uv clear spf 46", country="ca")["data"]
# A mapped keyword returns the page Dermstore sends it to.
sun = dm.search("sunscreen", sort="discount", page_size=100)["data"]
print(sun["resolved_from"])

# --- Any list page: a brand, /sale or an offer page.
brand = dm.list("/brands/eltamd", include_facets=True)["data"]

# --- One product: variants with their own price and stock, UPC, offer banner, 10 latest reviews.
p = dm.product("13806521")["data"]
print(p["price"], p["rrp"], p["upc"], p["offer"]["title"], p["auto_replenish"])
for v in p["variants"]:
    print(v["sku"], v["option"], v["price"], v["in_stock"])

# --- Current offers with their end times, brands and categories.
for o in dm.offers()["data"]["offers"]:
    print(o["title"], o["code"], o["threshold"], o["ends"], o["list_path"])
brands = dm.brands(letter="E")["data"]
cats = dm.categories()["data"]
```

`rrp` is Dermstore's RRP as given; `discount_percent` is computed by Scavio
from price and RRP, only when the RRP is above the price. `offer` is
Dermstore's own promotion text, as given; code rates differ by brand.
Captured 2026-11-25: EltaMD UV Clear Broad-Spectrum SPF 46 (1.7 fl. oz., SKU
11370303) at 46 USD and 65.78 CAD; Medik8 offered "30% Off With Code JOY +
Gift", while SkinCeuticals offered "Earn 10% Back + $25 Gift" (double points,
as Dermstore states it). A mapped keyword (sunscreen, retinol, eltamd) returns
the products of the page Dermstore sends it to, reported in `resolved_from`.
Offers carry the end time Dermstore gives (`ends`); Dermstore gives no start
date. Not available: a full review feed or review paging (only the 10 latest
via `product`), Q&A, member (VIP) prices, cart or checkout prices, price
history (poll and store the answers), offer start dates. Failed calls and
refused inputs are not charged; a not-found (an unknown SKU or list path) is
charged.

### 78. Local marketplace -- OfferUp asking prices by city, cars and trucks, sellers

OfferUp (offerup.com, the US local marketplace for buying and selling used
items, cars and trucks). Namespace `offerup`, 5 endpoints: `search`,
`listing`, `category`, `categories`, `seller`. 1 credit per call; `listing`
is 1, or 2 when the listing needs a second, costlier fetch. `credits_used` in
the response is what was charged. US only (no `country`), prices in USD.
`search` and `category` take a US ZIP (required). The request timeout is
raised to at least 240s. OfferUp has no public API for reading listings;
OfferUp for Business (OfferUp Motors, Storefronts) is seller-side tooling
that syncs a dealer's own inventory into OfferUp. Pair a listing with the
`amazon` and `walmart` namespaces for the same item's new price and with
`mercari` sold search for sold prices (match on model and title). See the
[OfferUp API page](https://scavio.dev/offerup-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ou = client.offerup

# --- The same keyword in two US metros: asking prices around each ZIP.
for zip_code in ("98101", "60601"):
    feed = ou.search("iphone 15", zip_code)["data"]
    print(feed["location"]["resolved"], feed["location"]["radius_miles"], feed["count"], feed["has_more"])
    for it in feed["items"][:5]:
        print(it["listing_id"], it["title"], it["price"], it["city"], it["state"], it["sponsored"])
    print(feed["filters_not_applied"])

# --- Cars and trucks: dealer listings, model year, mileage.
trucks = ou.search("toyota tacoma", "75201", seller_type="dealer", year_min=2018,
                   max_mileage=100000, sort="lowest_mileage")["data"]
for it in trucks["items"][:5]:
    print(it["title"], it["price"], it["vehicle_miles"])

# --- One listing: condition, posted date, vehicle details (no VIN), seller numbers.
li = ou.listing("7a392126-fb9d-34c2-a6d8-1b94698428df")["data"]
print(li["price"], li["condition"], li["posted_at"], li["vehicle"], li["seller"]["seller_type"])

# --- A category around a ZIP, the category tree and a seller's public profile.
furniture = ou.category("furniture", "90012")["data"]
tree = ou.categories()["data"]
dealer = ou.seller("8668343")["data"]
print(dealer["rating"], dealer["rating_count"], dealer["items_sold"], dealer["count"])
```

`location.resolved` is the area OfferUp named for the ZIP and
`location.radius_miles` the radius it applied (captured 2026-11-25: 98101
resolved to Seattle, 60601 to Chicago, both 30 miles). Captured 2026-11-25:
"toyota tacoma" around 75201 (Dallas, 80 miles) with `seller_type="dealer"`,
`year_min=2018`, `max_mileage=100000` and `sort="lowest_mileage"` listed a 2025
Toyota Tacoma 2WD at 35495 USD with 10017 miles. `filters_not_applied` lists
any filter OfferUp did not apply to the feed; `seller_type` applies in Cars &
Trucks only (on search it limits the results to category 5.1). Promoted
OfferUp listings are marked `sponsored`. About 48 listings a page up to page
50, no total count (`has_more`). Search tiles carry no posted date or
condition (`listing` does). Prices are asking prices, not sold prices.
Private sellers: no seller names (a dealer or business account's name only),
usernames, avatars, phone numbers, emails, street addresses, coordinates or
VINs; phone numbers, emails and VIN-like codes in titles and descriptions read
`[removed]`. Not available: sold listings or sold prices (OfferUp does not
show them publicly), shipping (OfferUp ended nationwide shipping in 2025;
listings are local pickup), search suggestions, a total result count, a
seller's listings past the first 20, messaging or offers. Failed calls and
refused inputs are not charged; a not-found (an unknown listing, category or
seller) is charged.

### 79. Canadian sporting goods and workwear -- SportChek and Mark's prices, sale dates, stock

SportChek (sportchek.ca, Canada's sporting goods retailer, a Canadian Tire
Corporation banner) and Mark's (marks.com, the Canadian workwear, casual
clothing and footwear retailer, a Canadian Tire Corporation banner; L'Equipeur
in French). Namespaces `sportchek` and `marks`, 8 endpoints each:
`search`, `list`, `product`, `suggestions`, `store`, `brands`, `categories`,
plus `reviews` on SportChek and `questions` on Mark's. 1 credit per call on
every endpoint; `credits_used` in the response is what was charged. Canada
only, prices in CAD. Answers take about 10-90 seconds: the request timeout is
raised to at least 240s, so allow up to 2 minutes per call. Mark's takes
`language="fr"` on `search`, `list`, `product`, `brands` and `categories` to
read L'Equipeur (lequipeur.com): the same product codes and CAD prices, French
titles. SportChek is English only. Neither banner has a public API. Pair a
product with the `amazon` and `walmart` namespaces for the same model at
Amazon.ca and Walmart.ca (match on brand, model, colour and size). See the
[SportChek API page](https://scavio.dev/sportchek-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme) and the
[Mark's API page](https://scavio.dev/marks-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
sc = client.sportchek

# --- Search: price, was price, sale label and end date, with the site's own footnote.
res = sc.search("winter jacket", include_facets=True)["data"]
print(res["total"], res["total_pages"], res["footnote"])
for it in res["items"][:5]:
    print(it["code"], it["name"], it["price"], it["was_price"], it["sale_ends"], it["badges"])

# --- Filters come from facets; deals pages and categories are list() paths.
women = sc.search("winter jacket", filters=[{"facet": "sku_gender_attr", "value": "Female"}],
                  deals="sale")["data"]
clearance = sc.list("/en/sale-clearance/clearance.html", sort="price_low")["data"]

# --- One product: each variant's price, was price, sale_ends and units.
p = sc.product("84166659F")["data"]
print(p["price"], p["sale_ends"], p["assigned_store"])
for v in p["variants"][:5]:
    print(v["colour"], v["size"], v["price"], v["units_at_store"], v["units_online"])

# --- SportChek reviews: summary, then pages of 8, 30, 30, 30.
rv = sc.reviews("84166659F")["data"]
print(rv["summary"]["average"], rv["summary"]["count"], rv["max_page"])

# --- Mark's, in English and in French (L'Equipeur), and its customer questions.
mk = client.marks
en = mk.product("75983776F")["data"]
fr = mk.product("75983776F", language="fr")["data"]
print(en["name"], en["price"], en["was_price"], "|", fr["name"], fr["price"])
qa = mk.questions("75984589F")["data"]
store = mk.store("589")["data"]
print(qa["total"], store["name"], store["nearby_count"])
```

`was_price` is the site's was price as given, only where the site shows one;
`footnote` is the site's own sentence on it ("Was price reflects the last
national regular price this product was sold for.", English pages). A percent
off is not returned: compute it from `price` and `was_price` and label it
computed. `sale_ends` is the sale end date the site shows, as given;
`price_message` is the site's promotion text. `units_at_store` are the units at
the store the site assigns to the request's region (`assigned_store`); a caller
cannot choose a store. In our checks prices were the same at every store
sampled. Captured 2026-11-25: SportChek's Columbia Women's Amaze Puff Down
Jacket (84166659F) at 206.24 CAD with the promotion "25% Off* - Discount
Applied. See details." and `sale_ends` December 1, 2026 (29 variants;
assigned store 237, Cornwall, ON); Mark's Dakota WorkPro Series 6114 work
boots (75983776F) at 124.99 CAD with a was price of 199.99 and `sale_ends`
November 25, 2026, the same price and code on L'Equipeur with a French title.
Search and list pages are 24 products (12 on Mark's category pages),
`page_size` says; `deals` on a deals page is a 400 (the page already is one).
SportChek reviews: page 1 is the first 8, pages 2-4 the next 30 each (up to 98
per sort and star filter), no reviewer names. Mark's questions: the newest 10
with answers, no asker names. `store` returns one store by number with up to
49 nearby stores. Not available: choosing a store for price or stock, stores
near a postal code, Mark's reviews, SportChek questions, the flyer, Triangle
Rewards or CT Money prices, price history (poll and store the answers), UPC or
barcodes (the site shows none), cart or checkout. Failed calls and refused
inputs are not charged; a not-found is charged.

### 80. Home Depot Canada -- prices and exact units per store, store vs online price

Home Depot Canada (homedepot.ca, The Home Depot's Canadian store: 182 stores in
10 provinces) is on the existing `home_depot` namespace. Pass `country="ca"` to
`search`, `product`, `reviews`, `stores` and `availability`; `category`,
`categories`, `stock`, `store` and `suggestions` are Home Depot Canada only and
need no country. `shipping` is US only (`country="ca"` is a 400, not charged). 1 credit per
call on every Canada call (the US stays at 2). Prices in CAD as Home Depot
Canada gives them; `language="fr"` returns French names and links with the same
ids and prices. Home Depot Canada has no public API. See the
[Home Depot API page](https://scavio.dev/homedepot-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()

# Search priced at one store: every product carries store_units and aisle / bay.
hits = client.home_depot.search("cordless drill", country="ca", store_id="7080")

# One item at a store: price is that store's price, online_price the online one.
stud = client.home_depot.product("1000112108", country="ca", store_id="7128")
print(stud["data"]["price"], stud["data"]["price_source"], stud["data"]["online_price"])

# One item at one store: the store's price, exact units, aisle and bay.
at_store = client.home_depot.availability("1001769719", store_id="7076", country="ca")

# Stores near a postal code or city (or latitude / longitude).
stores = client.home_depot.stores("M5V 2T6", country="ca")

# Exact units at every store near a postal code (no prices).
stock = client.home_depot.stock("1001769719", "H3B 1A1")
for s in stock["data"]["stores"]:
    print(s["store_id"], s["name"], s["units"])

tree = client.home_depot.categories(depth=2)
trees = client.home_depot.category("661103", store_id="7128", sort_by="price_low")
store = client.home_depot.store("7076")
words = client.home_depot.suggestions("christ")
```

Captured 2026-11-25: the 2-inch x 4-inch x 8-ft SPF Premium Stud (1000112108)
at store 7128 (ST-HENRI, QC) at 4.14 CAD (`price_source: "store"`) with 2858
units in aisle 19, bay 001, next to an `online_price` of 6.58. Prices can differ
by store (lumber does; the tools, Christmas tree and fridge sampled had one
price everywhere), and the online price can differ from a store's price.
Search takes `store_id` (default store 7274; `data.store` says which),
`page_size` 1-40, the sorts `best_match`, `price_low`, `price_high` and
`top_rated` (`top_sellers` is a 400 for Canada), facet `filters` from
`include_facets`, and `deals` (`special_buy`, `new_lower_price`, `savings`);
with `category_id` or `deals` the query is optional. `reviews` returns the
first 8 reviews per language and the first page of questions (page 2 is a 400;
no reviewer names). When Home Depot Canada has no store record for an item that
exists, `product` returns the online price with `store_price_returned: false`
and `availability` and `stock` answer an unbilled 502. Not available for Canada: UPC or barcodes
(Home Depot Canada shows none), structured sale end dates (the price badge and
Home Depot's promotion text only), delivery quotes (`shipping` is a 400 for
`ca`), the flyer, cart or checkout, price history (poll and store the answers).
For the same item at other Canadian retailers use the `canadian_tire`, `walmart`
(`domain="ca"`) and `amazon` (`country="ca"`) namespaces; match on brand and
model.

### 81. Best Buy Canada -- exact units per store, EHF by province, sale end dates

Best Buy Canada (bestbuy.ca, Best Buy's Canadian store: 142 stores across Canada
per Best Buy's FY2026 10-K, plus a marketplace of third-party sellers) is on the
existing `best_buy` namespace. Pass `country="ca"` to any of the nine methods;
`questions` is Best Buy Canada only and needs no country. 1 credit per call on
every Canada call (US credits are unchanged). Prices in CAD as Best Buy Canada
gives them; `language="fr"` returns French names, specs and links with the same
SKUs and prices. Best Buy's developer API (developer.bestbuy.com) covers
bestbuy.com only. See the
[Best Buy API page](https://scavio.dev/bestbuy-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
bb = client.best_buy

# Search: CAD price, regular price, savings, sale_ends_at and the ehf for province.
tvs = bb.search("4k tv", country="ca", sort="price_low", province="QC")["data"]
print(tvs["total_results"], tvs["results_capped"], tvs["products"][0]["price"])

# One product: UPC, sale start / end (UTC), EHF by province, open-box SKUs.
mac = bb.product(sku="19791103", country="ca")["data"]
print(mac["upc"], mac["price"], mac["regular_price"], mac["sale_ends_at"])
print(mac["ehf_by_province"], [(o["sku"], o["condition"], o["price"]) for o in mac["open_box"]])

# Exact units per store near a postal code (no prices: they are national).
avail = bb.availability(sku="19791103", country="ca", postal_code="H3B 4W8", max_stores=5)
for store in avail["data"]["products"][0]["stores"]:
    print(store["store_id"], store["name"], store["city"], store["units"], store["status"])

# Deal collections, stores, prices for up to 20 SKUs, and questions.
bf = bb.deals(country="ca", collection="black_friday")["data"]
print(bf["dates_text"])
stores = bb.stores(country="ca", postal_code="M5V 3L9")
prices = bb.prices(["19791103", "19296507"], country="ca")
qa = bb.questions(sku="19296507", sort="most_answered")
```

Captured 2026-11-25: the Apple MacBook Air 13.6" (2026, M5, 16GB / 512GB, SKU
19791103) at 1589.99 CAD (regular 1789.99, `sale_ends_at` 2026-12-03T07:00:00Z),
with 35 units in the Centreville store in Montreal (store 651). The price is
national (the same in every province and store); only the environmental
handling fee varies by province (`province`, default `ON`; `ehf_by_province` on
product and prices). A store with no stock record for the SKU comes back
`status: "unknown"` with `units: None`, never out of stock. Listings take
`page_size` 1-100 (default 24), the sorts `best_match`, `price_low`,
`price_high` and `rating` (`best_selling`, `best_discount` and `newest` are a
400 for Canada) and the extra filters `rating`, `sold_by`, `seller`,
`in_stock_online` and `facets`; results are capped at the first 2,000 of a query
(`results_capped`). Marketplace sellers come back named as Best Buy Canada lists
them. Product `rating` and `review_count` are null (read them from `reviews` or
`prices`). `deals` takes a collection (`black_friday`, `top_deals`,
`clearance`, `open_box`, `refurbished`); `dates_text` carries the collection's
own dates when its page states them ("Sale kicking off November 19 and running
until December 3" on the Black Friday collection). Not available for Canada:
per-store prices (the price is national), a Deal of the Day (Best Buy Canada has
none), results past 2,000 per query, review photos hosted off Best Buy, cart or
checkout, price history (poll and store the answers). For the same model at
other Canadian retailers use the `amazon` (`country="ca"`), `walmart`
(`domain="ca"`), `costco` (`country="ca"`) and `canadian_tire` namespaces; match
on brand and model.

### 82. Sephora Canada -- CAD prices, sale prices, dated offers, stores

Sephora Canada (sephora.com/ca, Sephora's Canadian store: 152 stores per its
store list on Nov 25, 2026) is on the existing `sephora` namespace. Pass
`country="ca"` to `search`, `category` and `product`; `brand`, `brands`,
`suggestions`, `offers`, `stores` and `store` are Sephora Canada only and need no
country. Canadian beauty prices in CAD (The Ordinary, Dior, Rare Beauty,
Supergoop and the rest of the catalogue) with sale prices and dated offers.
Credits: `search`, `category`, `brand`, `brands`, `suggestions`, `stores` and
`store` 1 each; `product` and `offers` 2 (US credits are the same and
unchanged). Product and SKU ids are the same as on sephora.com, with CAD prices
as Sephora Canada gives them (French prices such as `33,00 $` are read as
33.00); `language="fr"` returns French names, descriptions and facet values with
the same ids and prices. Sephora publishes no public product or store API. See
the
[Sephora API page](https://scavio.dev/sephora-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
seph = client.sephora

# Search: CAD price, list and sale price, sale scope, filters and facets.
oils = seph.search("lip oil", country="ca", filters={"on_sale": True}, include_facets=True)["data"]
for p in oils["products"]:
    print(p["product_id"], p["brand"], p["price"], p["list_price"], p["sale_price"], p["name"])

# One product: every SKU with price, sale price, in_stock and only_few_left.
item = seph.product(product_id="P428500", country="ca")["data"]
for sku in item["skus"]:
    print(sku["sku_id"], sku["size"], sku["price"], sku["in_stock"], sku["only_few_left"])
print(item["review_summary"]["source"])          # Sephora's own AI summary, labelled
print(len(item["latest_reviews"]))               # the 10 latest, no reviewer names

# Brands, a brand's products, suggestions, dated offers and stores.
brands = seph.brands()["data"]["brands"]
ordinary = seph.brand("the-ordinary", sort="best_selling")["data"]
terms = seph.suggestions("lip")["data"]["terms"]
for o in seph.offers()["data"]["offers"]:
    print(o["title"], o["eligibility"], o["promo_code"], o["end_date"], o["app_only"])
quebec = seph.stores(province="QC")["data"]
store = seph.store("toronto-eaton-centre")["data"]["store"]
print(store["address"], store["phone"], store["hours"])
```

Captured 2026-11-26: Dior Sauvage Eau de Parfum (`P428500`) at 128 to 300 CAD,
the 3.4 oz / 100 ml SKU 2038131 at 200 CAD with `in_stock: True` and
`only_few_left: False`; the Sephora Collection Oil Infusion Hydrating Lip Oil
(`P518068`) at a sale price of 10.50 CAD (list 15.00) in a `lip oil` search;
26 offers, among them 30% off Sephora Collection with `end_date`
2026-11-30T23:59:00.000-08:00; and 152 stores on the store list (ON 64, QC 26,
AB 22, BC 22). Listings take `sort`, `filters` (`brand`, `on_sale`, `new`,
`clean`, `rating` 1-4, `min_price`, `max_price`, `facets`, or a list of
`{"facet", "value"}`) and `include_facets`; a brand keyword such as
`the ordinary` answers that brand's products with a `redirect`. `zip` is US
only (a 400 with `country="ca"`). `review_summary` is Sephora's own
AI-generated summary of customer reviews and is labelled as Sephora's; read it
as Sephora's summary, not as a fact. Offers carry `end_date` as given and no
start date; app-only offers are flagged `app_only`. Store address and phone are
public business data, returned as captured. Not available for Canada: stock per
store, a store finder by postal code, the full review list with its sorts or a
star filter, UPC (`upc` is always `None`: the pages show none), Beauty Insider
prices, cart or checkout, price history (poll and store the answers). For the
same product at other Canadian retailers use the `dermstore`
(`country="ca"`), `amazon` (`country="ca"`) and `walmart` (`domain="ca"`)
namespaces; match on brand, name and size.

### 83. Canadian home improvement -- RONA store prices, exact units, stores

RONA (rona.ca, the Canadian home improvement retailer: RONA+ and RONA stores,
about 425 corporate and affiliated dealer stores per RONA inc.). Namespace
`rona`, 9 endpoints: `search`, `product`, `prices`, `category`, `categories`,
`stores`, `store`, `stock`, `deals`. Credits: `prices`, `categories`, `stores`
and `store` 1; `search` and `deals` 2 (3 with `store_id`; `search` 2 more when
RONA redirects the term); `product` 3; `stock` 3; `category` 2 (3 with
`store_id`), or 1 with `family_id` and `store_id`. `credits_used` in the
response is what was charged. Canada only, prices in CAD; `language` is `en`
(default) or `fr` on every method. Answers can take up to about a minute: the
request timeout is raised to at least 240s. RONA has no public API. Pair a
RONA item with the `home_depot` namespace and `country="ca"` for Home Depot
Canada in the same city: match the same grade and length, or the same model.
See the [RONA API page](https://scavio.dev/rona-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
rn = client.rona

# --- Find stores: by province, city or banner, or nearest a point.
near = rn.stores(latitude=43.6426, longitude=-79.3871, limit=5)["data"]
for s in near["stores"]:
    print(s["store_id"], s["name"], s["banner"], s["relationship"], s["distance_km"])

# --- The same articles at three stores (up to 60 articles per call, 1 credit).
skus = ["0971073", "0938002", "0938042", "00277649"]
for store_id in ("41460", "55130", "62860"):
    res = rn.prices(skus, store_id)["data"]
    for it in res["items"]:
        print(store_id, it["sku"], it["name"], it["price"], it["regular_price"],
              it["on_sale"], it["units"], it["aisle"])

# --- Search and deals priced at one store (store.requested says whose prices).
hits = rn.search("2x4", store_id="41460")["data"]
print(hits["total"], hits["store"], hits["items"][0]["price"])
deals = rn.deals(store_id="55130")["data"]

# --- One product: the sale end as RONA shows it, store units and aisle.
p = rn.product("00277649", store_id="55130")["data"]
print(p["price"], p["regular_price"], p["rebate"], p["sale_ends_text"], p["sale_ends"])

# --- Which stores near a store have an article.
st = rn.stock("00277649", "62860")["data"]
print(st["count"], st["in_stock_count"], [(s["name"], s["units"]) for s in st["stores"][:3]])
```

Without `store_id`, `search`, `category` and `deals` are priced at the store
RONA's site picks for the visit (`store.requested` false); with `store_id`
prices and units are that store's. RONA prices some goods per store: captured
2026-11-26, 2-in x 4-in x 8-ft SPF Select Lumber (0971073) was 4.35 CAD at
store 41460 (Quebec), 4.22 at 55130 (Ontario) and 4.19 at 62860 (Alberta),
while the DEWALT 20 V MAX Brushless Compact Drill/Driver Kit on sale
(00277649) was 118 (regular 219) at all three. `units` are exact store units;
`None` means RONA showed no count, not zero. Article numbers are strings
(leading zeros count). `product` returns `sale_ends_text` as RONA shows it
("until Dec 10th, 2026") and `sale_ends` as an ISO date only when it is
unambiguous; rating and review count only, no review text. `stores` covers
the 403 stores on RONA's store locator (RONA+ and RONA; corporate and dealer).
`stock`: RONA offers no nearby-store list for some articles (lumber), and the
list can come back empty now and then (call once more). Not available: review
text, search suggestions, postal-code store lookup (pass latitude and
longitude, or a city or province), the printed flyer, cart or checkout, price
history (poll and store the answers). Failed calls and refused inputs are not
charged; a not-found (an unknown article, category or store) is charged.

### 84. Canadian grocery -- PC Express prices by banner, deals, stores

PC Express (Loblaw's online grocery for Real Canadian Superstore, No Frills,
Loblaws, Zehrs, Fortinos, Valu-mart, Your Independent Grocer, Wholesale Club,
Provigo and Maxi; Loblaw operates 2,504 stores per its 2025 annual report).
Namespace `pcexpress`, 7 endpoints: `search`, `category`, `collection`,
`product`, `stores`, `store`, `suggestions`. The job: what each Loblaw banner
charges for the same product code at its default store on one date, with the
deal end date and the PC Optimum offer as shown. Credits: `search`,
`category`, `collection`, `stores` and `suggestions` 1; `product` 5 (1 when it
answers from the search listing, `source` "search"); `store` 5.
`credits_used` in the response is what was charged. Canada only, prices in
CAD. Answers can take up to about a minute; allow up to 2 minutes for
`product`, `store`, `stores` and `suggestions`: the request timeout is raised
to at least 240s. PC Express has no public API. Pair a national-brand item with the
`walmart` namespace and `domain="ca"` for Walmart.ca, and see the `costco`,
`instacart` and `amazon` namespaces.
See the [PC Express API page](https://scavio.dev/pcexpress-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
pcx = client.pcexpress

# --- The same product code on three banners (each banner's default store).
for banner, query, language in (("superstore", "eggs", "en"), ("nofrills", "eggs", "en"),
                                ("maxi", "oeufs", "fr")):
    res = pcx.search(query, banner=banner, language=language)["data"]
    for it in res["items"]:
        if it["code"] == "20812144001_EA":
            print(banner, res["store"]["store_id"], it["name"], it["price"], it["unit_price"])

# --- Deals with their end date and PC Optimum offer as shown.
deals = pcx.collection("deals-centre", banner="nofrills")["data"]
for it in deals["items"][:5]:
    print(it["name"], it["price"], it["was_price"], it["deal"], it["pc_optimum_points"])

# --- One product: GTIN, nutrition, comparison prices.
p = pcx.product("20812144001_EA")["data"]
print(p["source"], p["gtin"], p["price"], p["comparison_prices"], p["stock_status"])

# --- Pickup stores and one store's hours.
stores = pcx.stores(city="Winnipeg")["data"]
store = pcx.store("1517")["data"]
print(stores["matched"], store["name"], store["store_hours"][0])
```

`banner`: `superstore` (Real Canadian Superstore, default), `nofrills`,
`loblaw` (Loblaws), `zehrs`, `fortinos`, `valumart` (Valu-mart),
`independent` (Your Independent Grocer), `wholesaleclub` (Real Canadian
Wholesale Club), `provigo`, `maxi`. `language` is `en`, or `fr` on `provigo`
(French only) and `maxi` (French by default, English too). Prices are each
banner's default online store's; choosing a store is not offered (a `store_id`
on a priced method is a 400, not charged), and every answer says which store
priced it in `store` (`requested` false). The same product code is priced per
banner: captured 2026-11-26, No Name Large Size Eggs 12 Pack (20812144001_EA)
was 3.93 CAD at Real Canadian Superstore's default store 1033 and 4.17 at
Maxi's default store 8976. `deal` carries the end date PC Express shows
(`expiry_date`), no start date; `pc_optimum_points` is the PC Optimum offer as
shown; `member_only_price` is the price the site shows publicly on the item,
not a price behind a login. `product` adds GTIN, ingredients, nutrition,
comparison prices and stock status as given. `stores` lists a banner's pickup
stores (city, postal code start, province, or nearest a point); `store` gives
7 dated days of store, pharmacy, clinic and optical hours. Not available:
choosing a store, review text (rating and count only), the printed flyer,
Shoppers Drug Mart, Atlantic Superstore, City Market and T&T, cart or
checkout, PC Optimum prices behind a login, price history (poll and store the
answers). Failed calls and refused inputs are not charged; a not-found (an
unknown code, category, collection or store) is charged.

### 85. Luxury beauty -- Space NK prices in four markets, reviews, UK store availability

Space NK (spacenk.com, the London-based luxury beauty retailer, owned by Ulta
Beauty): search, category and brand listings with the price, the
struck-through price, discount and promo badges and online stock of the shade
or size shown; one product with every shade or size, EAN, promotions and
ingredients; customer reviews (no reviewer names); search-box suggestions; the
UK stores near a postcode for one product (in-store flag and Click & Collect,
not unit counts); and the gifts with purchase on the offers page. Markets uk
(GBP, default), ie (EUR), nl (EUR, Dutch copy) and au (AUD), each priced in
its own currency; the US market is not offered (Space NK's US path shows UK
prices). Brand ids are Space NK's own (from `brands`); `stores` is UK only and
takes a `product_id`; reviews are kept per master product id (starting with
M); `offers` is uk or ie. Namespace `spacenk`, 9 endpoints: `search`,
`category`, `brand`, `brands`, `product`, `reviews`, `suggestions`, `stores`,
`offers`. Credits: 1 credit each; `search`, `category` and `brand` with
`full=True` up to 5 (one more call per product filled). `credits_used` in the
response is what was charged. The request timeout is raised to at least 240s.
Space NK has no public API.
See the [Space NK API
page](https://scavio.dev/spacenk-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/spacenk-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
sn = client.spacenk
hits = sn.search("vitamin c serum", market="uk")["data"]
for it in hits["items"][:5]:
    print(it["product_id"], it["name"], it["price"], it["list_price"], it["currency"])
p = sn.product("MUK200057800", market="ie")["data"]
print(p["price"], p["currency"], p["stock_count"], len(p["variants"]))
near = sn.stores("MUK200057800", postcode="W1D 1BS")["data"]
for s in near["stores"][:3]:
    print(s["name"], s["distance_miles"], s["in_store_available"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 86. Beauty on 10 country sites -- Lookfantastic prices, variants, barcodes, voucher codes

Lookfantastic (lookfantastic.com, THG's beauty retailer with 10 country
sites): keyword or SKU search and any list page (category, brand, sale, Black
Friday) with the price, RRP, discount, offer text and filters (brand, skin
type, concern, SPF, key ingredient, formulation, price, rating, discount); one
product with every variant's own price and stock and its barcode (EAN-13 or
UPC, as given); search suggestions; the voucher-codes page with end times; the
A-Z brand directory and the category tree. `market` picks the site (gb for
lookfantastic.com with 22 currencies, de, fr, es, it, nl, pl, at, ie, eu) and
`currency` one of that site's own currencies. The search keyword is `query` in
Python and `q` on the wire (and in the TypeScript options). Namespace
`lookfantastic`, 7 endpoints: `search`, `list`, `product`, `suggestions`,
`offers`, `brands`, `categories`. Credits: 1 credit each. `credits_used` in
the response is what was charged. The request timeout is raised to at least
240s. Lookfantastic has no public API.
See the [Lookfantastic API
page](https://scavio.dev/lookfantastic-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/lookfantastic-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
lf = client.lookfantastic
hits = lf.search("glow tonic", market="gb", currency="EUR")["data"]
for it in hits["items"][:5]:
    print(it["sku"], it["name"], it["price"], it["rrp"], it["discount_percent"], it["currency"])
p = lf.product("11200055", market="de")["data"]
print(p["price"], p["barcode"], [(v["option"], v["price"]) for v in p["variants"]])
offers = lf.offers(market="gb")["data"]["offers"]
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 87. Beauty in 12 currencies -- Cult Beauty prices, variants, barcodes, voucher codes

Cult Beauty (cultbeauty.co.uk, THG's beauty retailer): keyword or SKU search
and any list page with the price, RRP, discount, offer text and filters
(brand, skin type, concern, SPF, key ingredient, formulation, range, price,
rating, discount); one product with every variant's own price and stock and
its barcode; search suggestions; the voucher-codes page with end times; the
A-Z brand directory and the category tree. `market` is gb (cultbeauty.co.uk)
or intl (cultbeauty.com), each in 12 currencies; `offers` is not available on
intl (a 400, not charged). Namespace `cultbeauty`, 7 endpoints: `search`,
`list`, `product`, `suggestions`, `offers`, `brands`, `categories`. Credits: 1
credit each. `credits_used` in the response is what was charged. The request
timeout is raised to at least 240s. Cult Beauty has no public API.
See the [Cult Beauty API
page](https://scavio.dev/cultbeauty-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/cultbeauty-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
cb = client.cultbeauty
hits = cb.search("glow tonic", market="gb")["data"]
p = cb.product(hits["items"][0]["sku"], market="intl", currency="USD")["data"]
print(p["name"], p["price"], p["rrp"], p["currency"], p["in_stock"], p["barcode"])
for v in p["variants"]:
    print(v["option"], v["price"], v["in_stock"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 88. Asian beauty -- YesStyle prices per shipping country, deals, reviews

YesStyle (yesstyle.com, the Hong Kong-based online store for Asian beauty and
fashion): keyword search, category, brand and deal lists (Black Friday, flash
sales, clearance, price drops) up to 100 a page with the price, list price,
discount and YesStyle's labels; one product with its sale end date,
ingredients and (with `include_variants`) every shade or size; reviews with
the star summary; suggestions; the brand list and the shipping countries.
YesStyle sets prices per shipping country: `country` (39 countries; 153 on
reviews and suggestions) and the country is checked on every answer. Namespace
`yesstyle`, 9 endpoints: `search`, `category`, `brand`, `brands`, `deals`,
`product`, `reviews`, `suggestions`, `markets`. Credits: `search`, `category`,
`brand`, `deals` and `product` 2 (`product` 3 with `include_variants`);
`brands`, `reviews`, `suggestions`, `markets` 1. `credits_used` in the
response is what was charged. The request timeout is raised to at least 240s.
YesStyle has no public API.
See the [YesStyle API
page](https://scavio.dev/yesstyle-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/yesstyle-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ys = client.yesstyle
hits = ys.search("snail mucin", country="us")["data"]
for it in hits["items"][:5]:
    print(it["product_id"], it["name"], it["price"], it["list_price"], it["currency"])
p = ys.product("1052684695", country="gb", include_variants=True)["data"]
print(p["price"], p["currency"], p["sale_end_date"], p["availability"])
deals = ys.deals(deal="flash_sales", country="au")["data"]
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 89. Perfume and cosmetics -- Notino on 27 storefronts, 30-day lowest price, EAN

Notino (notino.com, the Brno-based online perfume and cosmetics store with 27
country shops): keyword search, category, brand and promo lists (24 a page)
with the price, RRP where shown and stock level; one product with every
variant's price, EAN and the lowest price of the last 30 days; reviews; the
brand directory; search suggestions; and Notino's stores in the 8 markets that
have them. `market` is one of 27 storefronts, each in its own language and
currency; gb (notino.co.uk) costs 2 credits per call. Namespace `notino`, 10
endpoints: `search`, `product`, `reviews`, `category`, `brand`, `promo`,
`brands`, `suggestions`, `stores`, `store`. Credits: 1 credit each (2 on gb);
`category`, `brand` and `promo` 3 (4 on gb) for any page after the first, a
sort or a filter; a `search` Notino answers with a brand or category page read
with the page, sort or filters 3 (4 on gb); `reviews` beyond the newest 8 1 on
every storefront. `credits_used` in the response is what was charged. The
request timeout is raised to at least 240s (`reviews` 250s). Notino has no
public API.
See the [Notino API
page](https://scavio.dev/notino-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/notino-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
nt = client.notino
hits = nt.search("vitamin c serum", market="de")["data"]
for it in hits["items"][:5]:
    print(it["product_id"], it["name"], it["price"], it["currency"], it["stock_level"])
p = nt.product("https://www.notino.de/dior/sauvage-eau-de-parfum-fuer-herren/")["data"]
for v in p["variants"]:
    print(v["variant_name"], v["ean"], v["price"], v["lowest_price_30d"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 90. European beauty -- Douglas prices, was price, RRP and 30-day low on 15 storefronts

Douglas (douglas.de, the Dusseldorf-based beauty retailer): keyword search,
category, brand and deal lists (sale, Beauty / Black Friday) with the price,
the was price, the RRP and the lowest price of the last 30 days; one product
by base or variant code (optionally each variant's EAN); stores and one
store's hours; the review summary (review texts are not available);
suggestions and the brand directory. 15 storefronts in 13 countries (`market`;
it costs 2 credits). Store stock is not available; listings can be slow (the
request timeout is raised to at least 250s). Namespace `douglas`, 10
endpoints: `search`, `category`, `brand`, `deals`, `product`, `stores`,
`store`, `review_summary`, `suggestions`, `brands`. Credits: 1 credit each (2
on it; `stores` and `store` 1 on it too); `product` with `variants_ean` 1 more
per variant looked up (2 on it), up to 10. `credits_used` in the response is
what was charged. The request timeout is raised to at least 250s. Douglas has
no public API.
See the [Douglas API
page](https://scavio.dev/douglas-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/douglas-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
dg = client.douglas
hits = dg.search("mascara", market="at")["data"]
for it in hits["items"][:5]:
    print(it["base_code"], it["name"], it["price"], it["was_price"], it["lowest_price_30d"])
p = dg.product("5000005003", market="de")["data"]
print(p["price"], p["currency"], p["rrp"], p["lowest_price_30d"], p["ean"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 91. UK health and beauty -- Boots prices, offers and store availability

Boots (boots.com, the UK health and beauty retailer, and boots.ie in Ireland):
one product by link or 8-digit id with the price, the was price, the saving,
the unit price, its shades or sizes and the offers Boots names; whether the
Boots stores near a postcode or a point have it (in stock or out of stock per
store, no unit counts); stores near a postcode or a town; and one store's page
with its hours. Markets uk (GBP) and ie (EUR). Search is not available yet:
start from a product link. Namespace `boots`, 4 endpoints: `product`,
`store_stock`, `stores`, `store`. Credits: 1 credit each; 2 when the answer
comes on a second attempt (3 for two-step lookups). `credits_used` in the
response is what was charged. The request timeout is raised to at least 240s.
Boots has no public API.
See the [Boots API
page](https://scavio.dev/boots-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/boots-product?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
bt = client.boots
p = bt.product("https://www.boots.com/no7-protect-and-perfect-intense-advanced-serum-30ml-10288490")
p = p["data"]
print(p["price"], p["was_price"], p["saving"], p["unit_price_text"], p["catentry_id"])
st = bt.store_stock(p["product_id"], p["catentry_id"], postcode="NG2 3AA")["data"]
for s in st["stores"][:5]:
    print(s["name"], s["distance_miles"], s["availability"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 92. Auto parts by vehicle -- RockAuto prices for every brand and tier

RockAuto (rockauto.com, the online auto parts catalog): the vehicle chain
(make, year, model, engine with its `carcode`), a vehicle's part categories
and the parts of one part type with every brand's price, tier, core charge and
pack options; part-number search (OE and interchange numbers too); a brand's
parts; one part's detail; suggestions and a free-text resolver; tools; and
RockAuto's promotions. The US catalog, priced in 15 display currencies
(`currency`), with `language` en, es, fr or de (part detail is English only).
Take `carcode` from the vehicle chain. Namespace `rockauto`, 11 endpoints:
`vehicles`, `categories`, `parts`, `search`, `brand`, `brands`, `part`,
`suggestions`, `resolve`, `tools`, `promotions`. Credits: 1 credit each.
`credits_used` in the response is what was charged. The request timeout is
raised to at least 240s. RockAuto has no public API.
See the [RockAuto API
page](https://scavio.dev/rockauto-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/rockauto-vehicles?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ra = client.rockauto
engines = ra.vehicles(make="HONDA", year=2010, model="ACCORD")["data"]["engines"]
car = engines[0]  # make, year, model, engine and carcode
parts = ra.parts(car["make"], car["year"], car["model"], car["engine"], car["carcode"],
                 "Brake & Wheel Hub", "1684", currency="CAD")["data"]
for it in parts["items"][:5]:
    print(it["brand"], it["part_number"], it["tier"], it["price"], it["currency"])
hits = ra.search("BP1084")["data"]
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 93. Car listings and dealers -- Cars.com listings, dealer reviews, model reviews

Cars.com (cars.com, the US car marketplace): new, used and certified listings
around a ZIP with the price, mileage, Cars.com's deal labels and the seller;
one listing; a dealer, its inventory and its reviews; model reviews by make,
model and year; dealers near a ZIP; and the research pages. Reviews come
without reviewer names. US only, prices in USD. Namespace `carscom`, 8
endpoints: `search`, `listing`, `dealer`, `dealer_inventory`,
`dealer_reviews`, `model_reviews`, `dealers`, `research`. Credits: 1 credit
each. `credits_used` in the response is what was charged. The request timeout
is raised to at least 240s. Cars.com has no public API for reading listings.
See the [Cars.com API
page](https://scavio.dev/carscom-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/carscom-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
cc = client.carscom
res = cc.search("10001", make="Toyota", model="RAV4", stock_type="used")["data"]
for it in res["items"][:5]:
    print(it["listing_id"], it["title"], it["price"], it["mileage"], it["seller"]["city"])
rev = cc.dealer_reviews(dealer_id="97701")["data"]
print(rev["rating"], rev["total"], [r["rating"] for r in rev["reviews"]])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 94. Car listings -- Autotrader listings, KBB fair price range, price history

Autotrader (autotrader.com, the US car marketplace): listings around a ZIP
with the price, mileage and deal label, filtered by make, model, trim, year,
price, mileage, body style, drivetrain, colors, fuel, history and more; one
listing with features, warranties, the Kelley Blue Book fair price range as
given and price history; dealers near a ZIP; one dealer; and a make's models.
Private sellers come as city and state only. US only, prices in USD; 2 credits
per call. Namespace `autotrader`, 5 endpoints: `search`, `listing`, `dealers`,
`dealer`, `makes`. Credits: 2 credits each. `credits_used` in the response is
what was charged. The request timeout is raised to at least 240s. Autotrader
has no public API.
See the [Autotrader API
page](https://scavio.dev/autotrader-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/autotrader-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
at = client.autotrader
res = at.search("90012", make="Honda", model="Civic")["data"]
for it in res["listings"][:5]:
    print(it["listing_id"], it["title"], it["price"], it["mileage"], it["listing_type"])
car = at.listing(res["listings"][0]["listing_id"], zip="90012")["data"]
print(car["deal_label"], car["deal_basis"], car["price_history"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 95. Car deals -- CarGurus expected price, deal rating and price trends

CarGurus (cargurus.com, the car marketplace in the US, Canada and the UK):
listings around a ZIP or postcode with the price, CarGurus' expected price and
deal rating (the search carries them; there is no listing-detail endpoint); a
dealer's inventory; dealers near a ZIP; price trends for the market, a make or
a model; model-year research pages; expert reviews; makes and models. `market`
is us, us-es, ca, ca-fr or uk. Namespace `cargurus`, 8 endpoints: `search`,
`dealer`, `dealers`, `price_trends`, `research`, `expert_reviews`, `makes`,
`models`. Credits: 1 credit each. `credits_used` in the response is what was
charged. The request timeout is raised to at least 240s. CarGurus has no
public API for reading listings.
See the [CarGurus API
page](https://scavio.dev/cargurus-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/cargurus-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
cg = client.cargurus
res = cg.search("10001", make="Toyota", model="RAV4", sort="best_deal")["data"]
for it in res["listings"][:5]:
    print(it["title"], it["price"], it["expected_price"], it["deal_rating"])
trends = cg.price_trends(make="Toyota", model="RAV4")["data"]
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 96. Used cars -- CarMax no-haggle prices, stores, car value from recent offers

CarMax (carmax.com, the US used-car retailer): inventory near a ZIP with
CarMax's no-haggle price, price drops and shipping fee; one car and its
photos; the 263 stores, one store and a store's inventory; owner reviews and
their summary; suggestions, makes and models; and the car value page (recent
CarMax offers for a model year as shown, not an appraisal of any one car). US
only, prices in USD. Namespace `carmax`, 12 endpoints: `search`, `listing`,
`photos`, `stores`, `store`, `store_inventory`, `reviews`, `review_summary`,
`suggestions`, `makes`, `models`, `car_value`. Credits: 1 credit each.
`credits_used` in the response is what was charged. The request timeout is
raised to at least 240s. CarMax has no public API.
See the [CarMax API
page](https://scavio.dev/carmax-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/carmax-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
cm = client.carmax
res = cm.search("75201", make="Ford", model="F-150", price_max=30000)["data"]
for car in res["cars"][:5]:
    print(car["stock_number"], car["year"], car["model"], car["price"], car["mileage"])
value = cm.car_value("Ford", "F-150", 2019)["data"]
print(value["aggregate"], value["count"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 97. Used cars online -- Carvana prices, KBB values, shipping costs, model guides

Carvana (carvana.com, the US online used-car retailer): used-car listings by
make and model (24 a page) with the price, the KBB value, shipping cost and
Carvana's labels; one vehicle with its inspection, imperfections and
highlights (no VIN); a model-year guide with owner reviews (no names); a
model's trim guide; a make's lineup and every make in stock. US only, prices
in USD. There is no ZIP targeting: `city` takes one of Carvana's own city
pages (e.g. new-york-ny). Namespace `carvana`, 6 endpoints: `search`,
`vehicle`, `model_guide`, `trims`, `make`, `makes`. Credits: 1 credit each.
`credits_used` in the response is what was charged. The request timeout is
raised to at least 240s. Carvana has no public API.
See the [Carvana API
page](https://scavio.dev/carvana-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/carvana-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
cv = client.carvana
res = cv.search(make="Toyota", model="RAV4", city="new-york-ny")["data"]
for it in res["items"][:5]:
    print(it["vehicle_id"], it["year"], it["trim"], it["price"], it["kbb_value"], it["shipping_cost"])
car = cv.vehicle(res["items"][0]["vehicle_id"])["data"]
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 98. Collector-car auctions -- Bring a Trailer results and price history

Bring a Trailer (bringatrailer.com, the online collector-car auction site):
completed auction results by keyword, make, model or location (up to 60 a
page, through the first 10,000 results of a query) with the sale price or high
bid; the price history of a model or make in one call with sell-through rate
and per-currency stats; one listing with its bids and comments (no usernames);
live auctions; make, model and location pages; and suggestions. Each lot's
amount is in its own currency, as given. Namespace `bringatrailer`, 8
endpoints: `results`, `price_history`, `listing`, `live`, `make`, `model`,
`location`, `suggestions`. Credits: 1 credit each. `credits_used` in the
response is what was charged. The request timeout is raised to at least 240s.
Bring a Trailer has no public API.
See the [Bring a Trailer API
page](https://scavio.dev/bringatrailer-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/bringatrailer-results?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
bat = client.bringatrailer
hist = bat.price_history(model_id=1833018)["data"]
print(hist["total"], hist["sold_count"], hist["sell_through_rate"], hist["stats_by_currency"])
res = bat.results(query="e30 m3", status="sold")["data"]
for lot in res["lots"][:5]:
    print(lot["title"], lot["amount"], lot["currency"], lot["ended_at"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 99. US rentals -- Rent.com and Apartment Guide rents, deals and city rent trends

Rent.com (rent.com) and Apartment Guide (apartmentguide.com), the US rental
listing sites run by Redfin: rental search by city and state, ZIP or
neighborhood with the rent range per bed count, deals, price drops and the
site's average rents; one rental with floor plans, fees, pet policies, office
hours, schools and walk scores; one building's unit listings; a city's rent
trends by bed count with year-on-year change and the rent spread; search-box
suggestions; and a state's cities. `site` is rent (default) or apartmentguide
(the same rentals). Rents are monthly, in USD. No agent or landlord personal
data is returned. Namespace `rentcom`, 6 endpoints: `search`, `listing`,
`building`, `rent_trends`, `suggestions`, `cities`. Credits: 1 credit each.
`credits_used` in the response is what was charged. The request timeout is
raised to at least 240s.
See the [Rent.com API
page](https://scavio.dev/rentcom-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/rentcom-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
rc = client.rentcom
res = rc.search("Austin", state="TX", beds=2, price_max=3000)["data"]
print(res["total"], res["average_rent"]["two_bedroom"])
for it in res["listings"][:5]:
    print(it["id"], it["name"], it["price_text"], it["bed_text"], it["deals_text"])
trends = rc.rent_trends("Austin", "TX")["data"]
print(trends["current"]["one_bedroom"]["average_rent"], trends["listing_count"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 100. Neighborhoods and homes -- Trulia local survey, market snapshot, listings

Trulia (trulia.com, Zillow Group's home and neighborhood site): a neighborhood
page with Trulia's local survey (what locals say, safety statements with the
share of residents who agree), resident review counts by topic, amenities,
schools and a market snapshot; homes for sale, for rent or recently sold by
ZIP, city or neighborhood (40 a page, 7 sorts); one home by zpid or one rental
building; one school; and place suggestions. US only, prices in USD;
`language` es on rental searches, buildings and neighborhoods. Brokerage
company names only: no agent names or reviewer names. Namespace `trulia`, 5
endpoints: `neighborhood`, `search`, `property`, `school`, `suggestions`.
Credits: 1 credit each. `credits_used` in the response is what was charged.
The request timeout is raised to at least 240s.
See the [Trulia API
page](https://scavio.dev/trulia-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/trulia-neighborhood?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
tr = client.trulia
hood = tr.neighborhood("85381")["data"]
for s in hood["what_locals_say"]["statements"][:5]:
    print(s["statement"], s["percent"])
print(hood["market"]["snapshot"]["avg_sale_price"]["display"], hood["reviews"]["total"])
homes = tr.search("Austin, TX", beds_min=3, price_max=600000)["data"]
for h in homes["listings"][:5]:
    print(h["zpid"], h["address"], h["price"], h["beds"], h["baths"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 101. New York City real estate -- StreetEasy listings, buildings and market data

StreetEasy (streeteasy.com, Zillow Group's New York City real estate site):
sales, rentals and past sales in an NYC or North NJ area with the price, net
effective rent and months free, beds, baths and the building type; one listing
in full with its price history, monthly charges and open houses (by link, or
by id with `listing_type`); one building and an area's building directory; and
StreetEasy's published monthly market data for NYC (price and rental indexes,
median asking rent, inventory, share of price cuts). Brokerage names only: no
agent personal data. Namespace `streeteasy`, 5 endpoints: `search`, `listing`,
`building`, `buildings`, `market`. Credits: 1 credit each. `credits_used` in
the response is what was charged. The request timeout is raised to at least
240s.
See the [StreetEasy API
page](https://scavio.dev/streeteasy-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/streeteasy-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
se = client.streeteasy
res = se.search("Brooklyn", mode="rent", price_max=4000)["data"]
for it in res["listings"][:5]:
    print(it["id"], it["address"], it["unit"], it["price"], it["beds"], it["net_effective_rent"])
idx = se.market(type="rentals", metric="rental_index")["data"]
for a in idx["areas"]:
    print(a["area"], a["latest"]["month"], a["latest"]["value"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 102. Rentals in the US and Canada -- RentCafe rents, specials, reviews, rent trends

RentCafe (rentcafe.com, Yardi's US and Canada rental listing site): rental
search by location, city or ZIP with the rent range, rating, review count and
rent specials (25 a page; one of beds, rent specials, short-term, furnished,
utilities included or an amenity per search, plus price and pet-friendly); one
listing in full; every unit of a floor plan; resident reviews with RentCafe's
own summary (no names); suggestions; and a US city's rent trends. `market` us
or ca (USD or CAD), `language` en or fr. Namespace `rentcafe`, 6 endpoints:
`search`, `property`, `floorplan_units`, `reviews`, `suggestions`,
`rent_trends`. Credits: 1 credit each. `credits_used` in the response is what
was charged. The request timeout is raised to at least 240s.
See the [RentCafe API
page](https://scavio.dev/rentcafe-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/rentcafe-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
rcf = client.rentcafe
res = rcf.search("austin-tx", price_max=2000)["data"]
for it in res["listings"][:5]:
    print(it["id"], it["name"], it["rent_min"], it["rent_max"], it["rating"], it["rent_specials"])
trends = rcf.rent_trends("Austin", "TX")["data"]
print(trends["average_rent"], trends["yoy_change_pct"], trends["last_updated"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 103. Vacation rentals -- Vrbo nightly prices and stay totals for your dates

Vrbo (vrbo.com, Expedia Group's vacation rental site): vacation rentals for a
place or region id and dates with the nightly price, the stay total, deals,
rating and review count as Vrbo shows them, sorted and filtered by property
type, amenity, house rule, location type, Premier Host and bedrooms (the first
50 results; `partial` flags a 3-result answer); one property in full with
amenities, house rules and the site's default stay price (fetched without
dates); and destination suggestions. 20 market-languages (`market`). No host
names, reviews or calendar. Namespace `vrbo`, 3 endpoints: `search`,
`property`, `suggestions`. Credits: billed on actual cost: `search` 2 credits
per attempt, 2 to 8 (typically 2 to 6); `property` and `suggestions` 2.
`credits_used` in the response is what was charged. The request timeout is
raised to at least 250s.
See the [Vrbo API
page](https://scavio.dev/vrbo-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/vrbo-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
vr = client.vrbo
res = vr.search("2027-01-15", "2027-01-18", destination="Destin, Florida", adults=2)["data"]
print(res["matched_total"], res["count"], res["partial"])
for p in res["properties"][:5]:
    print(p["property_id"], p["price"]["nightly"], p["price"]["total"], p["rating"]["score"])
home = vr.property("1046285")["data"]
print(home["property_type"], home["space"]["bedrooms"], home["default_price"]["price_display"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 104. Car prices -- TrueCar listings, price rating, dealer fees, model overviews

TrueCar (truecar.com, the US car-buying marketplace): new and used dealer
inventory around a ZIP with the price, MSRP, TrueCar's price rating and the
dealer, plus national price and trim stats; one listing by VIN or link with
the price summary and dealer fees (the VIN is input only, never returned, so a
search result cannot feed `listing`); a model overview with trims and starting
prices; owner reviews; a dealer and its inventory; suggestions, makes and
models. US only, prices in USD. Namespace `truecar`, 9 endpoints: `search`,
`listing`, `model`, `reviews`, `dealer`, `dealer_inventory`, `suggestions`,
`makes`, `models`. Credits: 1 credit each. `credits_used` in the response is
what was charged. The request timeout is raised to at least 240s. TrueCar has
no public API.
See the [TrueCar API
page](https://scavio.dev/truecar-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/truecar-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
tc = client.truecar
res = tc.search("10001", make="Toyota", model="RAV4", condition="used")["data"]
for it in res["items"][:5]:
    print(it["year"], it["trim"], it["price"], it["price_rating"], it["mileage"], it["dealer"]["name"])
print(res["national"]["price"])
model = tc.model("Toyota", "RAV4")["data"]
for t in model["trims"]:
    print(t["trim"], t["starting_msrp"], t["starting_market_average"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 105. Car research -- Edmunds deal rating, suggested price per trim, appraisal values

Edmunds (edmunds.com, the US car research and shopping site): new, used and
certified listings around a city and state with the price, Edmunds' deal
rating (local and national) and estimated days to sell; one listing (VIN with
make, model and year, input only); owner reviews of a model year; a dealer
page; a model year's research page; MSRP, invoice and Edmunds Suggested Price
per trim; used-car appraisal values per style and condition; and a make's
models. The suggested price and appraisal name the place Edmunds priced for.
US only, prices in USD; 2 credits per call. Namespace `edmunds`, 8 endpoints:
`search`, `listing`, `reviews`, `dealer`, `model`, `price`, `appraisal`,
`makes`. Credits: 2 credits each. `credits_used` in the response is what was
charged. The request timeout is raised to at least 250s. Edmunds' own API is
for partners and dealers only.
See the [Edmunds API
page](https://scavio.dev/edmunds-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/edmunds-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ed = client.edmunds
res = ed.search("New York", "NY", make="Toyota", model="RAV4")["data"]
for it in res["items"][:5]:
    print(it["year"], it["trim"], it["price"], it["mileage"], it["deal_rating"]["local"]["rating"])
price = ed.price("Toyota", "RAV4", 2025)["data"]
print(price["suggested_price_near"]["text"])
for t in price["trims"]:
    print(t["trim"], t["msrp"], t["invoice"], t["edmunds_suggested"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 106. Car values -- Kelley Blue Book values at a ZIP, listings, owner reviews

Kelley Blue Book (kbb.com, Cox Automotive's car value and research site): a
car's KBB values by make, model, year and trim for buy_used, buy_new or
trade_in_sell (every price type the page gives, 17 for a used car: Fair
Purchase Price, private party, trade-in and auction values per condition),
optionally at a ZIP (not for buy_new); a model year page with its trims; cars
for sale near a ZIP with KBB's fair purchase price; one listing; owner
reviews; dealers near a ZIP and one dealer; and the make and model directory.
US only, prices in USD. Namespace `kbb`, 8 endpoints: `car_value`, `model`,
`search`, `listing`, `reviews`, `dealers`, `dealer`, `makes_models`. Credits:
1 credit each; `car_value` with a `zip` 2 (6 when a second way of reading the
page is needed); `reviews` beyond page 1, with a sort other than recent or a
star filter up to 5. `credits_used` in the response is what was charged. The
request timeout is raised to at least 250s. KBB's own data feed is a business
contract, not a self-serve API.
See the [Kelley Blue Book API
page](https://scavio.dev/kbb-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/kbb-car-value?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
kbb = client.kbb
val = kbb.car_value("Toyota", "rav4", 2021, "le-sport-utility-4d", mileage=40000, zip="10001")
val = val["data"]
print(val["location"]["valid_text"], val["headline"]["fair_purchase_price"]["value"])
for p in val["prices"][:5]:
    print(p["type"], p["value"], p["range_low"], p["range_high"])
cars = kbb.search("10001", make="Toyota", model="RAV4")["data"]
for c in cars["listings"][:5]:
    print(c["title"], c["price"], c["deal_label"], c["kbb_fair_purchase_price"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 107. US homes -- Movoto listings, sold prices and market trends by city or ZIP

Movoto (movoto.com, the US home search site owned by Lower): homes for sale,
sold or for rent by city and state, ZIP, county, neighborhood or school zone
(50 a page, with Movoto's market summary, snapshot and top ZIP codes and
neighborhoods); one home in full with its features, price history and schools;
a city's or ZIP code's market trends (median list price, price per square
foot, days on market, inventory, by home type); search-box suggestions; and
one school page. US only, prices in USD. No listing-agent names or contact
details are returned; brokerage company names are. Namespace `movoto`, 5
endpoints: `search`, `property`, `market_trends`, `suggestions`, `school`.
Credits: 1 credit each. `credits_used` in the response is what was charged.
The request timeout is raised to at least 240s.
See the [Movoto API
page](https://scavio.dev/movoto-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/movoto-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
mv = client.movoto
res = mv.search("Austin", state="TX")["data"]
print(res["total"], res["pages"])
for home in res["listings"][:5]:
    print(home["address"]["full"], home["price"], home["beds"], home["baths"], home["sqft"])
trends = mv.market_trends("Los Angeles", state="CA")["data"]
print(trends["summary"])
for card in trends["stat_cards"]:
    print(card["title"], card["value"], card["change"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 108. US rentals -- HotPads rents, rent history and move-in costs and fees

HotPads (hotpads.com, Zillow Group's rental search site): rentals in an area
(apartments, houses, rooms, by-owner and more) grouped by building with the
rent range, beds, baths, square feet and special offers, filtered and sorted;
one listing or building in full with floor plans, office hours, amenities and
pet policies; a listing's rent history; its move-in and monthly costs and
fees; and area suggestions. US only, rents in USD. No landlord names or phone
numbers are returned. Namespace `hotpads`, 5 endpoints: `search`, `listing`,
`price_history`, `fees`, `suggestions`. Credits: 1 credit each. `credits_used`
in the response is what was charged. The request timeout is raised to at least
240s.
See the [HotPads API
page](https://scavio.dev/hotpads-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/hotpads-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
hp = client.hotpads
res = hp.search("brooklyn-new-york-ny", beds=1, sort="price_low")["data"]
print(res["title"], res["total_units"], res["min_price"])
for building in res["buildings"][:5]:
    for it in building["listings"]:
        print(it["title"], it["price_min"], it["price_max"], it["address"]["street"])
fees = hp.fees("24ga0pwypzg8y")["data"]
print(fees["base_rent"]["min"], fees["monthly_total"]["min"], fees["move_in_total"]["min"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 109. US rentals -- Apartment List rents, rent specials and the rent report

Apartment List (apartmentlist.com, the US rental search site): rentals in a
city, neighborhood or ZIP code with the rent range and rent per bed count,
units available, the soonest move-in date and rent specials (20 a page,
filtered and sorted); one listing with every floor plan and unit price;
Apartment List's published rent report for a city (median rents, month and
year growth, the metro table); a place's market summary; review summaries for
a city's listings; and place suggestions. US only, rents in USD. Namespace
`apartmentlist`, 6 endpoints: `suggestions`, `search`, `listing`,
`rent_report`, `market_summary`, `review_summaries`. Credits: 1 credit each.
`credits_used` in the response is what was charged. The request timeout is
raised to at least 240s.
See the [Apartment List API
page](https://scavio.dev/apartmentlist-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/apartmentlist-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
al = client.apartmentlist
res = al.search(city="Austin", state="TX")["data"]
print(res["total_listings"], res["total_units"], res["pages"])
for it in res["listings"][:5]:
    print(it["name"], it["price_min"], it["price_max"], it["units_available"], it["has_rent_special"])
report = al.rent_report(city="Chicago", state="IL")["data"]
glance = report["at_a_glance"]
print(glance["median_rent_1br"], glance["median_rent_2br"], glance["rent_growth_year"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 110. Homes for sale and rent -- Compass listings, pricing and price history

Compass (compass.com, the US real estate brokerage): homes for sale, for rent
or sold in an area with the price, beds, baths, square feet, status and open
houses, filtered and sorted; one listing in full with pricing (monthly
charges, financing terms), dates, price history, key details, schools and the
building; and place suggestions. US, prices in USD; 2 credits per call.
Brokerage names only, never agent names. Namespace `compass`, 3 endpoints:
`search`, `listing`, `suggestions`. Credits: 2 credits each. `credits_used` in
the response is what was charged. The request timeout is raised to at least
240s.
See the [Compass API
page](https://scavio.dev/compass-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/compass-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
cp = client.compass
res = cp.search("manhattan-ny", mode="for_sale", beds_min=2, price_max=2000000)["data"]
print(res["total"], res["reachable"], res["pages"])
for it in res["listings"][:5]:
    print(it["address"], it["price_text"], it["beds"], it["baths"], it["status"])
home = cp.listing(res["listings"][0]["url"])["data"]
print(home["pricing"]["price"], home["pricing"]["monthly_charges"], home["days_on_market"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 111. Affordable housing -- Section 8 rentals, waiting lists, housing authorities

AffordableHousing.com (affordablehousing.com, the US affordable and Section 8
rental site): rentals in a state, city, county or ZIP code with the rent
range, beds, baths, Section 8 acceptance and income restrictions, filtered by
price, pets, utilities, age and accessibility; one listing in full; place
suggestions; open and opening-soon Section 8 and public housing waiting lists;
one housing authority (public housing agency) with its waitlist status; and a
state's housing authorities. US only, rents in USD. The agency's public phone
number is returned, never a landlord's contact details. Namespace
`affordablehousing`, 6 endpoints: `search`, `listing`, `suggestions`,
`waiting_lists`, `housing_authority`, `housing_authorities`. Credits: `search`
and `suggestions` 2 credits, the other endpoints 1. `credits_used` in the
response is what was charged. The request timeout is raised to at least 240s.
See the [AffordableHousing.com API
page](https://scavio.dev/affordablehousing-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/affordablehousing-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ah = client.affordablehousing
res = ah.search("TX", city="Houston", sort="price_asc")["data"]
print(res["total"], res["pages"])
for it in res["listings"][:5]:
    print(it["title"], it["rent_min"], it["rent_max"], it["beds_min"], it["section8_accepted"])
pha = ah.housing_authorities("CA")["data"]
for agency in pha["agencies"][:5]:
    print(agency["name"], agency["waitlist_status"], agency["jurisdiction"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 112. New homes -- Lennar homesites, plans, communities, promotions and payments

Lennar (lennar.com, the US homebuilder): new homes, homesites, plans and
communities in a market, state, city, point or map box with the price, was
price, beds, baths and square feet, filtered by home type, availability,
features and schools; one community with its plans, homesites, HOA fee and tax
rate; one plan; one homesite; a master-planned community; every market and one
market's cities and filter codes; suggestions; a link resolved to its record;
a market's current promotions; and a monthly payment estimate for a homesite.
US only, prices in USD. For new-home price tracking, incentive monitoring and
market comparisons. Namespace `lennar`, 11 endpoints: `search`, `community`,
`plan`, `home`, `master_planned`, `markets`, `market`, `suggestions`,
`resolve`, `promotions`, `payment`. Credits: 1 credit each. `credits_used` in
the response is what was charged. The request timeout is raised to at least
240s.
See the [Lennar API
page](https://scavio.dev/lennar-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/lennar-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ln = client.lennar
res = ln.search("DAL", sort="price_asc")["data"]
print(res["total"], res["count"])
for home in res["homes"][:5]:
    print(home["address"], home["price"], home["was_price"], home["beds"], home["sqft"])
com = ln.community("22704")["data"]
print(com["name"], com["base_price"], com["hoa_fee"], com["tax_rate_percent"])
for plan in com["plans"][:3]:
    print(plan["name"], plan["starting_price"], plan["available_homesites"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 113. Self storage -- Extra Space Storage unit prices and city storage prices

Extra Space Storage (extraspace.com, the US self-storage REIT): self-storage
facilities near a ZIP code, city, place or point (up to 120, nearest first)
with the starting price by unit size, promotions, rating and features,
filtered by climate control, drive-up, indoor, vehicle storage, 24-hour access
and unit size; one facility with every unit and its price; a facility's
reviews (no reviewer names); a city's published storage prices by unit size;
and Extra Space's locations by state. US only, prices in USD. Namespace
`extraspace`, 5 endpoints: `search`, `facility`, `reviews`, `city_prices`,
`locations`. Credits: 1 credit each. `credits_used` in the response is what
was charged. The request timeout is raised to at least 240s.
See the [Extra Space Storage API
page](https://scavio.dev/extraspace-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/extraspace-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
es = client.extraspace
res = es.search("90012")["data"]
print(res["total"], res["count"])
for f in res["facilities"][:5]:
    print(f["name"], f["distance_mi"], f["starting_at"]["small"], f["starting_at"]["large"])
city = es.city_prices("Dallas", "TX")["data"]
for row in city["price_stats"][1:5]:
    print(row["category"], row["store_count"], row["lowest"], row["average"], row["highest"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 114. Self storage -- Public Storage unit prices in the US and Canada

Public Storage (publicstorage.com, the US self-storage operator, also in
Canada): self-storage facilities near a place with the starting price,
distance, hours and features, filtered by climate control, drive-up, 24/7
access, business, vehicle, RV and boat storage and unit size; one facility
with every unit's online price, in-store rent, promotion and move-in cost; and
a US facility's reviews (no reviewer names). `market` us or ca (USD or CAD),
`language` en or fr in Canada. Namespace `publicstorage`, 3 endpoints:
`search`, `facility`, `reviews`. Credits: 1 credit each. `credits_used` in the
response is what was charged. The request timeout is raised to at least 240s.
See the [Public Storage API
page](https://scavio.dev/publicstorage-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/publicstorage-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ps = client.publicstorage
res = ps.search("75201", sort="price_low")["data"]
for f in res["facilities"][:5]:
    print(f["name"], f["distance"], f["starting_from"], f["currency"])
fac = ps.facility("2044")["data"]
for unit in fac["units"][:5]:
    print(unit["name"], unit["online_price"], unit["in_store_rent"], unit["move_in_cost"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 115. Estate sales -- EstateSales.net sales near a ZIP, companies and items

EstateSales.net (estatesales.net, the US estate sale directory): estate sales,
auctions and moving sales near a ZIP code or city with the dates, sale type,
picture count and the company running it; one sale in full with every date,
terms, description and pictures; a metro's estate sale companies and one
company's profile and sales; keyword search over sales and marketplace items;
and one marketplace item with its price, bids and shipping. US only, prices in
USD. A private sale gives its city, state and ZIP only; a company's contact
details are public business data. Namespace `estatesales`, 6 endpoints:
`sales`, `sale`, `companies`, `company`, `search`, `item`. Credits: 1 credit
each. `credits_used` in the response is what was charged. The request timeout
is raised to at least 240s.
See the [EstateSales.net API
page](https://scavio.dev/estatesales-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/estatesales-sales?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ess = client.estatesales
res = ess.sales("75201")["data"]
print(res["total_count"], res["count"])
for sale in res["sales"][:5]:
    print(sale["name"], sale["type_name"], sale["city"], sale["starts_at_local"], sale["picture_count"])
sale = ess.sale("5114622")["data"]
print(sale["name"], sale["location"]["city"], sale["picture_count"])
for day in sale["dates"]:
    print(day["starts_at_local"], day["ends_at_local"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 116. Books -- Goodreads ratings, reviews, authors, series, lists and quotes

Goodreads (goodreads.com, Amazon's book community): book, author, quote and
list search; one book with its rating, rating distribution, genres, series,
editions and awards; reader reviews with Goodreads' own sort and star,
language and edition filters (no reviewer names); suggestions; an author and
their books; a series; a work's editions; a Listopia list, a book's lists and
list search; quotes; a genre page; and new releases by genre or month. One
global English site. Namespace `goodreads`, 14 endpoints: `search`, `book`,
`reviews`, `suggestions`, `author`, `author_books`, `series`, `editions`,
`list`, `book_lists`, `list_search`, `quotes`, `genre`, `new_releases`.
Credits: 1 credit each. `credits_used` in the response is what was charged.
The request timeout is raised to at least 240s. Goodreads retired its official
API (no new developer keys since 2020).
See the [Goodreads API
page](https://scavio.dev/goodreads-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/goodreads-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
gr = client.goodreads
res = gr.search("dune")["data"]
for b in res["results"][:5]:
    print(b["book_id"], b["title"], b["rating"], b["ratings_count"], b["published"])
book = gr.book("44767458")["data"]
print(book["title"], book["rating"], book["ratings_count"], book["reviews_count"])
print([g["name"] for g in book["genres"][:3]])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 117. Hotels -- Expedia prices for your dates and price calendars in 51 markets

Expedia (expedia.com, Expedia Group's travel booking site): hotels and stays
for a place or region id and dates with the nightly price, the stay total, the
was price, rating and review count, sorted and filtered by star rating,
amenity and guest rating (the top results of Expedia's first page; `partial`
flags a 3-result answer); one property in full with amenities, fees, policies
and Expedia's own summary lines (fetched without dates); a property's price
calendar for every day Expedia shows; and destination suggestions. 51
market-languages (`market`), each in its own language and currency. No
reviews, dated room rates or flights. Namespace `expedia`, 4 endpoints:
`search`, `property`, `price_calendar`, `suggestions`. Credits: billed on
actual cost: 2 credits per call (1 on some New Zealand, Korea and Indonesia
pages). `credits_used` in the response is what was charged. The request
timeout is raised to at least 250s.
See the [Expedia API
page](https://scavio.dev/expedia-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/expedia-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ex = client.expedia
res = ex.search("2027-01-25", "2027-01-28", destination="Las Vegas, NV", adults=2)["data"]
print(res["destination_name"], res["matched_total"], res["count"], res["partial"])
for p in res["properties"]:
    print(p["property_id"], p["name"], p["price"]["nightly"], p["price"]["total"], p["rating"]["score"])
hotel = ex.property("17117062")["data"]
print(hotel["name"], hotel["stars"], hotel["rating"]["score"], hotel["fees"][:2])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 118. Sporting goods -- Academy Sports + Outdoors prices, deals and units per store

Academy Sports + Outdoors (academy.com, the US sporting goods retailer):
keyword search, category and deal listings (Hot Deals, Clearance, Black
Friday, the Flash Sale) with the price, was price, saving and Academy's deal
tags, sorted and filtered by any facet; one product in full with every
variant; the exact units one store holds for pickup per variant; stores near a
ZIP or a point and store details with hours; the category tree; and search
suggestions. US only, prices in USD and national (the same at every store).
Product types are described as Academy lists them. Namespace `academy`, 9
endpoints: `search`, `product`, `store_availability`, `stores`, `store`,
`category`, `categories`, `deals`, `suggestions`. Credits: 1 credit each.
`credits_used` in the response is what was charged. The request timeout is
raised to at least 240s.
See the [Academy Sports + Outdoors API
page](https://scavio.dev/academy-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/academy-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ac = client.academy
res = ac.search("yeti tumbler")["data"]
print(res["total"], res["total_pages"])
for it in res["items"][:5]:
    print(it["name"], it["price"], it["was_price"], it["percent_off"])
stock = ac.store_availability("111805768", "19", "TX")["data"]
print(stock["in_store_units_total"], stock["variants_in_stock_at_store"])
for v in stock["variants"][:5]:
    print(v["sku_id"], v["store_status"], v["in_store_units"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 119. Body care and candles -- Bath & Body Works prices, offers and store pickup

Bath & Body Works (bathandbodyworks.com, the US body care and home fragrance
retailer, and bathandbodyworks.ca): keyword search and category listings (48
results, as the site shows them) with the price, list price, promotions,
fragrance and size; the category tree; one product in full; a product's
promotions with their start and end times; the current offers; whether one
store takes a pickup order for a product and the most it lets you reserve; the
store directory and one store; and a product's rating with its newest reviews.
Country us or ca, prices in USD or CAD. Namespace `bathandbodyworks`, 10
endpoints: `search`, `category`, `categories`, `product`, `promotions`,
`offers`, `store_availability`, `store`, `stores`, `reviews_summary`. Credits:
1 credit each. `credits_used` in the response is what was charged. The request
timeout is raised to at least 240s.
See the [Bath & Body Works API
page](https://scavio.dev/bathandbodyworks-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/bathandbodyworks-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
bbw = client.bathandbodyworks
res = bbw.search("candle", sort="top_rated")["data"]
print(res["total"], res["count"], res["currency"])
for it in res["products"][:5]:
    print(it["name"], it["size"], it["price"], [p["callout"] for p in it["promotions"]])
pickup = bbw.store_availability("BBW00010", product_id="028029548")["data"]
print(pickup["store"]["name"], pickup["store_orderable"], pickup["pickup_purchase_limit"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 120. Apparel -- Gap, Old Navy, Banana Republic and Athleta prices and store stock

Gap Inc. (gap.com): one API for Gap, Old Navy, Banana Republic, Athleta, Gap
Factory and Banana Republic Factory (brand). Keyword search and category
listings with the regular price, the price shown and whether it is a promotion
or a markdown; the category tree; one product with every color and size;
prices for up to 100 colors in one call; stores near a ZIP, a postal code or a
point and one store with hours; the in, low or out pickup stock of sizes at up
to 10 stores; search suggestions, trending searches and the deal pages.
Country us or ca (English or French), prices in USD or CAD. A checkout code is
never applied to a price. Namespace `gap`, 11 endpoints: `search`, `category`,
`categories`, `product`, `prices`, `stores`, `store`, `store_stock`,
`suggestions`, `trending`, `deals`. Credits: 1 credit each. `credits_used` in
the response is what was charged. The request timeout is raised to at least
240s.
See the [Gap Inc. API
page](https://scavio.dev/gap-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/gap-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
gap = client.gap
res = gap.search("jeans", brand="gap")["data"]
print(res["brand_name"], res["total"], res["pages"])
for it in res["items"][:5]:
    print(it["name"], it["regular_price"], it["effective_price"], it["price_type"])
stock = gap.store_stock(["220", "1519", "1456"], sku_ids=["4035400023503"])["data"]
for sku in stock["skus"]:
    print(sku["sku_id"], [(s["store_id"], s["status"]) for s in sku["stores"]])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 121. Cashback -- Rakuten cash back rates, coupons and deals in the US, UK and Canada

Rakuten (rakuten.com, the cashback site formerly Ebates; rakuten.co.uk and
rakuten.ca too): the store directory with each store's cash back rate and was
rate, one store with its rate, terms and coupons, a store's coupons, a rate
check for up to 100 stores in one call, search over stores, coupons and
products, search suggestions, a category of stores, the event deal pages
(Black Friday, Cyber Monday, the coupons hub) and the card-linked in-store
offers. Country us, gb or ca (English or French). Rates are as Rakuten writes
them; Rakuten gives no rate end dates, and its shopping-trip links are never
returned. Namespace `rakuten`, 9 endpoints: `stores`, `store`,
`store_coupons`, `rates`, `search`, `suggestions`, `category`, `deals`,
`in_store`. Credits: 1 credit each. `credits_used` in the response is what was
charged. The request timeout is raised to at least 240s.
See the [Rakuten API
page](https://scavio.dev/rakuten-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/rakuten-stores?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
rk = client.rakuten
res = rk.stores(sort="cashback")["data"]
print(res["total"], res["pages"])
for st in res["stores"][:5]:
    print(st["name"], st["rate_text"], st["was_text"], st["elevated"])
rates = rk.rates(["8333", "7206", "3930", "9528"])["data"]
for st in rates["stores"]:
    print(st["name"], st["rate_text"], st["amount"], st["type"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 122. Warehouse club -- BJ's Wholesale Club prices, coupons, reviews and clubs

BJ's Wholesale Club (bjs.com, the US warehouse club): one product in full,
keyword search and category listings (40 results, as the page lists them) with
the online price, sale dates and whether an item is in stock online or in
club, the category tree, product reviews, the guest coupon book and the club
directory by state. Where BJ's shows a member-only price to a visitor, the
answer flags it and gives the list price only; a club-only item has no online
price. Search is priced for the club BJ's assigns to the visit: a club cannot
be chosen, and there is no club price, club stock or ZIP club finder. US only,
prices in USD. Namespace `bjs`, 7 endpoints: `product`, `search`, `category`,
`categories`, `reviews`, `coupons`, `clubs`. Credits: 1 credit each.
`credits_used` in the response is what was charged. The request timeout is
raised to at least 240s.
See the [BJ's Wholesale Club API
page](https://scavio.dev/bjs-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/bjs-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
bjs = client.bjs
res = bjs.search("coffee")["data"]
print(res["total"], res["count"], res["priced_for"])
for it in res["results"][:5]:
    print(it["name"], it["price"], it["member_only_price"], it["club_only"])
clubs = bjs.clubs(state="NY")["data"]
for club in clubs["clubs"][:5]:
    print(club["club_id"], club["name"], club["state"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 123. Shoes -- Zappos and 6pm prices and exact units per size, width and color

Zappos (zappos.com, the US shoe and clothing store) and 6pm (6pm.com, its
outlet site; site): keyword search or a catalog browse by facets, sorted, with
the price, original price, percent off and units on hand; one product with
every color and size and the exact warehouse units per size, width and color;
customer reviews with comfort, look and fit ratings; customer questions; the
lowest price of each color as Zappos gives it; category facets; and search
suggestions. Reviews, questions and lowest prices come from zappos.com. US
only, prices in USD; no stores. No reviewer names. Namespace `zappos`, 7
endpoints: `search`, `product`, `reviews`, `questions`, `lowest_prices`,
`categories`, `suggestions`. Credits: 1 credit each. `credits_used` in the
response is what was charged. The request timeout is raised to at least 240s.
See the [Zappos API
page](https://scavio.dev/zappos-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/zappos-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
zp = client.zappos
res = zp.search(query="running shoes")["data"]
print(res["total"], res["total_pages"])
for it in res["items"][:5]:
    print(it["brand"], it["name"], it["price"], it["original_price"], it["on_hand"])
shoe = zp.product("10002909")["data"]
print(shoe["name"], shoe["total_on_hand"], shoe["in_stock_sku_count"])
for style in shoe["styles"][:3]:
    print(style["color"], style["price"], [(s["size"], s["width"], s["on_hand"]) for s in style["skus"][:4]])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 124. Computers and electronics -- Newegg prices, seller offers, reviews and deals

Newegg (newegg.com, the US computer and electronics store): keyword search,
category listings and the deal stores (Shell Shocker, Black Friday) with the
price, list price, instant rebate, shipping and the seller; the category menu;
one item in full; every seller's offer on an item by condition; reviews; a
marketplace seller's store and its products; and search suggestions. Country
us, ca or one of 9 Newegg Global storefronts (local currency, part of the
catalog). When Newegg serves a different item than the one requested, the
answer shows both. Namespace `newegg`, 10 endpoints: `search`, `category`,
`categories`, `product`, `offers`, `reviews`, `deals`, `seller`,
`seller_products`, `suggestions`. Credits: 2 credits each. `credits_used` in
the response is what was charged. The request timeout is raised to at least
240s.
See the [Newegg API
page](https://scavio.dev/newegg-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/newegg-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ne = client.newegg
res = ne.search("rtx 5070")["data"]
print(res["total"], res["count"])
for it in res["items"][:5]:
    print(it["title"], it["price"], it["list_price"], it["in_stock"])
offers = ne.offers("19-113-877", sort="price")["data"]
print(offers["total"], [(t["condition"], t["lowest_price"]) for t in offers["tabs"]])
for o in offers["offers"][:5]:
    print(o["price"], o["condition"], o["shipping"]["free"], o["seller"]["marketplace"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 125. Outdoor gear -- REI prices, deals, reviews and store pickup status

REI (rei.com, the US outdoor co-op): keyword search, category listings and the
deal pages (sale and clearance, REI Outlet) with the price, regular price,
percent off and flags, sorted and filtered by facets or one store; one product
in full with every SKU; reviews; the pickup status of one SKU at the REI
stores near a ZIP, a city or a point (in stock, ship to store or unavailable:
REI publishes no unit counts); stores and one store with hours; and search
suggestions. US only, prices in USD as shown to a visitor who is not signed
in; no used gear online and no member prices. Namespace `rei`, 9 endpoints:
`search`, `category`, `deals`, `product`, `reviews`, `store_stock`, `stores`,
`store`, `suggestions`. Credits: 2 credits each. `credits_used` in the
response is what was charged. The request timeout is raised to at least 240s.
See the [REI API
page](https://scavio.dev/rei-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/rei-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
rei = client.rei
res = rei.search("rain jacket")["data"]
print(res["total"], res["total_pages"])
for it in res["items"][:5]:
    print(it["brand"], it["name"], it["price"], it["regular_price"], it["sale"])
stock = rei.store_stock("2437020001", zip="98101")["data"]
print(stock["in_stock_count"], stock["ship_to_store_count"])
for row in stock["stores"][:5]:
    print(row["store"]["name"], row["status"], row["estimated_arrival"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 126. Video shopping -- QVC and HSN prices, today's special, program guide and reviews

QVC (qvc.com, qvcuk.com, qvc.de, qvc.it, qvc.jp) and HSN (hsn.com), the video
shopping networks (site): keyword search with the price, QVC's everyday price,
the special price (Today's Special Value, Black Friday Sale), easy pay, rating
and stock; one product in full and up to 20 products in one call; today's
special with its start and end times; what is on air now; the program guide by
day and channel; the items HSN presented in one show hour; a qvc.com category
or collection; search suggestions; and the first page of a product's reviews
and questions as the product page shows it (no paging, no reviewer names). QVC
market us, uk, de, it or jp in its own language and currency; HSN US only.
Show names are kept as given; host and guest names are not included. Namespace
`qvc`, 10 endpoints: `search`, `product`, `products`, `todays_special`,
`on_air`, `program_guide`, `recently_aired`, `category`, `suggestions`,
`reviews`. Credits: 1 credit each. `credits_used` in the response is what was
charged. The request timeout is raised to at least 240s.
See the [QVC + HSN API
page](https://scavio.dev/qvc-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/qvc-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
qvc = client.qvc
res = qvc.search("blender")["data"]
print(res["total"], res["total_pages"], res["currency"])
for it in res["items"][:5]:
    print(it["title"], it["price"], it["qvc_price"], it["special_price"], it["stock"])
tsv = qvc.todays_special()["data"]
print(tsv["headline"], tsv["window"]["starts_at"], tsv["window"]["ends_at"])
print(tsv["item"]["title"], tsv["item"]["price"], tsv["item"]["qvc_price"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 127. Books -- Barnes & Noble prices, formats, bestsellers and store pickup

Barnes & Noble (barnesandnoble.com, the US bookseller): keyword search and
collection listings (24 results, as the site shows them) with the format,
price, original price, sale flag, sales rank and rating, sorted and filtered
by the site's own filters; one title by EAN or ISBN with every format the page
links and a short overview excerpt; store pickup flags for a title at the
stores near a ZIP, a city or a store (eligible and available, no unit counts);
stores near a place or a point and one store with hours; search suggestions;
the bestseller lists; the category menu; and the deal pages. Member offers are
given as the page's offer text, never a member price. US only, prices in USD.
Namespace `barnesandnoble`, 10 endpoints: `search`, `product`,
`store_availability`, `stores`, `store`, `suggestions`, `bestsellers`,
`category`, `categories`, `deals`. Credits: 1 credit each. `credits_used` in
the response is what was charged. The request timeout is raised to at least
240s.
See the [Barnes & Noble API
page](https://scavio.dev/barnesandnoble-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/barnesandnoble-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
bn = client.barnesandnoble
res = bn.search("project hail mary")["data"]
print(res["total"], res["count"])
for it in res["items"][:5]:
    print(it["title"], it["format"], it["price"], it["original_price"], it["on_sale"])
pickup = bn.store_availability("60611", ean="9780439023528")["data"]
print(pickup["count"], pickup["available_count"])
for st in pickup["stores"][:5]:
    print(st["name"], st["distance_miles"], st["eligible"], st["available"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 128. Used books -- ThriftBooks prices per format and condition, editions and copies

ThriftBooks (thriftbooks.com, the US online used-book seller): keyword search
or a catalog browse with the bestseller, deals and new release lists, filtered
by format, condition, language, genre and price; an ISBN lookup with the price
of every format and condition; a work's format x condition table with the
price, list price and quantity of each condition (a New quantity of 500 means
500 or more); one edition with a short overview excerpt; every copy for sale
of an edition; all editions of a work; customer reviews; and search
suggestions. US storefront, prices in USD as a visitor who is not signed in
sees them. Namespace `thriftbooks`, 8 endpoints: `search`, `isbn`, `work`,
`edition`, `copies`, `editions`, `reviews`, `suggestions`. Credits: 1 credit
each. `credits_used` in the response is what was charged. The request timeout
is raised to at least 240s.
See the [ThriftBooks API
page](https://scavio.dev/thriftbooks-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/thriftbooks-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
tb = client.thriftbooks
book = tb.isbn("9780593135204")["data"]
print(book["work_id"], book["low_price"], book["high_price"])
table = tb.work(book["work_id"])["data"]
for fmt in table["formats"]:
    print(fmt["format"], [(c["condition"], c["price"], c["quantity"]) for c in fmt["conditions"]])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 129. Moving and storage -- U-Haul truck rental rates, locations and self-storage

U-Haul (uhaul.com, the US and Canada truck rental and self-storage company):
U-Haul's own truck rental rates for a one-way or in-town move on a date, from
U-Haul's public quote form (nothing is reserved, and the quote names no pickup
location); U-Haul locations near a place by service; one location;
self-storage facilities near a place with the starting rate, rating and
features, and one facility; customer reviews of a location or facility; place
suggestions; and moving supplies prices in USD or CAD. US and Canada, on
U-Haul's English, Spanish or French site. Namespace `uhaul`, 8 endpoints:
`truck_quote`, `locations`, `location`, `storage_search`, `storage_facility`,
`reviews`, `suggestions`, `supplies`. Credits: 1 credit each. `credits_used`
in the response is what was charged. The request timeout is raised to at least
240s.
See the [U-Haul API
page](https://scavio.dev/uhaul-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/uhaul-truck-quote?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
uh = client.uhaul
quote = uh.truck_quote("Dallas, TX", "2026-12-11", dropoff="Austin, TX")["data"]
print(quote["move_type"], quote["allowed_miles"], quote["available_count"])
for t in quote["trucks"]:
    print(t["name"], t["available"], t["rate"], t["rate_kind"])
storage = uh.storage_search("Phoenix, AZ 85004", sort="price")["data"]
for f in storage["facilities"][:5]:
    print(f["name"], f["distance_text"], f["starting_rate"], f["rating"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 130. Home and kitchen -- Williams Sonoma, Pottery Barn and West Elm prices, stock and stores

Williams-Sonoma, Inc. brands (Williams Sonoma, Pottery Barn, Pottery Barn
Kids, Pottery Barn Teen, West Elm, Rejuvenation and Mark and Graham; brand):
one product in full with every SKU, its price, regular price and stock state
(us, and ca for Williams Sonoma, Pottery Barn and West Elm in CAD); the fabric
configurator of a configured piece; standard delivery dates to a ZIP; online
stock ranges per SKU; store pickup per SKU at up to 10 stores; the brands'
stores near a ZIP or a point; the stores showing a product as a floor sample;
the category tree and one category listing; keyword search (page 1, 20
products); the day's popular searches; and Williams Sonoma customer reviews.
West Elm US search is not served. Namespace `williamssonoma`, 12 endpoints:
`product`, `configurator`, `delivery_estimate`, `stock`, `store_pickup`,
`stores`, `floor_samples`, `categories`, `category`, `search`,
`popular_searches`, `reviews`. Credits: 1 credit each, 5 for `search` and
`category`. `credits_used` in the response is what was charged. The request
timeout is raised to at least 240s.
See the [Williams-Sonoma API
page](https://scavio.dev/williamssonoma-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/williamssonoma-product?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ws = client.williamssonoma
item = ws.product("wusthof-classic-chefs-knife", brand="williams_sonoma")["data"]
print(item["name"], item["price"]["min"], item["price"]["regular_min"], item["on_sale"])
for sku in item["skus"][:5]:
    print(sku["sku"], sku["name"], sku["price"], sku["regular_price"], sku["stock"])
pickup = ws.store_pickup("williams_sonoma", ["1468824", "2600435"], ["ST:0859", "ST:6016"])["data"]
for sku in pickup["skus"]:
    print(sku["sku"], [(s["pickup_location_code"], s["available_for_pickup"]) for s in sku["stores"]])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 131. Department store -- Belk prices, coupons, deals and exact store units

Belk (belk.com, the US Southern department store): keyword search, category
and deal listings (Doorbusters, Super Buys, Clearance, Sale Items, Today's
Offers; 60 items a page) with the original and sale price, Belk Rewards+ tier
prices and coupons as belk.com shows them to logged-out visitors (each
labeled, with Belk's own price with the code, never computed); the category
tree; one product with its variants; one variant with its price and stock
flag, optionally every colour at that size; exact store units for up to 5
variants at up to 10 stores; stores near a ZIP and one store with hours; and
the 8 newest reviews as Belk shows them (no reviewer names). US only, prices
in USD. Namespace `belk`, 10 endpoints: `search`, `category`, `deals`,
`categories`, `product`, `variant`, `store_availability`, `stores`, `store`,
`reviews`. Credits: 2 credits each; `product` 2 by Belk's canonical link and 4
when Belk redirects to it (a `product_id` always does), `variant` 4 with
`include_color_prices`, `store_availability` 1 plus 2 per variant whose orin
is looked up. `credits_used` in the response is what was charged. The request
timeout is raised to at least 240s.
See the [Belk API
page](https://scavio.dev/belk-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/belk-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
belk = client.belk
res = belk.search("sweater")["data"]
print(res["total"], res["total_pages"], res["currency"])
for it in res["items"][:5]:
    print(it["title"], it["original_price"]["min"], it["sale_price"]["min"], it["is_doorbuster"])
stock = belk.store_availability(["234", "345", "497"], variant_id="0480063873511")["data"]
for v in stock["variants"]:
    print(v["variant_id"], v["sale_price"], [(s["store_id"], s["units"], s["status"]) for s in v["stores"]])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 132. Apparel -- Abercrombie & Fitch and Hollister prices by storefront and exact store units

Abercrombie & Fitch Co. (abercrombie.com: Abercrombie & Fitch, abercrombie
kids, YPB; hollisterco.com: Hollister, Gilly Hicks; brand anf or hol): keyword
search and category listings (48 products a page, 6 sorts, facets) with the
price, was price and discount text, the member price the site shows publicly
with its own label, and the colors; one product with every color and SKU;
exact units per SKU at the stores near a US ZIP or a point; stores and one
store with this week's hours; the category tree; the current promotions;
product reviews; and search suggestions. 16 storefronts (us, ca, uk, eu, Hong
Kong, Japan, worldwide; several in a second language) in their own currency;
on the worldwide storefronts prices are the site's conversion from USD, with
the USD price alongside. Namespace `abercrombie`, 10 endpoints: `search`,
`product`, `store_stock`, `stores`, `store`, `category`, `categories`,
`promotions`, `reviews`, `suggestions`. Credits: 1 credit each; `reviews` 2
without the product `url`. `credits_used` in the response is what was charged.
The request timeout is raised to at least 240s.
See the [Abercrombie & Fitch API
page](https://scavio.dev/abercrombie-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/abercrombie-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
anf = client.abercrombie
res = anf.search("baggy jeans", brand="anf")["data"]
print(res["brand_name"], res["total"], res["currency"])
for p in res["products"][:5]:
    print(p["name"], p["price"]["current"], p["price"]["original"], p["price"]["flag"])
stock = anf.store_stock(["662258406", "662258414"], zip="10001")["data"]
for st in stock["stores"][:5]:
    print(st["name"], st["distance"], [(s["sku"], s["units"], s["status"]) for s in st["stock"]])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 133. Outdoor apparel -- L.L.Bean prices in the US, Canada and 12 countries, store units and reviews

L.L.Bean (llbean.com, the US outdoor apparel and gear retailer): keyword
search, category and deal listings (48 a page, 6 sorts, facets) with the
price, full price, sale price and stock; the department tree; one product with
every item, color and size; exact store units per SKU at up to 20 stores or
all of them; stores near a ZIP, a point or a city; written reviews with fit
data (4 sorts, up to 100 a page, no reviewer names) and the review summary; a
delivery estimate to a ZIP; and search suggestions. Catalog markets us (USD),
ca (CAD) and intl (12 countries in local currency); stores, reviews and
delivery estimates are US. Prices as shown to a visitor who is not signed in,
never a member, Rewards or card price. Namespace `llbean`, 11 endpoints:
`search`, `category`, `categories`, `product`, `store_stock`, `stores`,
`reviews`, `review_summary`, `delivery_estimate`, `suggestions`, `deals`.
Credits: 1 credit each. `credits_used` in the response is what was charged.
The request timeout is raised to at least 240s.
See the [L.L.Bean API
page](https://scavio.dev/llbean-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/llbean-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
lb = client.llbean
res = lb.search("fleece jacket")["data"]
print(res["total"], res["total_pages"], res["currency"])
for it in res["items"][:5]:
    print(it["name"], it["price"], it["full_price"], it["sale_price"], it["stock"])
stock = lb.store_stock("112644", product_id="37037", store_ids=["0040", "1350", "2140"])["data"]
for st in stock["stores"]:
    print(st["store_id"], st["units"], st["skus_in_stock"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 134. Music gear -- Sweetwater prices, units on hand, serial-numbered units and deals

Sweetwater (sweetwater.com, the US music instrument and pro audio retailer):
keyword search (42 results in Sweetwater's relevance order; a keyword that
opens a category takes sort and page) with the price, retail price, price
drops, rebates, special offers, units on hand, available and on order, and
open-box units; category listings (42 a page, facets); one item in full with
specs; the serial-numbered units of an instrument with each unit's weight and
photos; reviews (4 sorts, star filter, up to 100 a page); and the Deal Zone
pages. US only, prices in USD. Gear Exchange (used listings by private
sellers) is not covered. Namespace `sweetwater`, 6 endpoints: `search`,
`category`, `product`, `serial_units`, `reviews`, `deals`. Credits: 1 credit
each. `credits_used` in the response is what was charged. The request timeout
is raised to at least 240s.
See the [Sweetwater API
page](https://scavio.dev/sweetwater-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/sweetwater-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
sw = client.sweetwater
res = sw.search("boss delay pedal")["data"]
print(res["landed_on"], res["count"], res["currency"])
for it in res["items"][:5]:
    print(it["name"], it["price"], it["retail_price"], it["on_hand"], it["available"])
units = sw.serial_units("StratAU2HEUB")["data"]
print(units["name"], units["price"], units["count"])
for u in units["units"]:
    print(u["serial_number"], u["weight_lbs"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 135. Home goods -- Bed Bath & Beyond prices, online stock, delivery dates and stores

Bed Bath & Beyond (bedbathandbeyond.com, the US online home goods store):
keyword search and category listings (the site's sorts and facets, up to 84
pages) with the price, compare price (MSRP or was), discount, sale end and
promo badge, sponsored tiles kept apart; the department menu; one product with
every option's price, sale dates and exact online stock; a delivery estimate
for an option to a ZIP; reviews (4 sorts, star and text filters) and
questions; the deals page and its deal lists; and the stores of Bed Bath &
Beyond, The Container Store and Kirkland's near a ZIP, a point or in a state.
US only, prices in USD; online stock only (no store stock or store prices).
Namespace `bedbathbeyond`, 9 endpoints: `search`, `category`, `categories`,
`product`, `delivery_estimate`, `reviews`, `questions`, `stores`, `deals`.
Credits: 1 credit each; `search`, `category` and the deal lists of `deals` 2;
`product` occasionally 2. `credits_used` in the response is what was charged.
The request timeout is raised to at least 240s.
See the [Bed Bath & Beyond API
page](https://scavio.dev/bedbathbeyond-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/bedbathbeyond-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
bbb = client.bedbathbeyond
item = bbb.product("5296998")["data"]
print(item["name"], item["price"], item["compare_price"], item["compare_label"], item["on_sale"])
for opt in item["options"][:5]:
    print(opt["option_id"], opt["description"], opt["price"], opt["qty_on_hand"], opt["sale_end"])
eta = bbb.delivery_estimate("94445783", "10001")["data"]
for o in eta["options"]:
    print(o["name"], o["charge_text"], o["estimated_date"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 136. Brazil electronics -- KaBuM! card and Pix prices, offers with units left, sellers and shipping by CEP

KaBuM! (kabum.com.br, the Brazilian computer and electronics retailer):
keyword search and category listings (up to 100 a page, 5 sorts, facets) with
the card price, the Pix price (Pix is Brazil's instant payment) and the
running offer with its units left; the department and category tree; one
product with its spec sheet and, for a marketplace item, the seller's business
name, CNPJ and score; shipping options and dates to a CEP (a Brazilian postal
code); reviews with KaBuM!'s own summary (no reviewer names); and the Black
Friday and standing offers campaigns. Prices in BRL as shown to a visitor who
is not signed in, never a Prime price. Namespace `kabum`, 7 endpoints:
`search`, `category`, `categories`, `product`, `shipping`, `reviews`,
`offers`. Credits: 1 credit each. `credits_used` in the response is what was
charged. The request timeout is raised to at least 240s.
See the [KaBuM! API
page](https://scavio.dev/kabum-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/kabum-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
kabum = client.kabum
res = kabum.search("cadeira gamer")["data"]
print(res["total"], res["total_pages"], res["currency"])
for it in res["items"][:5]:
    print(it["name"], it["price"], it["cash_price"], it["list_price"], it["stock"])
deals = kabum.offers(campaign="blackfriday")["data"]
print(deals["campaign"]["name"], deals["campaign"]["ends_at"])
for it in deals["items"][:5]:
    print(it["name"], it["cash_price"], it["offer_units_left"], it["ends_at"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 137. Brazil retail -- Magazine Luiza prices, Pix prices, coupons, deal timers and stores

Magazine Luiza (magazineluiza.com.br, Magalu, the Brazilian retailer and
marketplace): keyword search, category and deal listings (40 a page, 8 sorts,
brand, seller, price, rating and attribute filters) with the price, the Pix
price (Pix is Brazil's instant payment), the coupon, the deal end time and the
seller; one product with installments, coupons, the seller's business data,
variants, specs and questions; reviews (no reviewer names); search
suggestions; Magalu stores by state and city; and one store with its address
and phone. Prices in BRL; shipping by CEP and store stock are not published.
Namespace `magalu`, 8 endpoints: `search`, `category`, `deals`, `product`,
`reviews`, `suggestions`, `stores`, `store`. Credits: 2 credits each.
`credits_used` in the response is what was charged. The request timeout is
raised to at least 240s.
See the [Magazine Luiza API
page](https://scavio.dev/magalu-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/magalu-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
magalu = client.magalu
res = magalu.search("geladeira frost free")["data"]
print(res["total"], res["total_pages"], res["currency"])
for it in res["items"][:5]:
    print(it["title"], it["price"], it["pix_price"], it["coupon"], it["deal_ends_at"], it["seller"]["name"])
item = magalu.product("238058800")["data"]
print(item["title"], item["price"], item["pix_price"], item["pix_discount_percent"])
print(item["best_installment"]["description"], item["seller"]["name"], item["coupons"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 138. Brazil retail -- Casas Bahia, Extra and Ponto products, every seller's price and Pix price

Casas Bahia (casasbahia.com.br) and its Extra (extra.com.br) and Ponto
(pontofrio.com.br) storefronts, chosen with site: keyword search and category
listings (20 a page, 5 sorts, facet filters, own-store filter) with brand,
rating and status; list items carry no prices, so read product with an item's
sku; one product with the price, the Pix price (Pix is Brazil's instant
payment), installment plans and every seller's offer, specs, dimensions and
the page's reviews and questions; and the category menu. Prices in BRL.
Namespace `casasbahia`, 4 endpoints: `search`, `category`, `product`,
`categories`. Credits: 2 credits each. `credits_used` in the response is what
was charged. The request timeout is raised to at least 240s.
See the [Casas Bahia API
page](https://scavio.dev/casasbahia-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/casasbahia-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
cb = client.casasbahia
res = cb.search("geladeira frost free", site="casasbahia")["data"]
print(res["total"], res["total_pages"])
for it in res["items"][:5]:
    print(it["sku"], it["title"], it["brand"], it["status"])  # list items carry no prices
item = cb.product("55066339")["data"]
print(item["name"], item["price"], item["pix_price"], item["offer_count"])
for s in item["sellers"]:
    print(s)
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 139. Brazil price comparison -- Buscape and Zoom store offers, price history and coupons

Buscape and Zoom (buscape.com.br, zoom.com.br, Brazil's price comparison
sites; one catalog, chosen with site): keyword search, category and deal
listings with each product's lowest price and stores; one product with its
specs, the editors' pros and cons and store reviews (no reviewer names); every
store's offer for a product with cash and installment prices; up to 12 months
of the daily lowest price; the current lowest price; the campaign landing
pages; a store's coupons; search suggestions; and shipping estimates to a CEP
(a Brazilian postal code). Prices in BRL; store and coupon links are not
returned. Namespace `buscape`, 12 endpoints: `search`, `category`,
`categories`, `product`, `offers`, `price_history`, `lowest_price`, `deals`,
`deal_landing`, `store`, `suggestions`, `shipping`. Credits: 1 credit each.
`credits_used` in the response is what was charged. The request timeout is
raised to at least 240s.
See the [Buscape API
page](https://scavio.dev/buscape-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/buscape-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
bp = client.buscape
offers = bp.offers("13994006", sort="price_asc")["data"]
print(offers["total"], offers["store_count"], offers["best_offer"]["price"])
for o in offers["offers"][:5]:
    print(o["store"]["name"], o["price"], o["installment_total"], o["stock"])
hist = bp.price_history("12755140")["data"]
print(hist["lowest"]["price"], hist["lowest"]["date"], hist["latest"]["price"])
for p in hist["points"][-7:]:
    print(p["date"], p["price"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 140. Brazil pharmacy retail -- Drogasil and Droga Raia prices, deals and store pickup

Drogasil and Droga Raia (drogasil.com.br, drogaraia.com.br, the pharmacy
chains of RD Saude, chosen with site): keyword, product code or EAN search,
category and deal listings (Oferta do Dia, % Especial, coupons, Black Friday)
with the price, list price and discount; the category tree; one product with
its variants and kits; prices for up to 48 product codes in one call; store
pickup yes or no for up to 5 product x store checks; stores near a CEP (a
Brazilian postal code) or by state, city and services; reviews with the site's
own summary (no reviewer names); and search suggestions. Regulatory flags are
returned exactly as the site gives them. Prices in BRL, the site's default
online price. Namespace `rdsaude`, 11 endpoints: `search`, `category`,
`categories`, `product`, `prices`, `store_availability`, `stores`,
`stores_search`, `reviews`, `deals`, `suggestions`. Credits: 1 credit each.
`credits_used` in the response is what was charged. The request timeout is
raised to at least 240s.
See the [Drogasil and Droga Raia API
page](https://scavio.dev/rdsaude-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/rdsaude-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
rd = client.rdsaude
res = rd.search("protetor solar")["data"]
print(res["site_name"], res["total"], res["currency"])
for it in res["items"][:5]:
    print(it["name"], it["brand"], it["price"], it["list_price"], it["in_stock"])
pickup = rd.store_availability(["38155"], ["200", "210"], site="drogaraia")["data"]
for sku in pickup["skus"]:
    print(sku["name"], [(s["store_id"], s["pickup_available"]) for s in sku["stores"]])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 141. Company reputation -- Reclame Aqui scores, complaints and rankings (Brazil)

Reclame Aqui (reclameaqui.com.br, Brazil's consumer complaint and company
reputation site): company search; one company's reputation by period
(complaints, answered and solved percent, would-do-business-again percent,
score and status), its main problems and segment position; the company's
complaints filtered by status, category, product, problem or words; one
complaint with its replies; complaint search across every company; the site's
11 ranking lists; and the segments with their best and worst companies. Text
in Portuguese as published; consumer names, emails and phones are never
returned. Namespace `reclameaqui`, 8 endpoints: `company_search`, `company`,
`complaints`, `complaint`, `complaint_search`, `rankings`, `segments`,
`segment_ranking`. Credits: 1 credit each; `complaints` 2 by `shortname` (the
company id is looked up first; 3 when the company page is read too).
`credits_used` in the response is what was charged. The request timeout is
raised to at least 240s.
See the [Reclame Aqui API
page](https://scavio.dev/reclameaqui-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/reclameaqui-company-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ra = client.reclameaqui
co = ra.company("nubank")["data"]
print(co["name"], co["id"], co["verified"])
for r in co["reputation"]:
    print(r["period"], r["status_label"], r["final_score"], r["solved_percent"], r["complaints"])
res = ra.complaints(company_id=co["id"], status="resolved")["data"]
print(res["total"], res["total_pages"])
for c in res["complaints"][:5]:
    print(c["id"], c["title"], c["status"], c["solved"], c["score"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 142. Home improvement -- Leroy Merlin prices in 7 markets and exact store units in Brazil

Leroy Merlin (the home improvement retailer) in Brazil, Italy, Spain,
Portugal, Poland, Romania and France (country br, it, es, pt, pl, ro or fr):
keyword search (not France) and category listings with the price, original
price and promotion; one product with its specs, deliveries and marketplace
offers; exact store units with the aisle (Brazil only); stores and one store
with its hours; reviews (no reviewer names); and, for Brazil, shipping quotes
to a CEP (a Brazilian postal code), CEP lookup, the 28 price regions and the
department tree; search suggestions (it, es, pt, pl) and the Italian offers
listing. Brazil prices are set per region (region required). European listings
carry full details for the products the page shows in full and the rest as
ids. Prices in BRL, EUR, PLN or RON. Namespace `leroymerlin`, 13 endpoints:
`search`, `category`, `product`, `store_stock`, `stores`, `store`, `reviews`,
`shipping`, `cep`, `regions`, `categories`, `suggestions`, `offers`. Credits:
billed on what the request spent in its market: 1 credit in Brazil, Italy and
Romania (Italian product and category pages 2), 2 in Spain, Portugal and
Poland, 5 in France. `credits_used` in the response is what was charged. The
request timeout is raised to at least 240s.
See the [Leroy Merlin API
page](https://scavio.dev/leroymerlin-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/leroymerlin-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
lm = client.leroymerlin
res = lm.search("br", "furadeira", region="grande_sao_paulo")["data"]
print(res["total"], res["total_pages"], res["currency"])
for p in res["products"][:5]:
    print(p["id"], p["name"], p["price"], p["original_price"], p["unit"], p["in_stock"])
stock = lm.store_stock("br", id="85277934", region="rio_de_janeiro")["data"]
print(stock["unit"], stock["total_units"], stock["in_stock_count"])
for st in stock["stores"]:
    print(st["name"], st["units"], st["aisle"], st["pickup_in_store"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 143. Latin American beauty retail -- Natura prices, shades and Black Friday deals in 6 markets

Natura (the Brazilian beauty brand of Natura &Co) on its own storefronts in
Brazil, Argentina, Chile, Colombia, Mexico and Peru (country br, ar, cl, co,
mx or pe): keyword search, category and Black Friday campaign listings (up to
100 a page, the market's own sorts, the site's refinements and a price range)
with the sale price, the struck-through price and the discount; the category
menu; one product with every shade's price and stock flag, installments, kit
contents, ingredients and the rating with the 3 latest reviews (no reviewer
names); search suggestions; and the Natura stores in Brazil by state, city,
CEP prefix (a CEP is a Brazilian postal code) and store type. Prices in each
market's currency as shown to a visitor who is not signed in (no consultant or
regional prices). Namespace `natura`, 7 endpoints: `search`, `category`,
`categories`, `product`, `suggestions`, `stores`, `deals`. Credits: 1 credit
each. `credits_used` in the response is what was charged. The request timeout
is raised to at least 240s. See the [Natura API
page](https://scavio.dev/natura-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/natura-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
natura = client.natura
res = natura.search("perfume")["data"]
print(res["total"], res["total_pages"], res["currency"])
for it in res["items"][:5]:
    print(it["product_id"], it["name"], it["price"], it["list_price"], it["discount_percent"])
item = natura.product("NATBRA-194225")["data"]
print(item["name"], item["price"], item["list_price"], item["in_stock"], item["low_stock"])
for s in item["shades"]:
    print(s["shade"], s["price"], s["in_stock"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 144. Brazil beauty retail -- O Boticario and Eudora card and Pix prices, shades, reviews and store pickup

O Boticario and Eudora (boticario.com.br, eudora.com.br, the beauty brands of
Grupo Boticario, chosen with brand): keyword search, category and deal
listings (Beauty Week, the site's Black Friday event, and the promotions hub;
36 a page, 7 sorts, product brand, line, category, rating, price and facet
filters) with the card price, the Pix price (Pix is Brazil's instant payment),
the was price, deal badges and each item's countdown end; the category menu;
each campaign's dates and coupon codes from the promotions conditions page;
one product by slug, link or SKU with its online stock count, every shade and
size, kit contents and the review summary; current prices for up to 10 SKUs;
reviews by SKU or for every shade together (no reviewer names); pickup stores
near a CEP (a Brazilian postal code); a product's delivery options at a CEP
and whether store pickup is offered there; and search suggestions. Prices in
BRL. Namespace `boticario`, 11 endpoints: `search`, `category`, `categories`,
`deals`, `promotions`, `product`, `prices`, `reviews`, `stores`, `pickup`,
`suggestions`. Credits: 1 credit each; `search`, `category`, `categories`,
`deals`, `promotions` and `product` 2 when the page needs a second route;
`prices` 1 per 5 SKUs. `credits_used` in the response is what was charged. The
request timeout is raised to at least 240s. See the [O Boticario and Eudora
API
page](https://scavio.dev/boticario-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/boticario-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
bot = client.boticario
res = bot.search("perfume")["data"]
print(res["total"], res["total_pages"], res["currency"])
for it in res["items"][:5]:
    print(it["sku"], it["name"], it["price"], it["pix_price"], it["was_price"], it["badges"])
prices = bot.prices(["B01863", "B48734", "B2022081233"])["data"]
for it in prices["items"]:
    print(it["sku"], it["found"], it["price"], it["was_price"], it["pix_price"])
quote = bot.pickup("01310-100", sku="B2022081233")["data"]
print(quote["click_and_collect"], [(d["description"], d["shipping_cost"]) for d in quote["delivery"]])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 145. Brazil sporting goods -- Centauro prices, sizes, freight and store pickup by CEP

Centauro (centauro.com.br, the sporting-goods retailer of Grupo SBF): keyword
search, category and deal listings (Black Friday, outlet, Mega Oferta; 36 a
page, 4 sorts, filtered by brand, size, gender, sport, store, sold-by and any
facet) with the price, list price, discount, the Pix price (Pix is Brazil's
instant payment) where the site shows one and the other colours; one product
(model + colour) with every size's sku, EAN, price, stock flag and seller;
delivery options and store pickup for one size to a CEP (a Brazilian postal
code), with each nearby store's stock flag and pickup time; stores near a CEP;
and search suggestions. Prices in BRL; stock flags, not unit counts. Namespace
`centauro`, 7 endpoints: `search`, `category`, `deals`, `product`, `freight`,
`stores`, `suggestions`. Credits: 1 credit each. `credits_used` in the
response is what was charged. The request timeout is raised to at least 240s.
See the [Centauro API
page](https://scavio.dev/centauro-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/centauro-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
cen = client.centauro
res = cen.search("tenis corrida")["data"]
print(res["total"], res["total_pages"], res["currency"])
for it in res["items"][:5]:
    print(it["product_id"], it["name"], it["price"], it["list_price"], it["discount_percent"], it["pix_price"])
item = cen.product("9976EA51")["data"]
for s in item["sizes"][:5]:
    print(s["size"], s["sku"], s["price"], s["in_stock"], s["seller"]["name"])
fr = cen.freight("9976EA510375", "01310-100")["data"]
for o in fr["delivery_options"]:
    print(o["type"], o["label"], o["cost"], o["estimated_text"])
for st in fr["stores"][:5]:
    print(st["name"], st["in_store_stock"], st["pickup_text"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 146. Brazil second-hand fashion -- Enjoei listings, prices, shops, sold listings and buyer reviews

Enjoei (enjoei.com.br, Brazil's second-hand fashion marketplace): keyword
search and category listings (30 a page, paged by cursor, 4 sorts, filtered by
brand, clothing, waist and shoe size, price, condition, listing age, store
kind and discount) with the price, the price before the seller's discount,
condition, size and the free-shipping flag; the category tree; one listing
with its make-an-offer range, installments, sizes, brand, condition and
photos; a seller's shop with its counters, rating and on-time delivery
history; a shop's listings on sale, its sold listings (up to 50 pages, no sold
date) and its buyer reviews (no reviewer names); and search suggestions.
Sellers appear by @handle only (no names, avatars or cities). Prices in BRL as
shown to a visitor who is not signed in; no shipping quotes (they need a
signed-in buyer) and no colour filter (put the colour in the query). Namespace
`enjoei`, 9 endpoints: `search`, `category`, `categories`, `product`, `shop`,
`shop_listings`, `shop_sold`, `shop_reviews`, `suggestions`. Credits: 1 credit
each. `credits_used` in the response is what was charged. The request timeout
is raised to at least 240s. See the [Enjoei API
page](https://scavio.dev/enjoei-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/enjoei-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
enj = client.enjoei
res = enj.search("vestido farm")["data"]
print(res["total"], res["total_capped"], res["has_more"])
for it in res["items"][:5]:
    print(it["id"], it["title"], it["price"], it["original_price"], it["condition"], it["size"], it["shipping"]["free"])
more = enj.search("vestido farm", cursor=res["next_cursor"])["data"]
item = enj.product("153252795")["data"]
print(item["title"], item["price"], item["list_price"], item["offer"]["min_price"], item["installments_text"])
shop = enj.shop("utstore")["data"]
print(shop["counters"]["sold"], shop["rating"], shop["review_count"], shop["average_shipping_time"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 147. Brazil cash-and-carry -- Atacadao store prices, quantity tiers, stores and flyers

Atacadao (atacadao.com.br, the Brazilian cash-and-carry wholesale chain of
Grupo Carrefour Brasil): keyword search and category listings at the store you
choose (up to 100 a page, 8 sorts, filtered by category, brand, price,
collection and any facet) with the unit price, every quantity tier (the price
drops at 3+ or 6+ units, for example), the case size and the bulk unit price;
one product by sku, EAN, product id, slug or link, priced at one store; the
filter values with the store's own counts; search suggestions and top
searches; the department tree; pickup stores near a CEP (a Brazilian postal
code) or a point; the store directory by state and city with hours and
services; one store in full; and a store's current flyers (linked as PDFs, not
opened). Without a store_id, prices are those of the site's default store
(Vila Maria, Sao Paulo; priced_store_id says which). Prices in BRL; no stock
units, reviews or price history, and the business (CNPJ) channel is not
covered. Namespace `atacadao`, 10 endpoints: `search`, `category`, `product`,
`stores_near`, `stores`, `store`, `flyers`, `facets`, `suggestions`,
`categories`. Credits: 1 credit each. `credits_used` in the response is what
was charged. The request timeout is raised to at least 240s. See the [Atacadao
API
page](https://scavio.dev/atacadao-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/atacadao-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
atc = client.atacadao
res = atc.search("arroz", store_id="atacadaobr340")["data"]
print(res["total"], res["priced_store_id"])
for it in res["items"][:5]:
    print(it["sku"], it["name"], it["price"], it["bulk_unit_price"], it["units_per_box"])
    for t in it["price_tiers"]:
        print("  ", t["min_quantity"], t["unit_price"])
item = atc.product(ean="7896079431158", store_id="atacadaobr340")["data"]
print(item["name"], item["available_at_store"], item["price"], item["price_tiers"])
near = atc.stores_near("01310-100")["data"]
for st in near["stores"][:5]:
    print(st["store_id"], st["name"], st["distance_km"], st["address"]["city"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 148. Brazil grocery and marketplace -- Carrefour Brasil regional prices, sellers, delivery and coupons

Carrefour Brasil (carrefour.com.br: the Mercado grocery site and the www
marketplace, chosen with site): keyword or EAN search, category and collection
listings (15 a page, up to 50 pages, 8 sorts, facet filters and a price range)
with the price, list price, single-payment price, discount, seller and
availability flag; one product with every seller's offer, payment-method
prices (such as the Carrefour card or Pix, Brazil's instant payment),
promotions, specs and variants; delivery and pickup options for one item to a
CEP (a Brazilian postal code); the pickup stores by state and city; search
suggestions and top searches; the coupon page; and the department menu. On
Mercado a CEP or store gives that region's prices and assortment, otherwise
the site's default prices; www prices are national. Prices in BRL;
availability flags, not unit counts. Separate from the `carrefour` namespace
(Carrefour France). Namespace `carrefourbr`, 9 endpoints: `search`,
`category`, `collection`, `product`, `delivery`, `stores`, `suggestions`,
`coupons`, `categories`. Credits: 1 credit each. `credits_used` in the
response is what was charged. The request timeout is raised to at least 240s.
See the [Carrefour Brasil API
page](https://scavio.dev/carrefourbr-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/carrefourbr-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
cbr = client.carrefourbr
res = cbr.search("arroz", cep="01310-100")["data"]
print(res["total"], res["price_scope"], res["region"]["cep"])
for it in res["items"][:5]:
    print(it["item_id"], it["name"], it["price"], it["list_price"], it["spot_price"], it["discount_percent"], it["seller"]["name"])
item = cbr.product("1972")["data"]
print(item["name"], item["ean"], item["price"], item["price_scope"])
for o in item["payment_offers"]:
    print(o["name"], o["discount_percent"], o["price"])
dl = cbr.delivery("1972", "01310-100")["data"]
for o in dl["options"]:
    print(o["channel"], o["name"], o["price"], o["estimate"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 149. Brazil PC parts -- Terabyteshop card and Pix prices, deals, coupons and the PC builder

Terabyteshop (terabyteshop.com.br, Brazil's PC-parts store): keyword search
(up to 100 a page; the site's search ignores sorting, so Scavio sorts the
returned page) and category, brand and deal listings (black_friday, open_box
or free_shipping; 30 a page, in the site's order or by price, filtered by
sub-category and spec attributes) with the card price, the Pix price (Pix is
Brazil's instant payment), the list price, installments, units sold and the
running offer; one product with every card plan, warranty, specs, the running
deal's units left and the 5 newest reviews; a product's reviews, 5 a page (no
reviewer names); the active coupons, one category's coupons or one code with
the products it covers; the top search terms; and the Full Custom PC builder:
its platforms, each platform's component groups and each group's options with
availability per distribution center (builder prices are the builder's own and
can differ from the product page). Prices in BRL; no shipping quotes, stores
or stock unit counts (availability flags, units sold and a deal's units left
instead). Namespace `terabyte`, 9 endpoints: `search`, `product`, `reviews`,
`category`, `brand`, `deals`, `coupons`, `trending_searches`, `pc_builder`.
Credits: 1 credit each. `credits_used` in the response is what was charged.
The request timeout is raised to at least 240s. See the [Terabyteshop API
page](https://scavio.dev/terabyte-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/terabyte-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
tb = client.terabyte
res = tb.search("rtx 5060")["data"]
print(res["total"], res["total_pages"], res["has_more"])
for it in res["items"][:5]:
    print(it["product_id"], it["name"], it["price"], it["pix_price"], it["list_price"], it["units_sold"], it["available"])
item = tb.product("41251")["data"]
print(item["name"], item["price"], item["pix_price"], item["installment"]["count"], item["installment"]["amount"])
print(item["offer"]["campaign"], item["offer"]["units_left"], item["availability"])
opts = tb.pc_builder(platform_id="18613", group_id="21065")["data"]
for o in opts["options"]:
    print(o["product_id"], o["name"], o["pix_price"], [(dc["distribution_center"], dc["available"]) for dc in o["availability_by_distribution_center"]])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 150. Brazil pet supplies -- Cobasi prices per size, subscription prices, pickup and delivery by CEP

Cobasi (cobasi.com.br, the Brazilian pet store of Grupo Petz Cobasi): keyword
search, category, brand and deals listings (20 a page, up to page 50; search
narrowed by any facet such as brand, size, age or flavour) with the price, the
regular price and every SKU (size); one product with each SKU's EAN, price,
installments and price per kg, plus the subscription (Compra Programada) price
and frequencies only when the product can be subscribed; reviews and shopper
questions with Cobasi's answers, 4 a page (no reviewer or asker names); pickup
and delivery for one SKU at a CEP (a Brazilian postal code): the nearby stores
that can hand it over and the delivery options with cost and time; search
suggestions; the store directory (about 250 stores) by state and city; and one
store's hours and services. Prices in BRL; availability is a pickup / delivery
flag, not a unit count; no Pix prices, per-store prices or marketplace
sellers. Namespace `cobasi`, 11 endpoints: `search`, `category`, `brand`,
`deals`, `product`, `reviews`, `questions`, `availability`, `suggestions`,
`stores`, `store`. Credits: 1 credit each. `credits_used` in the response is
what was charged. The request timeout is raised to at least 240s. See the
[Cobasi API
page](https://scavio.dev/cobasi-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/cobasi-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
cob = client.cobasi
res = cob.search("ração golden")["data"]
print(res["total"], res["total_pages"])
for it in res["items"][:5]:
    print(it["product_id"], it["name"], it["price"], it["list_price"], [s["name"] for s in it["skus"]])
item = cob.product("3934097")["data"]
for s in item["skus"]:
    print(s["sku_id"], s["name"], s["price"], s["list_price"], s["can_subscribe"], s["subscription_price"], s["price_per_measure"])
av = cob.availability("934097", "01310-100")["data"]
print(av["pickup"]["available"], av["pickup"]["store_count"])
for o in av["delivery"]:
    print(o["name"], o["price"], o["estimate"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 151. Brazil sporting goods -- Netshoes prices per size, every seller's offer, online stock and shipping by CEP

Netshoes (netshoes.com.br, Brazil's sporting-goods store, part of Magalu):
keyword search (100 a page) and list pages (45 a page; tenis-black-friday by
default) in the site's 7 sorts, filtered by any facet and a price range; one
product with every size's sku, EAN, card price, Pix price (Pix is Brazil's
instant payment; set where a Pix promotion applies) and every seller's offer;
every seller's offer for one size; the online stock count for one size and
seller (not a store count); delivery options for one size to a CEP (a
Brazilian postal code); reviews, 13 a page, by stars or with photos, and
shopper questions (no reviewer or asker names); the daily deal (Barato do Dia;
it carries no prices, send a product_id to product); a marketplace seller's
company details and rating; and the popular searches. The product price can
differ by a few reais from the buy-box price that shipping and inventory
return (the site refreshes it when the page opens). Prices in BRL. Namespace
`netshoes`, 11 endpoints: `search`, `list`, `product`, `offers`, `inventory`,
`shipping`, `reviews`, `questions`, `daily_deal`, `seller`,
`popular_searches`. Credits: 1 credit each. `credits_used` in the response is
what was charged. The request timeout is raised to at least 240s. See the
[Netshoes API
page](https://scavio.dev/netshoes-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/netshoes-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ns = client.netshoes
res = ns.search("tenis corrida")["data"]
print(res["total"], res["total_capped"], res["has_more"])
for it in res["items"][:5]:
    print(it["product_id"], it["name"], it["brand"], it["price"], it["list_price"], it["discount_percent"])
item = ns.product("FBA-82XQ-006")["data"]
for s in item["sizes"]:
    print(s["sku"], s["size"], s["available"], s["price"], s["pix_price"], s["offer_count"])
inv = ns.inventory("FBA-82XQ-006-38")["data"]
print(inv["quantity"], inv["in_stock"], inv["seller"]["name"])
ship = ns.shipping("FBA-82XQ-006-38", "01310-100")["data"]
for o in ship["options"]:
    print(o["type"], o["cost"], o["free"], o["min_days"], o["max_days"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 152. Brazil used and new books -- Estante Virtual copies and prices, ISBN lookup, sebos and shipping by CEP

Estante Virtual (estantevirtual.com.br, Brazil's used and new book
marketplace, part of Magalu): keyword search, category and list pages (44 a
page in the site's 6 sorts, filtered by used / new, author, publisher, year,
seller city, price and more) with each book's lowest price and used and new
copy counts; the book for an ISBN-10 or ISBN-13; one book with its
lowest-priced used and new copy and its reviews (no reviewer names); every
copy of a book on sale (up to 50 a page, by price, with the seller's own
condition notes; sellers adds each copy's seller); one copy; the delivery
quote for a copy to a CEP (a Brazilian postal code); a sebo or bookseller
(shop name, seller_type private or business, city and state only, rating and a
page of its catalogue), its catalogue and its buyer reviews; and the seller
directory by state and city. Prices in BRL; no search suggestions, questions,
stores, was price or Pix prices. Namespace `estantevirtual`, 12 endpoints:
`search`, `isbn`, `book`, `copies`, `copy`, `shipping`, `seller`,
`seller_books`, `seller_reviews`, `sellers`, `category`, `list`. Credits: 1
credit each; `copies` with `sellers` ceil((1 + copies) / 5) (10 copies = 3).
`credits_used` in the response is what was charged. The request timeout is
raised to at least 240s. See the [Estante Virtual API
page](https://scavio.dev/estantevirtual-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/estantevirtual-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ev = client.estantevirtual
res = ev.search("dom casmurro")["data"]
print(res["total"], res["total_pages"])
for it in res["items"][:5]:
    print(it["kind"], it["book_id"], it["title"], it["author"], it["lowest_price"], it["copies"]["used"], it["copies"]["new"])
hit = ev.isbn("9788535914849")["data"]
print(hit["book"]["book_id"], hit["book"]["lowest_price"], hit["listing_count"])
cp = ev.copies("017-4778-000-BK", condition="used", page_size=10)["data"]
print(cp["total"], cp["total_pages"])
for c in cp["items"]:
    print(c["copy_id"], c["price"], c["year"], c["has_invoice"], c["condition_notes"])
quote = ev.shipping("01310-100", copy_id="GME-2437-000")["data"]
for o in quote["options"]:
    print(o["service"], o["cost"], o["min_days"], o["max_days"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 153. Brazil fashion -- C&A Brasil prices per size, delivery quotes and pickup points by CEP

C&A Brasil (cea.com.br, the Brazilian arm of the C&A fashion chain): keyword
search, category, brand (the site's Marcas filter: C&A labels such as Clock
House or Yessica, and partner brands) and promotion collection listings (24 a
page, up to 50 pages deep, in the site's 8 sorts) with the lowest in-stock
price, the list price, the Pix price (Pix is Brazil's instant payment), the
best installment plan and every size with its own price and available_quantity
(the site's capped figure: a round 100, 10000 or 99999 means plenty, 0 none);
the filter values with product counts; search suggestions and top searches;
the department tree; one product by product id, size sku, slug or link with
each payment method's longest plan (e.g. C&A Pay), every size's seller and the
specifications; the delivery quote for one size at a CEP (a Brazilian postal
code): the delivery options with price and estimate, and the stores near the
CEP that can hand that size over; and the pickup points near a CEP, which
include third-party pickup lockers and counters (Clique Retire) next to the
C&A stores; and one product's customer reviews by product id, as the product
page shows them (up to 100 a page, newest or most helpful, positive, negative,
with photos or one star rating), with the star histogram, the size and colour
bought, fit answers, photos and the store's reply (reviewer names are never
returned; reviews can lag the page by up to 4 hours). Prices in BRL; promotion
collections are given by id only; no EAN or store unit counts. Namespace
`cea`, 11 endpoints: `search`, `category`, `brand`, `deals`, `facets`,
`suggestions`, `categories`, `product`, `shipping`, `stores`, `reviews`. Credits: 1 credit each. `credits_used` in the
response is what was charged. The request timeout is raised to at least 240s.
See the [C&A Brasil API
page](https://scavio.dev/cea-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/cea-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
cea = client.cea
res = cea.search("vestido")["data"]
print(res["total"], res["total_pages"], res["has_more"])
for it in res["items"][:5]:
    print(it["product_id"], it["name"], it["price"], it["list_price"], it["pix_price"], [(s["size"], s["available_quantity"]) for s in it["sizes"]])
item = cea.product("4536055")["data"]
print(item["name"], item["best_installment"]["payment_system"], item["best_installment"]["count"], item["best_installment"]["value"])
for s in item["sizes"]:
    print(s["sku"], s["size"], s["available"], s["price"], s["seller"]["name"])
ship = cea.shipping("6493983", "01310100")["data"]
for o in ship["delivery_options"]:
    print(o["name"], o["price"], o["estimate"])
for st in ship["pickup_stores"]:
    print(st["name"], st["distance_km"], st["estimate"])
rv = cea.reviews("3700395", filter="negative")["data"]
print(rv["rating"]["average"], rv["rating"]["histogram"], rv["review_counts"]["negative"])
for r in rv["reviews"]:
    print(r["rating"], r["date"], r["purchase_date"], r["attributes"], r["purchased"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 154. Brazil fashion -- Lojas Renner prices, stock levels, store card installments and stores by CEP

Lojas Renner (lojasrenner.com.br, the Brazilian fashion retailer): keyword
search, category and product lists (by default the list of every discounted
product; 48 a page, pages 1-200, in the site's 8 sorts, filtered by refinement
ids for category, seller, brand, size, colour, gender and the states with
stock) with the price, the list price, the installment, the stock level (the
unit count the site lists for the product), the units sold in the last 15 days
as the site lists them and the seller (Lojas Renner or a partner store); one
product with the Cartão Renner plan next to other cards, the aggregate rating
and each size's availability flags (flags, not unit counts); price and stock
flags for one size; and the stores for a CEP's (a Brazilian postal code) city
or region (stores outside the CEP's state that the site returns are left out
and reported in a note); and one product's customer reviews by product id or
link, as the product page shows them (up to 100 a page, newest or most
helpful, positive, negative, with photos or one star rating), with size and
fit answers, photos and the store's reply (the store's average and count, no
star histogram; reviewer names are never returned; reviews can lag the page by
up to 4 hours). Prices in BRL; listings are slow at the source (usually 30-200
s); no shipping quotes or search suggestions. Namespace `renner`, 7 endpoints:
`search`, `category`, `deals`, `product`, `sku_price`, `stores`, `reviews`. Credits: 1 credit each. `credits_used` in the response
is what was charged. The request timeout is raised to at least 300s. See the
[Lojas Renner API
page](https://scavio.dev/renner-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/renner-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
rn = client.renner
res = rn.search("camiseta")["data"]
print(res["total"], res["total_pages"], res["has_more"])
for it in res["items"][:5]:
    print(it["product_id"], it["name"], it["price"], it["list_price"], it["stock_level"], it["sold_last_15_days"], it["seller"])
item = rn.product("931758127")["data"]
print(item["price"], item["installments"]["store_card"], item["installments"]["credit_card"], item["rating"], item["review_count"])
for s in item["sizes"]:
    print(s["size"], s["sku"], s["available"], s["omni_stock"])
one = rn.sku_price("931758135", product_id="931758127")["data"]
print(one["size"], one["price"], one["list_price"], one["available"], one["max_quantity"])
rv = rn.reviews("846044605", sort="most_helpful")["data"]
print(rv["total"], rv["rating"]["average"], rv["rating"]["count"], rv["has_more"])
for r in rv["reviews"]:
    print(r["rating"], r["date"], r["recommends"], r["helpful_votes"], len(r["photos"]))
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 155. Brazil PC parts -- Pichau card and Pix prices, deals with units left, benchmarks and coupons

Pichau (pichau.com.br, Brazil's PC-parts store): keyword search, category,
brand and deal listings (black_friday, open_box or another campaign by slug;
36 a page, in the site's order, by price or by name, filtered by the listing's
own facets) with the card price, the Pix price (Pix is Brazil's instant
payment), the list price, installments, stock status, the running offer's end
time, units left and units sold, EAN and warranty (a keyword the site sends to
one of its categories returns that category's grid, with redirected_to); one
product with specs, MPN, EAN, NCM and the distribution center; the live
product page (slower, usually 30-160 s) with the live offer, the benchmark FPS
the site shows on PCs and a prebuilt PC's or kit's component list; reviews, 10
a page, by stars or with photos and videos (no reviewer names); every card
plan (Pichau discounts short card plans too); the active and upcoming coupons;
the category menu; and the search box suggestions (also 30-160 s). Prices in
BRL; no shipping quotes, stores, stock unit counts or PC builder. Namespace
`pichau`, 11 endpoints: `search`, `category`, `brand`, `deals`, `product`,
`product_live`, `reviews`, `installments`, `coupons`, `categories`,
`suggestions`. Credits: 1 credit each. `credits_used` in the response is what
was charged. The request timeout is raised to at least 240s. See the [Pichau
API
page](https://scavio.dev/pichau-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/pichau-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
pc = client.pichau
res = pc.search("rtx 5060")["data"]
print(res["total"], res["total_pages"], res["redirected_to"])
for it in res["items"][:5]:
    print(it["product_id"], it["name"], it["price"], it["pix_price"], it["list_price"], it["stock_status"], it["ean"])
item = pc.product("placa-de-video-inno3d-geforce-rtx-5060-twin-x2-8gb-gddr7-128-bit-n50602-08d7-195071n-nac")["data"]
print(item["name"], item["pix_price"], item["offer"]["ends_at"], item["offer"]["units_left"], item["offer"]["units_sold"])
live = pc.product_live("pc-gamer-pichau-isis-vi-amd-ryzen-5-5500-geforce-rtx-5060-8gb-16gb-ddr4-ssd-m-2-480gb-57268")["data"]
print(live["benchmark"]["overall_score"], [(g["title"], g["full_hd_fps"]) for g in live["benchmark"]["games"]])
for c in live["components"]:
    print(c["group"], c["choice_count"], c["selected"] and c["selected"]["name"])
plans = pc.installments(product_id=61004, price=3717.64)["data"]
for p in plans["installments"]:
    print(p["count"], p["amount"], p["total"], p["discount_percent"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 156. Brazil fashion marketplace -- Dafiti prices, units per size, delivery type and partner stores

Dafiti (dafiti.com.br, the Brazilian fashion marketplace): keyword search (the
site matches loosely, so a search with no close match can still list related
products), department or category, brand and outlet listings (48 a page plus
the site's sponsored slots, in the site's 5 sorts) with the price, the list
price, the Pix price where the site shows one, the card price, the most
installments and whether a partner store sells it; one product by product_id,
sku or link with the seller by store name, the specs and every size with units
(exact from 0 to 10; above that the site gives more than 10, not a count) and
the delivery type (Dafiti's own stock, a partner store's stock delivered by
Dafiti, or sent by the partner store); and every size of one sku, faster than
product, for a stock check; and one product's customer reviews by sku (or
product_id or link, slower), as the product page shows them (up to 100 a page,
newest or most helpful, positive, negative, with photos or one star rating),
with the star histogram, size and comfort answers, photos and the store's
reply (reviewer names are never returned; reviews can lag the page by up to 4
hours). Prices in BRL; no shipping quotes or search suggestions. Namespace
`dafiti`, 7 endpoints: `search`, `category`, `brand`, `deals`, `product`,
`sizes`, `reviews`. Credits: 1 credit each. `credits_used`
in the response is what was charged. The request timeout is raised to at least
240s. See the [Dafiti API
page](https://scavio.dev/dafiti-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/dafiti-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
df = client.dafiti
res = df.search("vestido")["data"]
print(res["total"], res["total_pages"], res["sponsored_count"])
for it in res["items"][:5]:
    print(it["sku"], it["name"], it["brand"], it["price"], it["list_price"], it["card_price"], it["marketplace"])
item = df.product("15221282")["data"]
print(item["availability"], item["price"], item["pix_price"], item["seller"]["store_name"])
for s in item["sizes"]:
    print(s["size"], s["sku"], s["units"], s["more_than_10"], s["delivery_type"])
sz = df.sizes("AS296SCU17ARY")["data"]
print(sz["size_count"], sz["sizes_in_stock"])
rv = df.reviews("SA232SHF08PKSX", rating=1)["data"]
print(rv["rating"]["histogram"], rv["review_counts"])
for r in rv["reviews"]:
    print(r["rating"], r["title"], r["date"], r["store_reply"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 157. Brazil fashion -- Riachuelo prices, sold-out flags and units per size, campaign deals and reviews

Riachuelo (riachuelo.com.br, the Brazilian fashion retailer): keyword search,
category and campaign listings (24 a page, pages 1-500, in the site's 6 sorts,
filtered by the listing's own filters for size, colour, gender, subcategory,
brand and category group) with the price, the list price, the discount, the
promotion tag, the seller and every colour and size with its sold-out flag and
units, as the listing card carries them (the search total includes sold-out
products); by default the deals listing is a department's Black Friday page (a
seasonal page, so it changes or ends with the campaign), or any other campaign
page by path; and one product by sku or link with composition, attributes, the
rating summary and the reviews the product page itself shows (no reviewer
names). Prices in BRL; the product page lists no stock per size, and there are
no shipping quotes, store stock or search suggestions. Namespace `riachuelo`,
4 endpoints: `search`, `category`, `deals`, `product`. Credits: 1 credit each.
`credits_used` in the response is what was charged. The request timeout is
raised to at least 180s (300s on `search`). See the [Riachuelo API
page](https://scavio.dev/riachuelo-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/riachuelo-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
rc = client.riachuelo
res = rc.search("vestido")["data"]
print(res["total"], res["total_pages"], res["has_more"])
for it in res["items"][:5]:
    print(it["sku"], it["name"], it["price"], it["list_price"], it["sold_out"], [(v["size"], v["units"]) for v in it["variations"]])
item = rc.product("16519710")["data"]
print(item["name"], item["price"], item["list_price"], item["availability"], item["rating"]["average"], item["rating"]["count"])
for r in item["reviews"]:
    print(r["rating"], r["size"], r["date"], r["text"])
deals = rc.deals(department="masculino")["data"]
print(deals["campaign"], deals["total"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 158. Brazil pet store -- Petz prices, subscription and Clubz member prices, stock units and stores

Petz (petz.com.br, the Brazilian pet store of Grupo Petz Cobasi): keyword
search, category, brand and deals listings (the Promoções page or one of its
themed collections, with no validity dates published; 20 a page, pages 1-50,
by relevance, price or newest; a search counts at most 1,000 products) with
the price, the list price, the Assinatura Petz subscription price, the Clubz
loyalty member price, stock_units (capped at 100, with stock_capped) and every
size or variant with its own price; one product by product_id or link with
specs, the rating summary, the 3 latest reviews (no reviewer names) and each
variant's prices and stock; and the store directory, about 270 stores with
address, phone, hours and whether online orders can be picked up there,
narrowed by state and city, plus one store by slug or link. Prices in BRL; no
per-store stock or prices, prices by CEP, review paging, search suggestions,
Pix prices, installments or shipping. Namespace `petz`, 7 endpoints: `search`,
`category`, `brand`, `deals`, `product`, `stores`, `store`. Credits: 1 credit
each. `credits_used` in the response is what was charged. The request timeout
is raised to at least 300s. See the [Petz API
page](https://scavio.dev/petz-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/petz-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
pz = client.petz
res = pz.search("ração golden")["data"]
print(res["total"], res["total_capped"], res["total_pages"])
for it in res["items"][:5]:
    print(it["product_id"], it["name"], it["price"], it["subscription_price"], (it["clubz"] or {}).get("price"), it["stock_units"], it["stock_capped"])
item = pz.product("191628")["data"]
print(item["name"], item["price"], item["list_price"], item["rating"]["average"], item["rating"]["count"])
for v in item["variations"]:
    print(v["name"], v["price"], v["subscription_price"], v["stock_units"], v["available"])
stores = pz.stores(state="SP")["data"]
for st in stores["stores"][:5]:
    print(st["name"], st["address"]["city"], st["pickup"], st["hours"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 159. US industrial supply -- Global Industrial pack and per-piece prices, quantity breaks and clearance

Global Industrial (globalindustrial.com, the US industrial-equipment and MRO
supplier; Global Industrial Canada at globalindustrial.ca with `market="ca"`,
prices in CAD): keyword, item number or part number search (up to 42 products
with the full total, optionally one brand; a keyword can land on a category or
a product page, and `landed_on` says which), a category by path (a leaf
category lists its products by product group), one brand's products, one
product by link, slug, item number or manufacturer part number, and the
clearance section. Every item carries the price of one selling unit, the pieces
in it, the per-piece unit price and the site's quantity breaks; a MAP-priced
item shows no price on the page ("See price in cart"), so its price fields are
null and `map_pricing` is true. `msrp` is not shown on the page and can sit
below the price. Results come in the site's own order (no sort), and reviews
and questions are not included. Namespace `globalindustrial`, 5 endpoints:
`search`, `category`, `brand`, `product`, `clearance`. Credits: 1 credit each.
`credits_used` in the response is what was charged. The request timeout is
raised to at least 180s. See the [Global Industrial API
page](https://scavio.dev/globalindustrial-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/globalindustrial-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
gi = client.globalindustrial
res = gi.search("nitrile gloves")["data"]
print(res["landed_on"], res["total"], res["count"])
for it in res["items"][:5]:
    print(it["item_number"], it["name"], it["price"], it["package_quantity"], it["unit_price"], it["price_type"], it["availability"])
item = gi.product("652508")["data"]
print(item["name"], item["price"], item["unit_price"], item["map_pricing"])
for qb in item["quantity_breaks"]:
    print(qb["qty_start"], qb["qty_end"], qb["unit_price"], qb["package_price"])
ca = gi.product("652508", market="ca")["data"]
print(ca["currency"], ca["price"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 160. US metalworking and MRO -- MSC Industrial Supply prices per quantity, unit prices, clearance and locations

MSC Industrial Supply (mscdirect.com, the US metalworking and MRO distributor):
keyword, manufacturer part number or MSC# search and a category by navid (24 a
page, up to page 400, in MSC's 6 sorts) with the price as MSC shows it, the
quantity it is for (each, or per 100), a unit price computed by Scavio, the
minimum order quantity and the order multiple; one product by MSC# or link
with specifications, documents, compliance notices and the alternates MSC
lists; the Clearance Specials or Web Specials list; and MSC's distribution,
inventory and service locations (not pickup stores) with their published
business phone numbers, narrowed by type, state and country. Prices in USD as
shown to a visitor who is not signed in; review text, account pricing and
per-branch stock are not returned. Namespace `msc`, 5 endpoints: `search`,
`category`, `product`, `clearance`, `locations`. Credits: 5 credits each.
`credits_used` in the response is what was charged. Calls usually take 4 to
30 seconds; the request timeout is raised to at least 300s on `search`,
`category` and `product`, 180s on `clearance` and `locations`. See the [MSC Industrial Supply
API page](https://scavio.dev/msc-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/msc-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
msc = client.msc
res = msc.search("drill bit", sort="price")["data"]
print(res["total"], res["total_pages"], res["has_more"])
for it in res["items"][:5]:
    print(it["msc_number"], it["name"], it["price_text"], it["unit_price"], it["minimum_order_quantity"], it["order_multiple"])
item = msc.product("00647354")["data"]
print(item["name"], item["price"], item["price_per_quantity"], item["unit_price"], item["availability"])
locs = msc.locations(state="PA")["data"]
for loc in locs["locations"]:
    print(loc["name"], loc["types"], loc["address"]["city"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 161. US industrial supply -- Zoro unit and order-multiple prices, availability and review summaries

Zoro (zoro.com, the US online industrial and business supply store, part of
Grainger): keyword, part number or Zoro number search, a category, and one
brand's products (36 a page, up to page 100, in Zoro's order) with the price
of one selling unit, the pieces in it and the order-multiple price, labelled
as given by the page or computed; one product by Zoro number or link with
specifications, documents, variants and shipping restrictions; its
availability as the product page shows it (status and delivery estimate;
Zoro shows no unit counts); and its reviews, the rating summary and the first
5 reviews the page shows, newest first, without reviewer names. Prices in USD;
search suggestions and filters are not returned. Namespace `zoro`, 6
endpoints: `search`, `category`, `brand`, `product`, `availability`,
`reviews`. Credits: 1 credit each. `credits_used` in the response is what was
charged. The request timeout is raised to at least 180s (240s on
`availability` and `reviews`, which are slower). See the [Zoro API
page](https://scavio.dev/zoro-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/zoro-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
zo = client.zoro
res = zo.search("3m n95 respirator")["data"]
print(res["total"], res["total_pages"], res["redirected_to"])
for it in res["items"][:5]:
    print(it["zoro_no"], it["name"], it["unit_price"], it["price_unit"], it["package_qty"], it["order_multiple_price"], it["order_multiple_price_source"])
item = zo.product("G2426514")["data"]
print(item["name"], item["mfr_no"], item["unit_price"], item["availability"])
av = zo.availability("G2426514")["data"]
print(av["status"], av["delivery_estimate"], av["orderable"])
rv = zo.reviews("G2426514")["data"]
print(rv["average_rating"], rv["review_count"], rv["rating_histogram"])
for r in rv["reviews"]:
    print(r["rating"], r["headline"], r["created_at"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 162. US liquidation -- B-Stock open lots, current bids, retail value and manifest previews

B-Stock (bstock.com, the liquidation marketplace where retailers sell returns
and overstock): search the open lots by keyword, storefront, category,
condition, inventory type, buying format, region, shipment type and
manufacturer (up to 200 a call, paged with offset); one lot with its auction
state, current bid, next minimum bid, the seller's stated retail value, units,
pallets, shipping and the public manifest preview (the first 10 rows and the
total; the full manifest needs a signed-in buyer account); the storefronts
with open listings; and the search filters with their counts. Open listings
only: closed and sold lots are not available. Amounts are in each listing's
currency (USD, EUR or GBP). No bidder data. Namespace `bstock`, 4 endpoints:
`search`, `lot`, `storefronts`, `filters`. Credits: 1 credit each.
`credits_used` in the response is what was charged. The request timeout is
raised to at least 180s. See the [B-Stock API
page](https://scavio.dev/bstock-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/bstock-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
bs = client.bstock
res = bs.search(q="laptop")["data"]
print(res["total"], res["has_more"])
for it in res["listings"][:5]:
    print(it["listing_id"], it["title"], it["current_bid"], it["bids"], it["retail_value"], it["units"], it["end_time"])
lot = bs.lot("6b05cd6821e9e20881d2a998")["data"]
print(lot["title"], lot["auction"]["current_bid"], lot["auction"]["next_minimum_bid"], lot["retail_value"], lot["units"])
print(lot["manifest"]["items_total"], [(r["description"], r["quantity"], r["unit_retail"]) for r in lot["manifest"]["preview"][:3]])
for sf in bs.storefronts()["data"]["storefronts"][:5]:
    print(sf["name"], sf["open_listings"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 163. US industrial supply -- McMaster-Carr pack and per-piece prices, specs and catalogue pages

McMaster-Carr (mcmaster.com, the US industrial-supply catalog), United States,
prices in USD: one part by McMaster-Carr part number or link with the price
for one order unit, the pack price and the per-piece price labelled, quantity
breaks, the delivery promise the page shows, specifications and compliance; a
keyword or category page with the part-number rows (price, price basis Pkg. or
Each, per-piece price, specs), the product families with their counts and
slugs, and the facets; and the top-level categories. McMaster-Carr sells under
its own part numbers: no manufacturer part numbers, UPCs, reviews, stores or
deals. Large families can be slow (up to about 3 minutes): narrow them with a
category slug. A part number the site does not know is an unbilled error after
about 2 minutes. Namespace `mcmaster`, 3 endpoints: `product`, `search`,
`categories`. Credits: 1 credit each. `credits_used` in the response is what
was charged. The request timeout is raised to at least 180s (300s on
`search`). See the [McMaster-Carr API
page](https://scavio.dev/mcmaster-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/mcmaster-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
mc = client.mcmaster
part = mc.product("91251A540")["data"]
print(part["title"], part["unit_of_measure"], part["package_price"], part["unit_price"], part["delivery_message"])
res = mc.search("hose clamps", per_page=10)["data"]
print(res["heading"], res["total"], res["rows_on_page"], res["has_more"])
for it in res["items"]:
    print(it["part_number"], it["price"], it["price_basis"], it["package_quantity"], it["unit_price"])
for fam in res["product_families"][:5]:
    print(fam["name"], fam["product_count"], fam["slug"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 164. US and Canada beauty supply -- Sally Beauty prices, online units, store stock and CosmoProf catalogue

Sally Beauty (sallybeauty.com, the US and Canadian beauty supply chain) and
CosmoProf (its professional beauty distributor), chosen by `site` (`sally-us`,
`sally-ca`, `cosmoprof-us`, `cosmoprof-ca`): keyword search, category and
clearance listings (24 a page, sorted and filtered by facet or price), one
product with price, regular price, promotions, sizes and the exact online
units, the exact units per Sally Beauty store near a ZIP or postal code, store
locations, the search box suggestions, the brand directory, and reviews (the
first 8 with the totals and questions, no reviewer names). CosmoProf prices,
availability and store stock are for licensed professionals, so they are null;
store stock and reviews are Sally Beauty only. Sally Beauty UK and Ireland are
not covered. Namespace `sallybeauty`, 9 endpoints: `search`, `category`,
`clearance`, `product`, `stores`, `store_stock`, `suggestions`, `brands`,
`reviews`. Credits: 1 credit each. `credits_used` in the response is what was
charged. The request timeout is raised to at least 180s (240s on `reviews`).
See the [Sally Beauty API
page](https://scavio.dev/sallybeauty-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/sallybeauty-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
sb = client.sallybeauty
res = sb.search("purple shampoo")["data"]
print(res["total"], res["total_pages"])
for it in res["items"][:5]:
    print(it["product_id"], it["name"], it["brand"], it["price"], it["price_min"], it["price_max"], it["rating"])
item = sb.product("SBS-302313")["data"]
print(item["name"], item["price"], item["list_price"], item["availability"]["online_units"])
stock = sb.store_stock("SBS-302313", postal_code="90012")["data"]
for st in stock["stores"][:5]:
    print(st["name"], st["distance_miles"], st["stock"]["units"])
rv = sb.reviews("SBS-345331")["data"]
print(rv["average_rating"], rv["total_reviews"], [r["rating"] for r in rv["reviews"]])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 165. US liquidation auctions -- Liquidation.com open lots, manifests and a seller's closed lots

Liquidation.com (liquidation.com, the US online liquidation auction site of
Liquidity Services): search the open auctions by keyword, category, lot size,
condition, US region, auction type and seller (at least one), sorted by close
time, current bid, items or title; one open auction with the current and
minimum bid, buyer's premium, quantity, condition, shipping terms and the
seller's handle and statistics; the item manifest with its columns as the
seller lists them (price columns keep the seller's label); and a seller's
closed auctions with their final bids (the site shows no close date and
ignores keywords on closed lots). Amounts in USD, or CAD for lots in the
Brampton, ON warehouse. Bidder identities are never returned. Namespace
`liquidation`, 4 endpoints: `search`, `lot`, `manifest`, `closed`. Credits: 1
credit each. `credits_used` in the response is what was charged. The request
timeout is raised to at least 180s. See the [Liquidation.com API
page](https://scavio.dev/liquidation-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/liquidation-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
lq = client.liquidation
res = lq.search(q="laptop")["data"]
print(res["total"], res["has_more"])
for it in res["results"][:5]:
    print(it["id"], it["title"], it["seller"], it["current_bid"], it["bids"], it["est_retail"], it["closes_at"])
lot = lq.lot("21648824")["data"]
print(lot["title"], lot["current_bid"], lot["minimum_bid"], lot["buyers_premium_pct"], lot["quantity"], lot["seller"]["handle"])
man = lq.manifest("21648824")["data"]
print([c["header"] for c in man["columns"]], man["row_count"])
closed = lq.closed("Titan Electronics")["data"]
for it in closed["results"][:5]:
    print(it["title"], it["final_bid"], it["bids"], it["est_retail"])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 166. US plumbing and HVAC distribution -- Ferguson products, prices and specs

Ferguson (ferguson.com, the US plumbing, HVAC and waterworks distributor), US
only, prices in USD as shown to a visitor who is not signed in: keyword search
and category listings (24 a page, best match or best selling) with item
numbers, Ferguson and manufacturer part numbers, brands, ratings and shipping
flags, and one product by item number or link with the price, list price,
price per unit, package quantities, variants, specs, certifications and
documents. Search and category results carry no prices: the product endpoint
has them. Items Ferguson prices for signed-in customers only answer price null
with a note. Ferguson prices by region, so the same item can read a different
price on another read. No store stock, reviews or questions. Namespace
`ferguson`, 3 endpoints: `search`, `category`, `product`. Credits: search and
category 2, product 4 (2 when the page names no price); a keyword Ferguson
sends to a category, asked for a later page or best_selling, can cost 4.
`credits_used` in the response is what was charged. The request timeout is
raised to at least 240s on `search` and `category` and 180s on `product`. See
the [Ferguson API
page](https://scavio.dev/ferguson-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/ferguson-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
fg = client.ferguson
res = fg.search("pex tubing")["data"]
print(res["total"], res["total_pages"], [c["path"] for c in res["categories"][:3]])
for it in res["items"][:5]:
    print(it["item"], it["name"], it["brand"], it["part_number"], it["price_shown"])
cat = fg.category("water-heaters/tankless-water-heaters", sort="best_selling")["data"]
print(cat["name"], cat["total"])
item = fg.product("4606091")["data"]
print(item["name"], item["price"], item["list_price"], item["unit_of_measure"], item["note"])
```

Failed calls and refused inputs are not charged; a not-found is charged (2
credits).

### 167. US plumbing, HVAC and electrical supply -- SupplyHouse.com prices, lead times, reviews and Q&A

SupplyHouse.com (supplyhouse.com, the US online plumbing, HVAC and electrical
supply store), United States, prices in USD: keyword, part number or SKU
search, category pages and brand listings (48 a page) with the unit price and
box price labelled, quantity-break prices and SupplyHouse's Total Available;
one product with lead times per warehouse, specs, documents, alternatives and
accessories; customer reviews and questions (10 a page, newest first, no
names); and the top-level departments. Prices SupplyHouse does not show on the
page answer null with price_hidden. Pages are slow (usually 20-120 s, up to
about 240). Namespace `supplyhouse`, 7 endpoints: `search`, `category`,
`brand`, `product`, `reviews`, `questions`, `categories`. Credits: 1 credit
each. `credits_used` in the response is what was charged. The request timeout
is raised to at least 250s (180s on `categories`). See the [SupplyHouse.com API
page](https://scavio.dev/supplyhouse-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/supplyhouse-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
sh = client.supplyhouse
res = sh.search("hot surface igniter")["data"]
print(res["total"], res["total_pages"])
for it in res["items"][:5]:
    print(it["product_id"], it["name"], it["unit_price"], it["box_price"], it["total_available"])
item = sh.product("PXLE038")["data"]
print(item["unit_price"], item["box_price"], item["box_quantity"], item["total_available"])
for lt in item["lead_times"]:
    print(lt["quantity"], lt["promise_date"], [s["source_id"] for s in lt["sources"]])
rv = sh.reviews("PXLE038")["data"]
print(rv["average_rating"], rv["rating_count"], rv["rating_histogram"])
qa = sh.questions("007-F5")["data"]
for q in qa["questions"][:3]:
    print(q["question"][:60], [a["is_expert"] for a in q["answers"]])
```

Failed calls and refused inputs are not charged; a not-found is charged.
Inputs the API only accepts to refuse are not in the method signatures.

### 168. Electronic component distribution -- DigiKey prices, price breaks, stock and lead times

DigiKey (digikey.com, the electronic component distributor) in three markets:
us (USD), ca (CAD) and de (EUR, German labels, prices without VAT). Search by
keyword or part number: DigiKey answers with exact part matches and the
categories holding them; with a leaf `category_id` it returns that category's
first 25 rows (DigiKey's page 1 only, so narrow with keywords and DigiKey's own
`filters`; `filter_check` says per filter whether the page shows it applied),
with price breaks per packaging, stock, lifecycle status, datasheet and specs.
One product by link or DigiKey part number adds the manufacturer's standard
lead time, RoHS / REACH / MSL / ECCN / HTSUS, documents, related parts and the
substitutes DigiKey's page lists. Stock is one number for every market, as the
page shows it when fetched. Search serves us and de (digikey.ca through
`product` and `categories`). Namespace `digikey`, 3 endpoints: `search`,
`product`, `categories`. Credits: 2 per call; a product looked up by DigiKey
part number is held at 4 (2 when it lands straight on a digikey.com product
page). `credits_used` in the response is what was charged. The request timeout
is raised to at least 300s. See the [DigiKey API
page](https://scavio.dev/digikey-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/digikey-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
dk = client.digikey
res = dk.search("LM7805")["data"]
print(res["result_type"], [(c["id"], c["name"], c["product_count"]) for c in res["categories"]])
rows = dk.search("LM317", category_id="699", filters={"-1": ["296"], "-2": ["5"]})["data"]
print(rows["total"], rows["filter_check"])
for it in rows["items"][:5]:
    breaks = it["pricing"][0]["price_breaks"][:3]
    print(it["digikey_part_number"], it["mpn"], it["quantity_available"], breaks)
part = dk.product(digikey_part_number="497-1575-5-ND")["data"]
print(part["mpn"], part["lifecycle_status"], part["standard_lead_time_weeks"], part["quantity_available"])
print([(s["mpn"], s["substitute_type"]) for s in part["substitutes"][:3]])
```

Captured 2026-11-28: LM317 in category 699 with Manufacturer Texas Instruments
and In Stock matched 62 parts; DigiKey part number 497-1575-5-ND (STMicroelectronics
LM317T) was 1.19 USD at 1 piece, Active, with a 30-week standard lead time.
Failed calls and refused inputs are not charged; a not-found is charged what it
spent.

### 169. Electronic component distribution -- Mouser Electronics prices, stock, on-order dates and lead times

Mouser Electronics (mouser.com, the electronic component distributor) in two
markets: us (USD) and uk (mouser.co.uk, GBP). Search by keyword or part number,
across the catalog or within a category (25 parts a page in Mouser's own order,
no sort), with price breaks per packaging, stock, on-order quantities and
dates, factory lead time and lifecycle; one part by Mouser part number or the
search row's `url` (a Mouser part number with a "/" needs the url) with the
full price table, specifications, documents, trade codes and country of
origin; the category tree (us; its paths work in a uk search); and a
manufacturer's profile. Stock as the page shows it when fetched. Namespace
`mouser`, 4 endpoints: `search`, `product`, `categories`, `manufacturer`.
Credits: 2 per call. `credits_used` in the response is what was charged. The
request timeout is raised to at least 300s. See the [Mouser Electronics API
page](https://scavio.dev/mouser-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/mouser-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ms = client.mouser
res = ms.search("LM7805")["data"]
print(res["total"], res["total_pages"], [m["name"] for m in res["manufacturers"]])
for it in res["items"][:5]:
    print(it["mouser_part_number"], it["mfr_part_number"], it["availability"], it["in_stock_quantity"])
part = ms.product("595-NE555P")["data"]
print(part["price"], part["in_stock_quantity"], part["factory_lead_time_weeks"], part["compliance"]["eccn"])
for group in part["price_table"]:
    print(group["heading"], [(b["quantity"], b["unit_price"]) for b in group["breaks"]])
tree = ms.categories()["data"]
print(tree["count"], tree["subcategory_count"])
```

Captured 2026-11-28: LM7805 matched 33 parts on 2 pages; 595-NE555P (Texas
Instruments NE555P) was 0.59 USD at 1 piece with a 26-week factory lead time.
Failed calls and refused inputs are not charged; a not-found is charged.

### 170. Electronic and industrial component distribution -- RS Components prices and stock per market

RS Components (rs-online.com, RS Group's electronic and industrial component
distributor) in three markets: uk (GBP), de (EUR, German text) and au (AUD).
Search by keyword, MPN or RS stock number, category and brand listings (20 a
page, no sort) with the unit price and the pack price labelled, pack size,
stock status and the site's filters listed with counts (RS applies them in the
browser, so they are not sent back as filters); one product by stock number or
link with price breaks, the VAT-inclusive unit price, the market's own stock
with its ship-date schedule, RoHS, country of origin, datasheets and specs.
Prices exclude VAT; stock differs per market, as the page shows it when
fetched. RS Americas (us.rs-online.com) is a different site and is not
covered. Namespace `rscomponents`, 4 endpoints: `search`, `product`,
`category`, `brand`. Credits: 2 per call. `credits_used` in the response is
what was charged. The request timeout is raised to at least 240s. See the [RS
Components API
page](https://scavio.dev/rscomponents-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/rscomponents-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
rs = client.rscomponents
res = rs.search("BC547")["data"]
for it in res["items"][:5]:
    print(it["stock_number"], it["mpn"], it["unit_price"], it["pack_price"], it["pack_size"], it["stock_status"])
item = rs.product("221-5535")["data"]
print(item["unit_price"], item["unit_price_inc_vat"], item["uom_message"])
for s in item["availability"]["schedule"]:
    print(s["quantity"], s["ship_date"])
cat = rs.category("semiconductors/power-management-ics/voltage-regulators", page=2)["data"]
print(cat["total"], [f["name"] for f in cat["facets"][:5]])
```

Captured 2026-11-28 on uk.rs-online.com: BC547 matched 10 products; stock
number 221-5535 (Texas Instruments NE555P) was 0.304 GBP a unit (0.365 with
VAT) in packs of 50. Failed calls and refused inputs are not charged; a
not-found is charged.

### 171. US grocery -- Meijer store prices, stock, aisles, weekly ad and mPerks coupons

Meijer (meijer.com, the Midwest grocery and general-merchandise chain:
Michigan, Ohio, Indiana, Illinois, Kentucky, Wisconsin; US only, USD). Search,
item lookup by Meijer id or UPC / EAN (converted; both are returned),
department listings and deals collections, all priced at the store you choose
(`store_id` from `stores`) with stock status and aisle; the departments and
collections; stores within 50 miles of a ZIP and one store's hours and
services; a store's current weekly ad page by page; its mPerks coupons (listed,
never clipped); and an item's first page of reviews with the rating summary
(no reviewer names). Prices differ by store: `store_used` names the store the
page used, and without `store_id` Meijer picks a store by location. Search
lists 52 items on page 1 and the next 48 on page 2; departments and
collections return their first 52 items with the total. Nutrition and
allergens are not on the page (null). Not covered: search suggestions, gas
prices, prescription prices and Meijer Express stations. Namespace `meijer`, 10
endpoints: `search`, `product`, `category`, `categories`, `deals`, `stores`,
`store`, `weekly_ad`, `coupons`, `reviews`. Credits: 1 per call. The request
timeout is raised to at least 240s. See the [Meijer API
page](https://scavio.dev/meijer-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/meijer-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
mj = client.meijer
stores = mj.stores("47274")["data"]
print([(s["store_id"], s["name"], s["address"]["city"]) for s in stores["stores"]])
res = mj.search("large eggs", store_id=295)["data"]
print(res["store_used"], res["total"])
for it in res["items"][:5]:
    print(it["meijer_id"], it["name"], it["price"], it["regular_price"], it["stock_status"])
milk = mj.product(upc="041250102007", store_id=167)["data"]
print(milk["name"], milk["price"], milk["aisle"], milk["stock_status"], milk["store_used"])
ad = mj.weekly_ad(224)["data"]
print(ad["region"], ad["ad"]["valid_from"], ad["ad"]["valid_to"], ad["block_count"])
for block in ad["pages"][0]["blocks"][:3]:
    print(block["item"], block["price_text"], block["multi_buy"])
coupons = mj.coupons(295)["data"]
print(coupons["total"], [(c["title"], c["ends"]) for c in coupons["coupons"][:3]])
```

Captured 2026-11-28: Meijer Whole Milk, Gallon (Meijer id 4125010200) was 2.99
USD at Jeffersonville IN (#167), aisle B-16-52-4, and 2.88 USD at Franklin IN
(#295); the Cincinnati OH (#224) weekly ad (region CIN) had 35 pages and 339
offers; Franklin listed 425 mPerks coupons. Failed calls and refused inputs are
not charged; a not-found is charged.

### 172. Marketplace -- AliExpress search, product with SKU variants, reviews and sellers

AliExpress keyword search and category browse (60 items per full page, sorted
by best match, orders or price; filters for price, ship-from country, free
shipping, destination country and currency), one product with every SKU
variant group and the seller, buyer reviews with English translations and the
rating breakdown, and a seller's storefront profile and catalogue (30 items per
page). `ship_to` changes prices, VAT, delivery estimates and which items appear
at all, so send it explicitly. With `min_price` or `max_price` set,
`total_results` is null. Namespace `aliexpress`, 6 endpoints: `search`,
`category`, `reviews`, `product`, `seller`, `seller_products`. Credits: 1 per
call. `product`, `seller` and `seller_products` typically answer in 20-60
seconds, so their request timeout is raised to at least 240s. See the
[AliExpress API
page](https://scavio.dev/aliexpress-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ae = client.aliexpress
res = ae.search("usb c hub", sort_by="orders", ship_to="US", currency="USD")["data"]
print(res["total_results"], res["products_count"])
for p in res["products"][:5]:
    print(p["product_id"], p["title"][:60], p["price"], p["sold_text"], p["ship_from"])
item = ae.product(res["products"][0]["product_id"])["data"]
print(item["title"][:60], item["price"], item["original_price"], item["review_count"])
for group in item["variants"]:
    print(group["name"], group["options"])
reviews = ae.reviews("1005006677984952", page_size=5)["data"]
print(reviews["summary"]["average_rating"], reviews["total_reviews"], reviews["reviews_pool"])
for r in reviews["reviews"]:
    print(r["rating"], r["country"], r["translation"][:80])
```

Captured 2026-11-29: "usb c hub" (default sort) returned 60 products of 12,897; the top
result (8 in 1 USB C Hub Adapter, product 1005007097276065) was 1.09 USD with
"5K+ sold" from CN, and its product page listed 4 Color variants and 532
reviews. Product 1005006677984952 had 4,629 reviews averaging 4.9, pooled
across sellers (`reviews_pool` merged_similar_products).

### 173. Cash-and-carry wholesale -- METRO / Makro prices per store, packs, promotions and stores in 19 markets

METRO / Makro (METRO AG's cash-and-carry wholesale online shops across Europe;
pick the national shop with `country`). Search, one article with its variants
and packs, category listings, the category tree, the articles on promotion at
a store, every store of a market, one store's address and hours, and the
shop's "frequently bought together" articles. Prices are per store
(`store_id` from `stores`; default: the shop's own default store) and come as
numbers in the market's currency, net and gross with the VAT rate, per pack
(`bundles`), with quantity tiers, promotions with start and end dates,
strike-through prices, deposits and the shop's comparison price per kg or
litre. Prices are shown in 10 markets (nl, es, bg, hu, kz, md, pl, ro, rs,
ua), for non-food only in France (fr), and the other 8 shops (de, at, hr, cz,
it, pt, sk, tr) show prices to logged-in business customers only: there every
price is null (`price_visible` false, `price_hidden_reason` login_required)
and the product data is returned. Stock is a status per pack (available,
limited, unavailable), not a unit count. Not covered: reviews (the shops have
none), search suggestions, leaflets and the METRO Markets marketplace.
Namespace `metro`, 8 endpoints: `search`, `product`, `category`,
`categories`, `deals`, `stores`, `store`, `recommendations`. Credits: 1 per
call. The request timeout is raised to at least 120s. See the [METRO / Makro
API page](https://scavio.dev/metro-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/metro-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
mt = client.metro
res = mt.search("koffie", "nl", store_id="00001")["data"]
print(res["store_brand"], res["currency"], res["total"], res["total_pages"])
for it in res["items"][:5]:
    for b in it["bundles"]:
        p = b["price"] or {}
        print(it["article_id"], b["label"], it["name"], p.get("net"), p.get("gross"))
art = mt.product("nl", "BTY-X13731")["data"]
pack = art["variants"][0]["bundles"][0]
print(art["name"], pack["ean"], pack["availability"], pack["price"]["promotions"])
stores = mt.stores("es")["data"]
print(stores["count"], [(s["store_id"], s["city"]) for s in stores["stores"][:3]])
deals = mt.deals("pl", store_id="00095")["data"]
print(deals["total"], deals["items"][0]["name"])
```

Captured 2026-11-30: on Makro Netherlands (store 00001) "koffie" matched 806
articles; Douwe EGBERTS Excellent Gold 500 g (BTY-X13731) was 8.47 EUR net /
9.23 gross (9% VAT) under a 25% promotion ending 2026-12-01, list price 12.31
gross, and the 4 PAK was 36.92 gross. Makro Spain lists 37 stores; Makro
Poland had 1,246 articles on promotion at store 00095. Failed calls and
refused inputs are not charged; a not-found is charged.

### 174. Wholesale marketplace -- Ankorstore products, retail prices, margin bands and brands

Ankorstore (ankorstore.com, the European wholesale marketplace where
independent shops buy from brands; storefronts in English, French, German,
Spanish and Italian). Keyword search and category listings for one visitor
country (GB, FR, DE, ES, IT: prices and the brands shown follow it, up to 100
products a page), one product with its attributes and its brand's terms, a
brand's public profile (minimum first order and reorder, lead time, location,
countries it ships to) and the category tree. This is the public view a
visitor without an account sees: the retail price (MSRP), Ankorstore's
retail-to-wholesale margin band, the pack multiple and a stock flag.
Wholesale prices are not returned: Ankorstore shows them to signed-in
retailers only, so `wholesale_price` is always null. Namespace `ankorstore`, 5
endpoints: `search`, `product`, `brand`, `categories`, `category`. Credits:
`search` and `category` 5, `product`, `brand` and `categories` 1. Listings
typically take 20-45 s, so their request timeout is raised to at least 180s
(120s for the others). See the [Ankorstore API
page](https://scavio.dev/ankorstore-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/ankorstore-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ak = client.ankorstore
res = ak.search("candle", language="en", country="GB")["data"]
print(res["market"]["currency"], res["total"], res["count"])
for p in res["products"][:5]:
    print(p["name"], p["retail_price"]["amount"], p["margin"]["label"], p["brand"]["name"])
brand = ak.brand("small-foot-12652")["data"]
print(brand["name"], brand["minimum_order"]["first_order"], brand["lead_time_days"])
item = ak.product(brand="koukee-6996", product="koukee-der-mandelsnack-to-go-10er-box-winter-is-coming-1000580")["data"]
print(item["name"], item["retail_price"], item["sold_by"], item["availability"])
```

Captured 2026-11-30: "candle" for a UK visitor hit Ankorstore's 10,000-result
cap; the first product (LC Flower Bike, by Home Fashion) listed an MSRP of
10.85 GBP in the 2.0_2.5 margin band. The brand small foot (Bremen, Germany)
asked 150 EUR for a first order and 100 EUR for a reorder, with a 3-5 day lead
time and 1,500 products. Failed calls and refused inputs are not charged; a
not-found is charged.

### 175. French marketplace -- Veepee marketplace categories, products, brands and reference prices

Veepee marketplace (veepee.fr's public marketplace catalogue: home, leisure
and beauty products from partner sellers; France only, EUR). The category
tree, a category's products (48 a page, sorted by relevance or price,
filtered by brand, colour, gender, product type and price), one product with
its variants, seller, delivery and return terms, and a brand's products (24 a
page). Prices are as a visitor who is not signed in sees them; the
struck-through reference price comes back under the page's own label,
`lowest_price_30_days` or `comparison_price`, with the page's note. Veepee's
flash sales and keyword search are reserved for signed-in members and are not
covered. Namespace `veepee`, 4 endpoints: `categories`, `category`, `product`,
`brand`. Credits: 1 per call. The request timeout is raised to at least 120s.
See the [Veepee API
page](https://scavio.dev/veepee-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/veepee-category?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
vp = client.veepee
tree = vp.categories()["data"]
print(tree["universe_count"], [u["universe"] for u in tree["universes"]])
res = vp.category(
    "maison/petit-electromenager-11228/aspirateur-11281", brand="Dyson", price_min=200, price_max=600
)["data"]
for it in res["items"][:5]:
    print(it["name"], it["price"], it["lowest_price_30_days"], it["comparison_price"])
item = vp.product("bppf98101260", category="maison/art-de-la-table-11291")["data"]
print(item["name"], item["price"], [(v["name"], v["price"]) for v in item["variants"]])
print(item["seller"]["name"], item["delivery"]["price"], item["delivery"]["free_from"])
```

Captured 2026-11-30: Dyson vacuums between 200 and 600 EUR returned 28 items;
the V15 Detect Absolute was 469 EUR against a 30-day lowest price of 799
(-41%). Cuisinox's "Gourmet - Poêle" started at 59.90 EUR (24 cm; 28 cm
69.90, 32 cm 79.90) against a comparison price of 85.60, with delivery at
4.50 EUR, free from 70 EUR. Failed calls and refused inputs are not charged; a
not-found is charged.

### 176. B2B wholesale -- Alibaba.com products, quantity price tiers, MOQ and suppliers

Alibaba.com (the global B2B marketplace where buyers source from manufacturers
and wholesale suppliers). Product search with the site's filters (supplier
country, Trade Assurance, Verified Supplier, price range, highest MOQ,
category, store rating, sample orders), one product in full, supplier search,
one supplier's company profile and product list, category listings with their
subcategories, and search suggestions. A product carries its quantity price
tiers (unit price per quantity band), MOQ and order multiple, lead time per
quantity band, sample price, variants with stock per ships-from location,
specs, certifications and the supplier's business metrics (years, response
time, on-time delivery, revenue band, main markets). `language` picks one of
16 display languages over the same catalogue and `currency` one of 10 display
currencies; suppliers set prices in USD and every `*_usd` field keeps that
price. `category` is shown in USD only (use `search` with `category_id` for
another currency). Not covered: review text, top-ranking and deals pages, and
image search. Namespace `alibaba`, 7 endpoints: `search`, `product`,
`suppliers`, `supplier`, `supplier_products`, `category`, `suggestions`.
Credits: 1 per call. The request timeout is raised to at least 180s. See the
[Alibaba.com API page](https://scavio.dev/alibaba-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/alibaba-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ab = client.alibaba
res = ab.search("led strip lights")["data"]
print(res["total"], res["total_pages"])
for it in res["items"][:5]:
    print(it["product_id"], it["title"][:60], it["price"]["text"], it["moq"]["text"])
item = ab.product("11000028381310")["data"]
print(item["trade_price_type"], item["unit"], item["moq"], item["order_multiple"])
for tier in item["price"]["tiers"]:
    print(tier["min_quantity"], tier["max_quantity"], tier["unit_price"])
print(item["lead_times"], item["supplier"]["company_name"])
shop = ab.supplier(item["supplier"]["shop_host"])["data"]
print(shop["years_on_platform"], shop["performance"]["on_time_dispatch_rate"])
print(ab.suggestions("led str")["data"]["suggestions"])
```

Captured 2026-12-02: "led strip lights" matched 311,878 products (48 a
page). An IP67 COB LED strip (product 11000028381310) was quoted FOB per meter
at 1.80 USD for 5-495 meters, 1.60 for 500-995 and 1.45 from 1,000, MOQ 5 in
multiples of 5, with a 25-day lead time up to 5,000 meters and 38,319 sold.
Its supplier, on Alibaba.com for 15 years with a 4.8 store rating, showed a
100.0% on-time dispatch rate against an industry average of 93.6%. Failed
calls and refused inputs are not charged; a not-found is charged.

### 177. China wholesale -- 1688.com offers, price breaks, SKU stock and reviews

1688.com (Alibaba's China domestic wholesale marketplace, where factories sell
in bulk in CNY). Keyword search with paging, five sorts and the site's own
filters (price range, minimum order quantity, supplier province and city),
one offer in full and the reviews shown on an offer page. `language` zh
(default) and zh-tw return the domestic catalogue in CNY; en, ru, th, pt, es,
tr, ja, ko, vi, km and id return the site's overseas view with
machine-translated titles and prices in USD (search only; the answer's
`currency` says which). An offer carries its price breaks by order quantity,
MOQ, total stock, the SKU table with each SKU's stock, pack sizes and weights,
shipping promise and the supplier's business card. Reviews are the first page
the offer shows (usually 3 to 7) with the offer's review summary; there is no
star per review, only the offer's average. When 1688.com asks for a
verification step, the call fails with a 502 and is not charged. Not covered:
shop pages, full review history, Taobao and Tmall, search suggestions and the
category tree. Namespace `alibaba1688` (a Python name cannot start with a
digit; the API path stays `/api/v1/1688/...`), 3 endpoints: `search`,
`product`, `product_reviews`. Credits: 1 per call. The request timeout is
raised to at least 180s. See the [1688.com API
page](https://scavio.dev/1688-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/1688-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
cn = client.alibaba1688
res = cn.search("保温杯", sort="sales")["data"]
print(res["currency"], res["total"], res["total_pages"])
for it in res["items"][:5]:
    print(it["product_id"], it["title"][:30], it["price_min"], it["moq"], it["unit"])
en = cn.search("thermos cup", language="en")["data"]
print(en["currency"], en["items"][0]["price_min"])
offer = cn.product("844959449618")["data"]
print(offer["price_type"], offer["price_breaks"], offer["moq"], offer["total_stock"])
for sku in offer["skus"][:3]:
    print(sku["spec_text"], sku["stock"])
rv = cn.product_reviews("821623781953")["data"]
print(rv["review_summary"]["average_star"], rv["count"], rv["supplier"]["years_on_platform"])
```

Captured 2026-12-02: 保温杯 (vacuum flask) sorted by sales hit 1688.com's
2,000-offer cap (34 pages of 60), the top offer at 9.50 CNY with an MOQ of 1;
"thermos cup" in the English view led with an offer at 1.37 USD. Offer
844959449618 priced 17 CNY for 1-99 pieces, 16 for 100-199 and 15 from 200,
with 4,872 units in stock across 6 SKUs, from a factory with a 47.7%
three-month repeat rate.

### 178. US specialty grocery -- Mercato store prices, deals and delivery windows by ZIP

Mercato (the US online marketplace for independent grocers, butchers,
bakeries and specialty food shops). Search the stores near a ZIP for a
product (each store with up to 15 matching products at its own price), list
the stores serving a ZIP, read one store's page, its products (keywords,
category, sort, paging), its discounted items, its category tree, its reviews
(no reviewer names) and its published business details, one store's listing
of a product (price, price per pound for weighed items, sale price and end
time, ingredients, nutrition), one product across the stores near a ZIP, and
a store's delivery and pickup windows for the next 30 days (nothing is
booked). Prices are set per store, in USD. `search`, `stores`,
`product_global` and `delivery_slots` need a 5-digit `zip`. Mercato shows no
UPC or SKU: `store_product_id` (one store's listing) and `product_id` (the
product across stores) are the ids. US only. Namespace `mercato`, 11
endpoints: `search`, `stores`, `store`, `store_products`, `deals`, `product`,
`product_global`, `categories`, `store_reviews`, `store_info`,
`delivery_slots`. Credits: 1 per call. The request timeout is raised to at
least 120s (180s on `product_global`). See the [Mercato API
page](https://scavio.dev/mercato-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/mercato-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
mc = client.mercato
res = mc.search("olive oil", "11201")["data"]
print(res["total_stores"])
for store in res["stores"][:3]:
    print(store["name"], store["distance_miles"], store["matching_products_total"])
    for p in store["products"][:2]:
        print("  ", p["name"], p["price_text"], p["store_product_id"])
item = mc.product(2898940)["data"]
print(item["name"], item["price"], item["price_unit"], item["estimated"], item["seller"]["name"])
across = mc.product_global("11201", 55043)["data"]
print(across["store_used"]["name"], across["offer"]["price_text"], across["other_stores_count"])
deals = mc.deals("dumbo-market-66-front-st")["data"]
print(deals["total"], [(d["name"], d["original_price"], d["sale_price"]) for d in deals["products"][:3]])
slots = mc.delivery_slots(782, "02481")["data"]
print(slots["delivery_slots_available"], slots["pickup_slots_available"])
```

Captured 2026-12-02: "olive oil" near ZIP 11201 (Brooklyn) found 166 stores;
the nearest, Sahadi's in Brooklyn Heights, had 53 matching products, Graza
Sizzle Extra Virgin Olive Oil (25.3 fl oz) at 19.75 USD. Its roasted unsalted
almonds (store product 2898940) were 9.00 USD each at 9.00 USD per lb, a
weighed item whose final price depends on its weight. Filippo Berio Extra
Virgin Olive Oil (50.7 fl oz, product 55043) was 15.99 USD at the store the
site showed first for that ZIP, with 6 other stores listing it. Dumbo Market
(66 Front St) had 78 discounted items, yellow bananas at 0.49 USD instead of
0.99. Failed calls and refused inputs are not charged; a not-found is charged.

### 179. Australian grocery -- Coles store prices, specials, stock units and aisles

Coles (coles.com.au, one of Australia's two largest supermarket chains).
Product search with Coles' sorts and brand, allergen, dietary and special
filter counts, one product in full (ingredients, allergens, nutrition,
country-of-origin label, sizes), category and brand listings, the category
tree, this week's specials (every special, half price or multibuy) and the
Coles store finder. Prices, stock units and aisles are per store: send
`store_id` for the store you choose (default 7674); `store_used` says which
store the page priced at, and regional stores can price differently from metro
ones. Prices, was prices, savings and multibuy offers are returned as shown by
Coles; Scavio computes no saving. Not covered: promotion end dates (Coles shows
none), reviews and Flybuys member prices. Australia only, AUD. Namespace
`coles`, 8 endpoints: `search`, `product`, `category`, `categories`,
`specials`, `brand`, `store`, `stores`. Credits: 1 per call. The request
timeout is raised to at least 120s (180s on `stores`). See the [Coles API
page](https://scavio.dev/coles-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/coles-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
co = client.coles
res = co.search("milk")["data"]
print(res["store_used"], res["total"], res["max_page"])
for it in res["items"][:3]:
    print(it["product_id"], it["name"], it["price"], it["unit_price_text"], it["stock_units"])
item = co.product(8150288, store_id=313)["data"]
print(item["store_used"], item["price"], item["was_price"], item["aisle"]["text"])
print(item["country_of_origin"], item["nutrition"]["serving_size"])
half = co.specials(type="half_price")["data"]
print([(i["name"], i["price"], i["was_price"], i["save_text"]) for i in half["items"][:3]])
near = co.stores("2000", coles_only=True)["data"]
print([(s["store_id"], s["name"], s["distance_km"]) for s in near["stores"][:3]])
```

Captured in December 2026: "milk" at the default store 7674 matched 324
products; Coles Full Cream Milk 3L (product 8150288) was 4.95 AUD, $1.65/ 1L,
with 5,003 units at that store and 100% Australian ingredients. The half price
specials held 1,357 products, a BBQ Box Kit at 15 AUD with a was price of 30
as shown by Coles. The store finder listed 50 Coles group stores near postcode
2000. Failed calls and refused inputs are not charged; a not-found is charged.

### 180. Australian grocery -- Woolworths Australia prices, specials, store availability and reviews

Woolworths Australia (woolworths.com.au, Australia's largest supermarket
chain; not Woolworths New Zealand or Woolworths South Africa). Product search
with five sorts, one product in full (ingredients, allergens, nutrition,
Health Star Rating, the Australian country-of-origin label with its
Australian-ingredients share, variants), the category tree, category listings,
the five specials groups (half price, lower shelf, buy more save more,
everyday low, seasonal), search suggestions, stores near a postcode or suburb,
one store, whether a product shows as available at the 5 stores nearest a
postcode or a point (yes or no; Woolworths shows no unit counts there) and
product reviews (no reviewer names). Prices are the national online price
Woolworths shows a visitor without an account; was prices and promotion tags
(Half Price, Lower shelf price, lowest price in 14 days) are returned verbatim
as shown by Woolworths. Per-store prices and Everyday Rewards member prices are
not returned. Australia only, AUD. Namespace `woolworths`, 10 endpoints:
`search`, `product`, `categories`, `category`, `specials`, `suggestions`,
`stores`, `store`, `store_stock`, `reviews`. Credits: 1 per call; `category`
and `specials` 2; `store_stock` 2 with `latitude` and `longitude`, 3 with a
`postcode`. The request timeout is raised to at least 120s (180s on
`category`, `specials` and `store_stock`). See the [Woolworths Australia API
page](https://scavio.dev/woolworths-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/woolworths-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ww = client.woolworths
res = ww.search("milk", sort="unit_price_asc")["data"]
print(res["total"], res["max_page"])
for it in res["items"][:3]:
    print(it["stockcode"], it["name"], it["price"], it["was_price"], it["unit_price_text"])
item = ww.product(88436)["data"]
print(item["name"], item["price"], item["health_star_rating"], item["country_of_origin"])
half = ww.specials(type="half_price")["data"]
print([(i["name"], i["price"], i["was_price"]) for i in half["items"][:3]])
stock = ww.store_stock(208064, "6160")["data"]
print(stock["available_count"], [(s["name"], s["in_store_available"]) for s in stock["stores"]])
print(ww.suggestions("tim t")["data"]["suggestions"])
```

Captured in December 2026: "milk" matched 287 products. Dairy Farmers Full
Cream Milk 2L (stockcode 88436) was 4.70 AUD, $2.35 / 1L, with a Health Star
Rating of 4 and 100% Australian ingredients. The Half Price group held 2,666
products, a Lindt Lindor cornet at 18 AUD with a was price of 36 as shown by
Woolworths. Stockcode 208064 showed as available at all 5 stores nearest
postcode 6160 (Fremantle). Failed calls and refused inputs are not charged; a
not-found is charged.

### 181. Australian and New Zealand hardware -- Bunnings prices by store, exact stock units, aisle and bay

Bunnings (Australia and New Zealand's largest home improvement and hardware
chain; bunnings.com.au and bunnings.co.nz). Product search with nine sorts and
the brand and promotion-label filters, one product in full (specs, manuals,
variants), one product's price and stock at up to 10 stores in one call,
category and brand listings, the department menu, products carrying one
promotion label, one store, the store locator (by state, suburb, postcode or a
point), product reviews (no reviewer names) and search suggestions. Prices
follow the store's pricing region and stock is per store with exact units and
aisle and bay: send `store_id` (default: the store Bunnings picks for a new
visitor); `store` says which store and pricing region answered. Bunnings shows
no was price, so none is returned; promotion labels are returned verbatim.
`country` au (AUD, default) or nz (NZD). Not covered: questions and answers
(Bunnings has none), the printed catalogue and trade (PowerPass) prices.
Namespace `bunnings`, 11 endpoints: `search`, `product`, `stock`, `category`,
`categories`, `brand`, `specials`, `store`, `stores`, `reviews`,
`suggestions`. Credits: 1 per call; `stock` 1 per store answered. The request
timeout is raised to at least 120s (180s on `stores`, `reviews` and
`suggestions`, which take 15-50s). See the [Bunnings API
page](https://scavio.dev/bunnings-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/bunnings-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
bn = client.bunnings
res = bn.search("cordless drill", sort="price_asc")["data"]
print(res["store"], res["total"], res["total_pages"])
for it in res["items"][:3]:
    print(it["item_number"], it["title"], it["price"], it["offers"])
item = bn.product("8032174", store_id="2325")["data"]
print(item["store"]["pricing_region"], item["price"], item["stock"]["in_store_units"])
print(item["stock"]["aisle_bay"])
stock = bn.stock(["6400", "2435", "2325"], item_number="8032174")["data"]
for s in stock["stores"]:
    print(s["name"], s["pricing_region"], s["price"], s["in_store_units"], s["aisle_bay"])
print(bn.suggestions("pressure wa")["data"]["suggestions"])
```

Captured in December 2026: the same 90 x 45mm H3 treated pine 3.0m (item
8032174) was 23.13 AUD at Mentone (VIC metro pricing), 27.57 AUD at Joondalup
(WA metro, 43 units, aisle 404 bay 6) and 35.49 AUD at Alice Springs (NT, 42
units, aisle 401 bay 10). "cordless drill" matched 272 products at the default
store. Failed calls and refused inputs are not charged; a not-found is charged.

### 182. UK and Irish grocery -- Tesco prices, Clubcard Prices, offers and stores

Tesco (the UK's largest supermarket; tesco.com and tesco.ie). Product search
with the shop's three sorts, one product in full (Clubcard Price with its
dates, ingredients, allergens, nutrition and the 10 most recent reviews,
without reviewer names), category listings, the category tree one level at a
time, every product on offer (optionally Clubcard Prices only), the products
in one promotion and stores near a postcode, Eircode or town. Scavio fetches
the public Tesco page on request and returns what the page shows. Prices are
the national online price per market; Clubcard Prices and offer texts are
returned as shown by Tesco, with their dates. Not covered: store or postcode
prices, search suggestions, reviews past the 10 most recent and delivery
slots. `country` gb (tesco.com, GBP, the default) or ie (tesco.ie, EUR).
Namespace `tesco`, 7 endpoints: `search`, `product`, `category`,
`categories`, `offers`, `offer`, `stores`. Credits: 2 per call in gb, 1 in ie.
The request timeout is raised to at least 120s. See the [Tesco API
page](https://scavio.dev/tesco-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/tesco-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ts = client.tesco
res = ts.search("semi skimmed milk")["data"]
print(res["country"], res["total"], res["total_pages"])
for it in res["items"][:3]:
    print(it["product_id"], it["title"], it["price"], [p["description"] for p in it["promotions"]])
item = ts.product("284384444")["data"]
print(item["price"], item["unit_price"], item["unit_of_measure"], item["clubcard_price"])
print(item["rating"]["average"], item["rating"]["count"])
deal = ts.offer("103531952", country="ie")["data"]
print(deal["promotion"]["description"], deal["promotion"]["end"], deal["total"])
near = ts.stores("M1 1AE")["data"]
print(near["total"], [(s["name"], s["distance_miles"]) for s in near["stores"][:3]])
```

Captured in December 2026: "semi skimmed milk" on tesco.com matched 28
products, Tesco British Semi Skimmed Milk 2.272L at 1.75 GBP. Cadbury Dairy
Milk Chocolate Fingers 114g (product 284384444) was 2.25 GBP with a Clubcard
Price of 1.00 GBP valid 2026-12-02 to 2027-01-05 as shown by Tesco, rated 4.3
from 72 ratings. On tesco.ie, promotion 103531952 (Any 2 for €4 Clubcard Price
- Selected Tesco Fruits) held 3 products. Failed calls and refused inputs are
not charged; a not-found is charged.

### 183. UK grocery -- Sainsbury's prices, Nectar Prices, offers, reviews and stores

Sainsbury's (one of the UK's largest supermarket chains; sainsburys.co.uk).
Product search with four sorts, a brand filter and an offers filter, one
product in full (Nectar Price with the non-Nectar price and its start and end
dates, ingredients, allergy advice, nutrition), product reviews (no reviewer
names), the whole category tree, category listings, offers (one multibuy's
product list by promotion id, or the products on offer for a query or a
category, optionally Nectar offers only), stores near a latitude and longitude
(the locator takes a point, not a postcode), one store with its in-store
Argos, cafe or pharmacy hours, and the searches the site lists as trending.
Prices are the national online price in GBP; Nectar Prices, was prices and
offers are returned as shown by Sainsbury's. Not covered: store or postcode
prices, search suggestions, store stock and delivery slots. Namespace
`sainsburys`, 9 endpoints: `search`, `product`, `reviews`, `categories`,
`category`, `offers`, `stores`, `store`, `trending`. Credits: 1 per call. The
request timeout is raised to at least 120s. See the [Sainsbury's API
page](https://scavio.dev/sainsburys-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/sainsburys-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
sb = client.sainsburys
res = sb.search("semi skimmed milk", sort="price_asc")["data"]
print(res["total"], res["total_pages"])
for it in res["items"][:3]:
    print(it["product_uid"], it["name"], it["price"], it["nectar"])
item = sb.product(product_uid=7327949)["data"]
print(item["name"], item["price"], item["nectar"]["price"], item["nectar"]["end"])
multi = sb.offers(promotion_id="10779119")["data"]
print(multi["promotion"]["offer"], multi["total"])
near = sb.stores(51.5014, -0.1419)["data"]
print(near["total"], [(s["code"], s["name"], s["type"]) for s in near["stores"][:3]])
print([t["term"] for t in sb.trending()["data"]["terms"][:5]])
```

Captured in December 2026: Nescafe Gold Blend Intense Instant Coffee 190g
(product 7327949) was 8.35 GBP, with a Nectar Price of 6.00 GBP from
2026-11-25 to 2026-12-15 as shown by Sainsbury's. Promotion 10779119 (Buy any
2 for £9.00 with Nectar) held 12 products. The locator listed 425 stores
within 15 miles of Westminster, and the trending searches led with tomatoes,
eggs and milk. Failed calls and refused inputs are not charged; a not-found is
charged.

### 184. UK grocery and fuel -- Asda prices, Rollback and multibuy offers, stores and fuel prices

Asda (one of the UK's largest supermarket chains; asda.com groceries). Product
search with six sorts and the shop's own query suggestions, one product in
full (Asda Rewards value, GTIN, ingredients, allergens, dietary flags,
nutrition, store availability), aisle and shelf listings, the grocery menu,
the multibuy and Rollback offer lists, stores near a postcode or town, one
store page, and fuel prices: petrol and diesel prices in pence per litre per
Asda filling station near a postcode, with the date Asda gives for them.
Prices are the national online price in GBP; Rollback, was prices, multibuys
and Asda Rewards values are returned as shown by Asda. Ratings are the
aggregate only (no review texts). Not covered: per-store prices and George
clothing. Namespace `asda`, 8 endpoints: `search`, `product`, `category`,
`categories`, `offers`, `stores`, `store`, `fuel_prices`. Credits: 1 per call.
The request timeout is raised to at least 120s (180s on `search`, `category`
and `offers`, which take 10-60s). See the [Asda API
page](https://scavio.dev/asda-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/asda-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
asda = client.asda
res = asda.search("semi skimmed milk")["data"]
print(res["total"], res["suggestions"][:3])
for it in res["items"][:3]:
    print(it["product_id"], it["name"], it["price"], it["was_price"], it["offer_type"])
item = asda.product("165468")["data"]
print(item["name"], item["price"], item["price_type"], item["rewards"], item["gtin"])
multi = asda.offers(type="multibuys")["data"]
print(multi["total"], [(i["name"], i["promotions"][0]["name"]) for i in multi["items"][:3]])
fuel = asda.fuel_prices("CF10 1EP")["data"]
for st in fuel["stations"][:3]:
    print(st["name"], st["unleaded"], st["diesel"], st["unit"], st["effective_date"])
```

Captured in December 2026: "semi skimmed milk" matched 26 products; Long Life
Semi Skimmed Milk 6 x 1 Litre was 6.00 GBP with a was price of 6.14 GBP
(Dropped) as shown by Asda. The multibuy list held 5,351 products (Any 7 for
£10 among them). Near CF10 1EP (Cardiff) 17 Asda filling stations listed
prices, the Leckwith Road Superstore at 150.7p unleaded and 185.7p diesel per
litre on 2026-12-04. Failed calls and refused inputs are not charged; a
not-found is charged.

### 185. Dutch and Belgian classifieds -- Marktplaats, 2dehands and 2ememain listings and asking-price ranges

Marktplaats (marktplaats.nl, the Netherlands' largest classifieds marketplace)
plus its Belgian sites 2dehands.be (Dutch) and 2ememain.be (French), chosen
with `site`. Search live ads by keywords and/or a top-level category with
condition, facet values, an asking-price range, a postcode and radius and five
sorts; a subcategory's listing page; one ad (asking price, bidding with bid
amounts and times only, shipping options, attributes, vehicle details for
cars without the plate); one seller (business name for business sellers only)
and a seller's live ads; the category tree; search suggestions; and the price
guide: the asking-price range (low, mid, high bands) of current ads similar to
a query on marktplaats.nl. These are asking prices of live ads, not sold
prices or a market value; the site shows no sold listings. Paid placements
are flagged. Private sellers' names, bidders, contact details, coordinates and
licence plates are never returned. EUR. Namespace `marktplaats`, 8 endpoints:
`search`, `browse`, `listing`, `seller`, `seller_listings`, `categories`,
`suggestions`, `price_guide`. Credits: 1 per call; `seller_listings` page 2
and later up to 2. The request timeout is raised to at least 120s. See the
[Marktplaats API
page](https://scavio.dev/marktplaats-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/marktplaats-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
mp = client.marktplaats
res = mp.search(query="iphone 13", sort="price_asc")["data"]
print(res["site"], res["total"], res["max_page"])
for it in res["items"][:3]:
    print(it["id"], it["title"], it["price"], it["price_type"], it["paid_placement"])
ad = mp.listing("m2473524999")["data"]
print(ad["price"], ad["price_type"], ad["views"], ad["bidding"]["bid_count"])
guide = mp.price_guide("playstation 5")["data"]
for band in guide["bands"]:
    print(band["band"], band["min_price"], band["max_price"], band["average_price"])
be = mp.search(query="velo", site="2ememain.be")["data"]
print(be["site"], be["total"])
```

Captured in December 2026: "iphone 13" matched 5,172 live ads on
marktplaats.nl. Ad m2473524999 asked 299 EUR (bidding from a minimum), with 4
bids shown as amounts and times only and 76 views. The price guide for
"playstation 5" showed asking-price bands of 12-500 EUR (average 233.04, 123
similar ads), 525-850 (720.81, 261) and 875-1,400 (1,083.38, 92). "velo" on
2ememain.be matched 33,049 ads. Failed calls and refused inputs are not
charged; a not-found is charged.

### 186. French marketplace -- Cdiscount products, strike prices, marketplace offers and sellers

Cdiscount (cdiscount.com, the French store and marketplace). Product search
and category listings in the site's own order (no other sort is offered) with
its facet filters, one product in full (taxes, offers summary, variants, specs,
rating criteria, the five reviews and the questions the page shows), every
offer of one product from Cdiscount and its marketplace sellers, and one
seller's shop with its rating, sales count and legal details (for a sole
trader, just the legal form). Strike prices come with the label Cdiscount shows
(Prix de comparaison, Prix le + bas sur 30j). No reviewer or asker names; no
seller e-mail, phone or address. France, EUR. Namespace `cdiscount`, 5
endpoints: `search`, `product`, `offers`, `category`, `seller`. Credits: 2 per
call; `offers` 5. The request timeout is raised to at least 120s (180s on
`offers`). See the [Cdiscount API
page](https://scavio.dev/cdiscount-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/cdiscount-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
cd = client.cdiscount
res = cd.search("aspirateur dyson")["data"]
print(res["total"], res["total_pages"])
for it in res["items"][:3]:
    print(it["product_id"], it["name"], it["price"], it["strike_price"], it["seller"]["name"])
item = cd.product("airpods5")["data"]
print(item["title"], item["price"], item["taxes"]["eco_participation"], item["offers_summary"])
offers = cd.offers("dys1691797538506")["data"]
print([(o["price"], o["condition"], o["seller"]["name"]) for o in offers["offers"]])
```

Captured in December 2026: "aspirateur dyson" matched 91 products. APPLE
AirPods 5 (product airpods5) was 139 EUR sold by Cdiscount, with a 0.98 EUR
eco-participation and a 4.59 rating from 27 reviews. The Dyson V8 Absolute
had 2 offers, sorted by price from 299 EUR. Failed calls and refused inputs
are not charged; a not-found is charged.

### 187. German marketplace -- OTTO products, UVP, deals, reviews and sellers

OTTO (otto.de, Germany). Product search with OTTO's own sorts (topseller,
price, largest reduction as shown, newest, rating) and every facet as a
filter, the filter panel for a search or category, category listings by rule,
the category menu, campaign deals (Deal der Woche, Angebote der Woche and the
rest) and reduced products, one product in full (variations, delivery,
shipping, returns, seller), product reviews with sort and star filter, search
suggestions and one marketplace seller. Prices, the UVP and discount labels
are returned as shown by OTTO; Scavio computes no saving. Germany, EUR.
Namespace `otto`, 9 endpoints: `search`, `filters`, `category`, `categories`,
`deals`, `product`, `reviews`, `suggestions`, `seller`. Credits: 1 per call;
`product` 2. The request timeout is raised to at least 120s. See the [OTTO API
page](https://scavio.dev/otto-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/otto-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ot = client.otto
res = ot.search("kaffeevollautomat", brand="de-longhi", sort="preis-aufsteigend")["data"]
print(res["total"], res["last_page"], res["next_offset"])
for it in res["items"][:3]:
    print(it["product_id"], it["name"], it["price"], it["uvp"], it["discount_label"])
item = ot.product("2094820830")["data"]
print(item["name"], item["price"], item["uvp_text"], item["seller"]["name"], item["rating"])
deals = ot.deals("deal-der-woche")["data"]
print(deals["total"], [i["name"] for i in deals["items"][:3]])
```

Captured in December 2026: "kaffeevollautomat" filtered to De'Longhi matched
131 products, and the Deal der Woche held 191. The Samsung GU55U7099HU
55-inch TV (product 2094820830) was 349 EUR with "UVP 749,00 €" as shown by
OTTO, sold by OTTO, rated 4.6 from 112 reviews. Failed calls and refused
inputs are not charged; a not-found is charged.

### 188. European electronics -- MediaMarkt, Saturn and MediaWorld prices, deals and stores in 10 countries

MediaMarkt (Germany, Austria, the Netherlands, Belgium in Dutch or French,
Switzerland in German, French or Italian, Spain, Poland, Hungary, Turkey),
MediaWorld (Italy, `country="it"`) and Saturn (Germany, `site="saturn"`), in
each market's language and currency. Product search with six sorts, brand,
seller, campaign, refurbished, price and site filters, category listings, the
category tree, one product in full (offers, delivery, energy label, the other
chain's price, rating), campaign deal pages, brand pages, the store list and
one store with its hours. Strike prices are returned with their type and label
as shown by the retailer (for example the manufacturer's UVP in Germany). Stock
per store and search suggestions are not available. Namespace `mediamarkt`, 8
endpoints: `search`, `category`, `categories`, `product`, `deals`, `brand`,
`stores`, `store`. Credits: 1 per call; 2 in Spain (`country="es"` or a
mediamarkt.es link). The request timeout is raised to at least 180s. See the
[MediaMarkt API
page](https://scavio.dev/mediamarkt-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/mediamarkt-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
mm = client.mediamarkt
res = mm.search("iphone 16", sort="price_asc", seller="mediamarkt")["data"]
print(res["storefront"], res["total"], res["max_page"])
item = mm.product(2919001)["data"]
print(item["name"], item["price"]["amount"], item["price"]["strike_price"]["label"])
print(item["other_chain"]["chain"], item["other_chain"]["price"], item["rating"])
it_stores = mm.stores(country="it")["data"]
print(it_stores["storefront"], it_stores["count"])
```

Captured in December 2026: "iphone 16" on mediamarkt.de, sold by MediaMarkt
and sorted by price, matched 348 products. The BOSCH WGG244ZECO washing
machine (product 2919001) was 499 EUR with a struck UVP of 1,179 EUR as shown
by MediaMarkt, 499 EUR at Saturn too, and rated 4.77 from 362 reviews.
MediaWorld (Italy) listed 157 stores. Failed calls and refused inputs are not
charged; a not-found is charged.

### 189. French, Belgian, Portuguese, Spanish and Swiss retail -- Fnac products, offers, reviews and store stock

Fnac (fnac.com, fnac.be in French or Dutch, fnac.pt, fnac.es and fnac.ch),
chosen with `site`; prices in EUR, CHF on fnac.ch. Product search, category,
hub and deal pages (Ventes Flash, Bons plans) with the site's sorts and
facet filters, the category and deal page map, one product in full (eco-part,
availability, marketplace summary and featured offers), the marketplace
offers of one product (new, used or refurbished; a used offer's seller name is
withheld where Fnac withholds it), product reviews, a product's stock at the
Fnac stores near a point or postcode, and the stores themselves. Prices are
the public prices shown to a visitor who is not logged in; strike prices as
shown by Fnac. Namespace `fnac`, 9 endpoints: `search`, `category`,
`categories`, `deals`, `product`, `offers`, `reviews`, `store_stock`,
`stores`. Credits: 1 per call; `reviews` 2. The request timeout is raised to
at least 180s. See the [Fnac API
page](https://scavio.dev/fnac-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/fnac-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
fn = client.fnac
res = fn.search("iphone 15")["data"]
print(res["total"], res["total_pages"])
item = fn.product(18573408)["data"]
print(item["title"], item["price"], item["availability"]["store_text"])
print(item["marketplace"]["offers"])
stock = fn.store_stock(18573408, postcode="69002")["data"]
print(stock["count"], stock["availability_counts"])
for s in stock["stores"][:3]:
    print(s["name"], s["distance_km"], s["stock_label"])
```

Captured in December 2026: "iphone 15" on fnac.com matched 11,425 products.
The Apple iPhone 15 128 GB (prid 18573408) was 809.99 EUR, with 40 used
offers from 403.99 EUR. Near postcode 69002 (Lyon) the site listed its stock
at 25 stores. Failed calls and refused inputs are not charged; a not-found is
charged.

### 190. French electronics and appliances -- Darty products, strike prices, offers, reviews and click and collect

Darty (darty.com, France). Product search, category listings and a
category's Bons Plans page with five sorts, Darty's category map, one product
in full (strike price with Darty's own label and explanation, delivery, click
and collect, other offers), every offer of one product from Darty and its
marketplace sellers, reviews after purchase or long-term reviews, click and
collect availability for a product near a French postcode, one store, the
store directory by region or city, and search suggestions. Strike prices and
their labels (e.g. Prix le plus bas sur 30j) are returned verbatim as shown
by Darty. France, EUR. Namespace `darty`, 11 endpoints: `search`, `category`,
`categories`, `deals`, `product`, `offers`, `reviews`, `store_stock`,
`store`, `stores`, `suggestions`. Credits: 1 per call; `offers` 2. The
request timeout is raised to at least 180s. See the [Darty API
page](https://scavio.dev/darty-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/darty-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
dt = client.darty
res = dt.search("lave linge")["data"]
print(res["total"], res["total_pages"])
item = dt.product(7460252)["data"]
print(item["title"], item["price"], item["strike_price"], item["strike_price_label"])
stock = dt.store_stock(7460252, "75001")["data"]
for s in stock["stores"][:3]:
    print(s["name"], s["distance_km"], s["pickup_text"])
reviews = dt.reviews(7460252, type="long_term")["data"]
```

Captured in December 2026: "lave linge" matched 1,440 products. The
Electrolux EW2F7814FA washing machine (codic 7460252) was 399.99 EUR with a
struck 479.99 EUR labelled "Prix le plus bas sur 30j" as shown by Darty. Near
postcode 75001 the site listed 5 stores for click and collect, the nearest 200
m away. Failed calls and refused inputs are not charged; a not-found is
charged.

### 191. UK and Irish electronics -- Currys prices, was prices, reviews and stores

Currys (currys.co.uk, GBP, `country="gb"`, and currys.ie, EUR,
`country="ie"`). Product search and listing pages (categories, brand pages,
deal pages) with five sorts, brand, type, rating, price and facet filters, one
product in full, product reviews, stores near a latitude and longitude,
search suggestions and the category map. Was prices and save texts are
returned verbatim as shown by Currys, with the date window the site gives.
Delivery options by postcode and store stock are not available. Namespace
`currys`, 7 endpoints: `search`, `category`, `product`, `reviews`, `stores`,
`suggestions`, `categories`. Credits: 1 per call; `search` 2. The request
timeout is raised to at least 180s. See the [Currys API
page](https://scavio.dev/currys-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/currys-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
cy = client.currys
res = cy.search("samsung galaxy buds")["data"]
print(res["total"], res["total_pages"])
for it in res["items"][:3]:
    print(it["id"], it["name"], it["price"], it["was_price_text"], it["rating"])
item = cy.product(10274386)["data"]
print(item["name"], item["price"], item["save_text"], item["was_price_text"])
near = cy.stores(53.4794, -2.2453)["data"]
print([(s["name"], s["distance_miles"]) for s in near["stores"][:3]])
```

Captured in December 2026: "samsung galaxy buds" matched 315 products on
currys.co.uk. The JVC LT-40CR350 40-inch TV (id 10274386) was 169 GBP with
"Save £50.99" and "Was £219.99 (from 06/05/26 to 29/09/26)" as shown by
Currys. The nearest store to central Manchester was Manchester Arndale, 0.3
miles away. Failed calls and refused inputs are not charged; a not-found is
charged.

### 192. Spanish PC and electronics -- PcComponentes prices, offers, stock and reviews in 6 storefronts

PcComponentes (pccomponentes.com and its .pt, .fr, .it, .de and .be
storefronts, chosen with `country`; Belgium in Dutch or French). Product
search with seven sorts and price, condition, seller type and brand filters,
one product in full (every offer, stock units and Spain store stock folded in,
strike price and the site's own 30, 60 and 90-day lowest prices as shown by
PcComponentes, PcComponentes' own review summary), product reviews, the
category map, category and brand listings, the weekly top offers (Spain only)
and one marketplace seller's store. Prices are EUR including VAT. Namespace
`pccomponentes`, 8 endpoints: `search`, `product`, `reviews`, `categories`,
`category`, `brand`, `deals`, `seller`. Credits: 1 per call. The request
timeout is raised to at least 180s. See the [PcComponentes API
page](https://scavio.dev/pccomponentes-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/pccomponentes-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
pc = client.pccomponentes
res = pc.search("ssd 1tb", sort="price_asc", condition="new")["data"]
print(res["total"], res["total_pages"])
item = pc.product(307638)["data"]
print(item["name"], item["price"], item["strike_price"], item["stock_units"])
print(item["lowest_prices"])
for o in item["offers"][:3]:
    print(o["seller"], o["price"], o["availability"])
fr = pc.product(307638, country="fr")["data"]
print(fr["site"], fr["price"])
```

Captured in December 2026: "ssd 1tb" (new, by price) matched 289 products on
pccomponentes.com. The Crucial BX500 1TB (product 307638) was 169.95 EUR with
a PVPR of 196.33 EUR and 18 units in stock, and a 30-day lowest price of
172.07 EUR, as shown by PcComponentes. Failed calls and refused inputs are not
charged; a not-found is charged.

### 193. Dutch and Belgian grocery -- Albert Heijn prices, Bonus offers, categories and stores

Albert Heijn (ah.nl, the Netherlands, and ah.be, Belgium, chosen with
`country`; Dutch, EUR). Product search with the shop's eleven orders and
brand, diet, allergy, Nutri-Score, price band, product type and Bonus filters,
one product in full, this week's Bonus offers (and next week's from midweek)
by Bonus category, the products of one Bonus group, the category tree,
category listings, stores in a city and one store. Bonus prices and was prices
are returned as shown by Albert Heijn; a Gall & Gall customer-card price is
returned apart as `member_price`. The personal Bonus Box is not included.
Namespace `albertheijn`, 8 endpoints: `search`, `product`, `bonus`,
`bonus_group`, `categories`, `category`, `stores`, `store`. Credits: 1 per
call. The request timeout is raised to at least 180s. See the [Albert Heijn
API
page](https://scavio.dev/albertheijn-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/albertheijn-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ah = client.albertheijn
res = ah.search("kaas", sort="PRICE_LOW_HIGH", bonus=True)["data"]
print(res["total"], res["total_pages"])
for it in res["items"][:3]:
    print(it["product_id"], it["title"], it["price"], it["was_price"], it["nutri_score"])
bonus = ah.bonus(category="kaas")["data"]
print(bonus["period"], [(p["title"], p["product_count"]) for p in bonus["promotions"][:3]])
be = ah.search("melk", country="be")["data"]
print(be["country"], be["total"])
```

Captured in December 2026: "kaas" with the Bonus filter matched 87 products
on ah.nl. Bonus week 49 (2026-11-30 to 2026-12-06) held 6 cheese promotions,
among them "Alle Old Amsterdam" across 20 products. Failed calls and refused
inputs are not charged; a not-found is charged.

### 194. Dutch grocery -- Jumbo Supermarkten prices, offers, categories and stores

Jumbo Supermarkten (jumbo.com online groceries, the Netherlands, EUR). Product
search with the shop's four orders (popularity, price, price per kg / l /
piece) and category, brand, on-offer and attribute filters, one product in
full, the current offers (week and season), the products of one promotion, the
category tree one level at a time, category listings, stores near a town or
city and one store. Offer prices are returned as shown by Jumbo. Namespace
`jumbo`, 8 endpoints: `search`, `product`, `offers`, `offer`, `categories`,
`category`, `stores`, `store`. Credits: 1 per call. The request timeout is
raised to at least 180s. See the [Jumbo Supermarkten API
page](https://scavio.dev/jumbo-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/jumbo-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
jm = client.jumbo
res = jm.search("melk", sort="unit_price_asc")["data"]
print(res["total"], res["total_pages"])
for it in res["items"][:3]:
    print(it["sku"], it["title"], it["price"], it["promo_price"], it["unit_price"], it["unit"])
offers = jm.offers()["data"]
print(offers["count"], offers["groups"])
near = jm.stores("Eindhoven")["data"]
```

Captured in December 2026: "melk" matched 331 products. The offers page held
165 promotions, 140 for the week and 25 for the season. Failed calls and
refused inputs are not charged; a not-found is charged.

### 195. Australian and New Zealand electronics -- JB Hi-Fi prices, store availability, deals and reviews

JB Hi-Fi (jbhifi.com.au, AUD, `country="au"`, and jbhifi.co.nz, NZD,
`country="nz"`). Product search, collection (category), brand and deal
listings with eight sorts and facet filters, one product in full, a product's
availability at chosen stores or the stores nearest a postcode (in stock and
on display flags per store; JB Hi-Fi shows no unit counts), the store list,
the category menus, the current catalogues, search suggestions and product
reviews. A was price is returned only when JB Hi-Fi shows one. SKUs and store
ids differ between the two markets. Namespace `jbhifi`, 11 endpoints:
`search`, `product`, `store_stock`, `stores`, `category`, `brand`, `deals`,
`categories`, `catalogues`, `suggestions`, `reviews`. Credits: 1 per call;
`store_stock` with a `postcode` 2, `reviews` by `sku` alone 2. The request
timeout is raised to at least 120s (180s on the listing, store, catalogue and
review endpoints). See the [JB Hi-Fi API
page](https://scavio.dev/jbhifi-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/jbhifi-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
jb = client.jbhifi
res = jb.search("airpods")["data"]
print(res["total"], res["total_pages"])
for it in res["items"][:3]:
    print(it["sku"], it["title"], it["price"], it["was_price"], it["in_stock_store_count"])
stock = jb.store_stock("apple-airpods-5", [99, 2])["data"]
print(stock["in_stock_count"], [(s["name"], s["in_stock"], s["on_display"]) for s in stock["stores"]])
nz = jb.search("airpods", country="nz")["data"]
```

Captured in December 2026: "airpods" matched 205 products on jbhifi.com.au.
Apple AirPods 5 was 219 AUD and showed as in stock at 214 stores; both stores
asked for (99 Claremont Quarter, WA, and 2 Camberwell, VIC) had it in stock. Failed calls and
refused inputs are not charged; a not-found is charged.

### 196. Spanish and Portuguese department store -- El Corte Ingles prices, PVPR, store stock and reviews

El Corte Ingles (elcorteingles.es, Spain, and elcorteingles.pt, Portugal,
chosen with `country`; EUR). Product search with the site's ten sorts (search
takes no filters), one product in full (variants, availability, delivery
estimate, returns), a product's stock at stores of a Spanish province or at
chosen stores (in stock and pickup flags with dates; El Corte Ingles shows no
unit counts), the store list, the category tree, category and brand listings
with facet filters, a category's discount page, search suggestions and
reviews (Spain only). The struck price is the PVPR, the supplier's recommended
retail price, returned as shown by El Corte Ingles. Namespace
`elcorteingles`, 10 endpoints: `search`, `product`, `store_stock`, `stores`,
`categories`, `category`, `brand`, `deals`, `suggestions`, `reviews`.
Credits: 1 per call. The request timeout is raised to at least 180s. See the
[El Corte Ingles API
page](https://scavio.dev/elcorteingles-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/elcorteingles-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
eci = client.elcorteingles
res = eci.search("funda movil")["data"]
print(res["total"], res["total_pages"])
item = eci.product("A200840930")["data"]
print(item["title"], item["price"], item["pvpr"], item["discount_percent"])
print(item["availability"]["delivery_date"], item["seller"]["name"])
stock = eci.store_stock("A200998377", province="08")["data"]
print(stock["in_stock_count"], [(s["name"], s["in_stock"], s["pickup_date"]) for s in stock["stores"][:3]])
```

Captured in December 2026: the LG OLED48G66LS 48-inch TV (A200840930) was
1,149 EUR with a PVPR of 1,899 EUR (39%) as shown by El Corte Ingles. A bath
towel (A200998377) was in stock at 2 of the 7 stores of province 08
(Barcelona). Failed calls and refused inputs are not charged; a not-found is
charged.

### 197. Australian discount department store -- Big W prices by state, deals and store stock

Big W (bigw.com.au, the Australian discount department store chain; AUD).
Product search with six sorts and in-stock, category, brand, deal and sold-by
filters, search suggestions, one product in full, prices for up to 150 product
codes in one call, category and brand listings, the category tree, deal
listings (clearance, price drop, big deal, lowest price in 7 or 14 days, new,
special: Big W's own labels), stores near a postcode, suburb or point, and a
product's stock at up to 10 stores (in stock, low stock or out of stock as
Big W shows it; no unit counts) with delivery options for a postcode. Prices
are national by default or per state (`state`); was prices, was dates,
savings and labels are returned as shown by Big W. Namespace `bigw`, 10
endpoints: `search`, `suggestions`, `product`, `prices`, `category`,
`categories`, `brand`, `deals`, `stores`, `store_stock`. Credits: 1 per call;
`product` 2; `store_stock` 2, 3 with a `delivery_postcode` and no
`delivery_suburb`. The request timeout is raised to at least 120s (180s on
`product`, `categories` and `store_stock`). See the [Big W API
page](https://scavio.dev/bigw-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/bigw-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
bw = client.bigw
res = bw.search("air fryer", sort="price_asc")["data"]
print(res["total"], res["max_page"])
prices = bw.prices(["6000502", "6017521", "447607"], state="WA")["data"]
print([(i["code"], i["name"], i["price"], i["was_price"]) for i in prices["items"]])
stock = bw.store_stock("6017521", ["0130", "0121"], delivery_postcode="2171")["data"]
print(stock["in_stock_count"], [(s["store_id"], s["in_store_status"]) for s in stock["stores"]])
clearance = bw.deals("clearance")["data"]
```

Captured in December 2026: "air fryer" matched 3,639 products. The Breville
Easy Flow kettle (code 6000502) was 69 AUD in WA. Product 6017521 showed as in
stock at both stores asked for, with a minimum delivery fee of 8 AUD to
postcode 2171. Failed calls and refused inputs are not charged; a not-found is
charged.

### 198. Sneaker and apparel marketplace -- GOAT size prices, recent sales and the catalogue

GOAT (goat.com, the sneaker and apparel marketplace; one global catalogue,
product text in English). Product search by keywords or style code with four
sorts and condition, brand, category, product type, gender, color, year,
size, price, instant-ship, under-retail and collection filters, one product
in full with a row per size, shoe condition and box condition (lowest price,
instant-ship lowest price, last sale and stock status, in GOAT's own codes),
the same size prices on their own, a product's recent sales (newest first,
20 a page, in US dollars in every market; no buyer data), the brands and the
category tree with GOAT's counts, the products GOAT recommends on a product's
page, and the countries and currencies GOAT lists. Prices are returned as
shown by GOAT in the market currency chosen by `country` and `currency` (14
currencies), with GOAT's own US dollar figure next to each; Scavio computes
none. GOAT shows no sellers. Namespace `goat`, 8 endpoints: `search`,
`product`, `prices`, `sales`, `brands`, `categories`, `related`, `countries`.
Credits: 1 per call; `product` 2 (1 when the size prices do not answer);
`countries` 0. The request timeout is raised to at least 120s. See the [GOAT
API
page](https://scavio.dev/goat-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/goat-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
goat = client.goat
res = goat.search("jordan 4")["data"]
print(res["total"], res["has_more"])
for it in res["items"][:3]:
    print(it["id"], it["name"], it["retail_price"], it["lowest_price"], it["instant_ship_lowest_price"])
item = goat.product(1730008)["data"]
print(item["name"], item["sku"], item["retail_price"], item["count"], item["in_stock_count"])
for row in item["prices"][:3]:
    print(row["size"], row["shoe_condition"], row["box_condition"], row["lowest_price"], row["last_sold_price"], row["stock_status"])
jp = goat.prices("1068308", country="JP")["data"]
print(jp["currency"], [(r["size"], r["lowest_price"], r["lowest_price_usd"]) for r in jp["prices"][:3]])
sales = goat.sales("990v6-made-in-usa-castlerock-m990gl6")["data"]
print([(s["size"], s["price"], s["purchased_at"]) for s in sales["sales"][:3]], sales["next_cursor"])
```

Captured in December 2026: "jordan 4" matched 1,040 products. The Air Jordan
4 Retro OG 'Bred' 2026 (product 1730008, style IX8180 001, retail 230 USD)
had 36 size and condition rows, 29 in stock; in size 10, new with the box in
good condition, GOAT showed a lowest price of 241 USD, an instant-ship lowest
price of 269 USD and a last sale of 241 USD. In Japan, size 10 of product
1068308 (slug 990v6-made-in-usa-castlerock-m990gl6) showed a lowest price of
39,930 JPY, GOAT's own figure 245.73 USD. Its recent sales came 20 a page in
US dollars, the newest a size 10 at 179 USD. Failed calls and refused inputs are not charged; a
not-found is charged.

### 199. Sneaker, apparel and collectibles marketplace -- StockX asks, bids and last sales by size

StockX (stockx.com, the resale marketplace for sneakers, apparel,
collectibles, trading cards and electronics). US market only, prices in US
dollars. Search by keywords or style id with four sorts and category, brand,
gender, condition, color, below-retail, Available Now, Xpress Ship, price and
size filters; one product's catalogue (style id, colorway, retail price,
release date as listed, every size with its conversions); the per-size market
numbers (lowest ask, highest bid and last sale, ask counts and lowest asks per
shipping speed, the price with StockX's processing fee, the annual average,
volatility, sales count and price premium, and the 90-day and 72-hour sales
counts); a category's or a brand's listing; and the filters StockX offers with
its counts. Every figure is returned as shown by StockX; Scavio computes none.
Product-level numbers in listings are taken across all sizes, so a highest bid
can be above the lowest ask. StockX caps a listing at 1,000 results, some
release dates are placeholders far ahead, and promoted tiles are kept in place
with `is_ad` true. StockX shows no sellers or buyers, so none are returned.
StockX's own developer API needs an approved seller account and an API key.
Namespace `stockx`, 6 endpoints: `search`, `product`, `market`, `category`,
`brand`, `filters`. Credits: 2 per call; `market` 2 with `style_id`, 4 with
`url_key` or `url` alone, 2 more when the size ladder runs onto a second page.
The request timeout is raised to at least 180s. See the [StockX API
page](https://scavio.dev/stockx-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/stockx-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
stockx = client.stockx
res = stockx.search("jordan 4", sort="most_active")["data"]
print(res["total"], res["total_capped"], res["page_count"], res["has_more"])
for it in res["items"][:3]:
    m = it["market"]
    print(it["url_key"], it["title"], it["is_ad"], m["lowest_ask"], m["highest_bid"], m["last_sale"])
item = stockx.product("nike-dunk-low-retro-white-black-2021")["data"]
print(item["title"], item["style_id"], item["retail_price"], item["release_date"], item["size_count"])
mk = stockx.market(style_id="IX8180-001", size_type="men")["data"]
print(mk["url_key"], mk["matched_by"], mk["count"], mk["pages_read"])
for row in mk["sizes"]:
    if row["size"] == "US M 10":
        std = row["asks"]["standard"]
        print(row["lowest_ask"], row["highest_bid"], row["last_sale"], std["count"], std["lowest_ask_with_processing_fee"])
        print(row["annual"]["sales_count"], row["annual"]["price_premium"], row["last_72_hours"]["sales_count"])
cats = stockx.filters()["data"]["categories"]
print([(c["slug"], c["count"]) for c in cats[:3]])
```

Captured in December 2026: "jordan 4" sorted most active hit StockX's cap of
1,000 results (25 pages of 40); the first page carried 48 tiles, 8 of them
promoted. The Jordan 4 Retro OG Bred (2026) led with a lowest ask of 218 USD,
a highest bid of 250 USD and a last sale of 252 USD, taken across all sizes.
The Nike Dunk Low Retro White Black Panda (style DD1391-100) listed a retail
price of 115 USD, a release date of 2021-03-10 and 24 sizes. By style id
IX8180-001 the market call matched that Jordan 4 and returned 25 men's sizes
from one page; in US M 10 StockX showed a lowest ask of 234 USD (248.02 USD
with the processing fee, 216 standard asks), a highest bid of 225 USD, a last
sale of 234 USD, 1,197 sales over the year at a price premium of 0.017 and 239
sales in the last 72 hours. Failed calls and refused inputs are not charged;
a not-found is charged.

### 200. Luxury and designer fashion -- SSENSE prices, sale prices and stock per size

SSENSE (ssense.com, the luxury and designer fashion retailer). 36 storefront
countries, chosen with `country` (default us), each in the currency SSENSE
shows for it, with `language` where a country has two (ca and ch en or fr, jp
en or ja, kr en or ko, cn en or zh); text comes back in that language as the
storefront shows it, not translated. Prices and sale depth differ by country.
Search by keywords within a department (`gender`: men, women or
everything-else), optionally within one designer, one category or the sale;
one designer's products; one category's products; the sale; every designer in
SSENSE's designer filter; and the category tree with the product count SSENSE
shows for each. Seven sorts, and `color` and `size` filters checked against the
listing's own filter (an unknown size or colour is refused with a 400, not
charged). Price, regular price, sale price, `price_source` (full_price or
markdown) and `final_sale` are returned as shown by SSENSE; Scavio computes no
discount. One product returns stock per size: exact units where the page shows
them, otherwise in stock plus the low-stock number SSENSE shows
(`stock_detail` says which), with garment measurements per size. A listing's
`total` can be null when SSENSE shows only the number of pages
(`total_pages`). SSENSE shows no reviews, so none are returned. SSENSE offers
no public API. Namespace `ssense`, 7 endpoints: `search`, `product`,
`designer`, `category`, `sale`, `designers`, `categories`. Credits: 1 per call.
The request timeout is raised to at least 180s. See the [SSENSE API
page](https://scavio.dev/ssense-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/ssense-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ssense = client.ssense
res = ssense.search("hoodie", "men", sort="price_desc")["data"]
print(res["currency"], res["total"], res["total_pages"], res["count"], res["facets"]["sale_count"])
for it in res["items"][:3]:
    print(it["id"], it["brand"]["name"], it["name"], it["price"], it["regular_price"], it["sale_price"])
item = ssense.product("19660831")["data"]
print(item["brand"]["name"], item["name"], item["style_code"], item["currency"])
print(item["price"], item["regular_price"], item["sale_price"], item["price_source"], item["final_sale"])
print(item["stock_detail"], [(v["size"], v["in_stock"], v["low_stock"]) for v in item["variants"]])
sale = ssense.sale("women", sort="discount_desc")["data"]
print(sale["total"], sale["items"][0]["price"], sale["items"][0]["regular_price"], sale["items"][0]["final_sale"])
cats = ssense.categories("women")["data"]["categories"]
print([(c["slug"], c["product_count"]) for c in cats])
designers = ssense.designers("men")["data"]
print(designers["count"], designers["designers"][0]["slug"])
```

Captured in December 2026 on the US storefront (USD): "hoodie" in the men's
department sorted by price, high to low, returned 120 products on page 1 of
11 with `total` null (SSENSE showed only the page count) and a sale count of
1,004; it led with a TOM FORD jacket at 3,390 USD, and the third row, a Rick
Owens jacket, showed 2,673 USD against a regular price of 2,970 USD. Product
19660831, a VETEMENTS hoodie (style code 262669M202006), showed 655 USD
against a regular price of 1,310 USD, `price_source` markdown and
`final_sale` false; `stock_detail` was in_stock_low_stock, with sizes XS to
XL in stock and low-stock numbers of 3, 2, 1 and 3 on XS to L. The women's
sale sorted by deepest discount counted 15,878 products and led with a 29 USD
T-shirt regularly 195 USD, marked final sale. The women's category tree
listed clothing (13,973 products), accessories (4,268), shoes (4,249) and bags
(2,676); the men's designer filter listed 342 designers. Failed calls and
refused inputs are not charged; a not-found is charged.

### 201. Pre-owned luxury fashion marketplace -- Vestiaire Collective listings, sold listings and sellers

Vestiaire Collective (vestiairecollective.com, the pre-owned luxury fashion
marketplace). One catalogue for every market: the buyer `country` (US, GB,
FR, DE, IT, ES, NL, SE, DK, CH, KR, HK, JP, SG, AU, CA; default US),
`currency` (12) and `language` (10) are chosen per call and echoed as
`market`. Item page prices depend on the buyer country, listings rank local
items first, and names, conditions and categories come back in the market
language as the site shows them. Search by keywords with four sorts and
`availability` (for sale, sold or all), filtered by designer, model,
universe, category, condition (the site's own grades), colour, material,
seller, size, where the item is, seller badge, vintage, direct shipping,
price bucket (0-100, 100-500 or 500+ in the market currency; the site offers
no exact minimum or maximum) and price drop; sold listings; one item; a
seller's public profile and listings; the designer directory and one
designer's listings; the category tree; one category's listings by id or by
catalog page path; and search suggestions. Prices are returned as shown by
Vestiaire Collective; `original_price` is the seller's own earlier price for
the item, never a retail price, and `price_drop_percent` is the site's own
figure. Sold listings are the ones Vestiaire Collective still shows, a
partial record. Vestiaire Collective counts at most 10,000 results
(`total_capped`) and serves results up to offset 1,000, so about 1,050
results are reachable per query: narrow with filters for more. Private
sellers are returned without name, username or picture; business sellers
with their shop name and username. There are no public seller reviews, price
history or fee breakdown, so none are returned. Vestiaire Collective offers
no public API. Namespace `vestiaire`, 10 endpoints: `search`, `sold`,
`product`, `seller`, `seller_listings`, `brands`, `brand`, `categories`,
`category`, `suggestions`. Credits: 1 per call; `category` by `path` 2 (the
catalog page is read first). The request timeout is raised to at least 120s.
See the [Vestiaire Collective API
page](https://scavio.dev/vestiaire-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/vestiaire-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
vc = client.vestiaire
res = vc.search("chanel bag", limit=12)["data"]
print(res["market"], res["total"], res["total_capped"], res["count"], res["price_stats"])
for it in res["items"][:3]:
    was = it["original_price"]
    print(it["id"], it["brand"]["name"], it["name"], it["price"]["formatted"], was and was["formatted"], it["price_drop_percent"])
item = vc.product("74535422")["data"]
print(item["name"], item["price"]["formatted"], item["original_price"]["formatted"], item["condition"]["name"])
print(item["measurements_text"], item["authentication"]["included"])
s = item["seller"]
print(s["segment"], s["country_iso"], s["products_sold"], s["products_listed"], s["sales_history"])
sold = vc.sold("hermes birkin", limit=12)["data"]
print(sold["total"], [(i["name"], i["price"]["formatted"]) for i in sold["items"][:2]])
seller = vc.seller("19199976")["data"]
print(seller["segment"], seller["badges"], seller["products_sold"], seller["products_listed"], seller["followers"])
cats = vc.categories("women")["data"]
print([(t["top_category_id"], t["name"], t["count"]) for t in cats["universes"][0]["top_categories"][:3]])
print([s["text"] for s in vc.suggestions("birk")["data"]["suggestions"][:3]])
```

Captured in December 2026 on the US market (USD): "chanel bag" reached
Vestiaire Collective's count of 10,000 results (`total_capped` true) with
listed prices from 105 to 95,300 USD. Its second row, a Chanel
Timeless/Classique leather crossbody bag (item 74535422), showed 987 USD
against the seller's own earlier price of 1,313 USD, a price drop of 25% as
shown. That item was graded "Good condition", measured width 7.3 in, height
4 in and depth 1.2 in, and `authentication.included` was false (the page
offered it as an option at checkout). Its seller was a private (C2C) seller
in the US, returned by id only, with 149 products sold and 45 listed, and a
six-month record of 163 sold, 156 shipped and 7 cancelled. "hermes birkin"
returned 689 sold listings still shown, led by a Birkin 25 leather bag at
16,903 USD (the listing's last price as shown). Seller 19199976, a business
(B2C) seller in Germany with the pro and direct-shipping badges, showed
14,231 products sold, 7,277 listed and 25,235 followers. The women's category
tree had 5 top categories, 52 categories and 144 subcategories, led by
clothing (209,937 listings counted, for sale and sold) and bags (96,955);
"birk" suggested birkin, birkin 25 and birkenstock. Failed calls and refused
inputs are not charged; a not-found is charged.

### 202. Online auction marketplace -- eBid listings, ended listings, sellers and stores

eBid (ebid.net, the online auction and fixed-price marketplace, founded in
the UK). One shared listing pool served through 23 country sites and the
`eu` hub, chosen per call with `country` (default `uk`); translated sites
answer in their own language, and every answer echoes `country` and `site`
(code, name, currency, language). Prices are returned as shown by eBid in
the seller's currency, with eBid's own estimate in the site currency when
the seller lists in another one (`converted`, `price_estimate`). Search
live listings (59 a page, eBid's own `total`, 9 sorts) filtered by category,
condition, price range in the site currency, buy-now only, item location,
postcode and distance, seller feedback score and description match; ended
listings (`completed`); one listing, live, ended or sold, with its bid
history (time and amount only) and the sale outcome as shown (method, date
and amount); the category tree with live listing counts; a member's public
profile, feedback (50 a page) and live listings; one store with its
listings; store search by name or owner and the store directory; and a
site's home page (featured, closing soon, new listings, and recently sold
on the uk and us sites only). Ended is not sold: eBid's ended list includes
listings that closed unsold, and a listing that ended with 0 bids did not
sell; open it with `listing` for its bids and the sale outcome. Bidder,
buyer and asker usernames are never returned, feedback never names the
other party, and profiles carry no town or profile text. eBid runs a
developer portal that needs registration and a token. Namespace `ebid`, 10
endpoints: `search`, `completed`, `listing`, `categories`, `seller`,
`seller_feedback`, `seller_listings`, `store`, `stores`, `home`. Credits: 1
per call. The request timeout is raised to at least 180s. See the [eBid API
page](https://scavio.dev/ebid-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/ebid-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
eb = client.ebid
res = eb.search("lego", sort="price_asc")["data"]
print(res["site"]["currency"], res["total"], res["page_size"], res["pages"])
print([(c["name"], c["category_id"], c["count"]) for c in res["categories"][:3]])
for it in res["items"][:2]:
    price = it["buy_now_price"] or it["bid_price"]
    print(it["listing_id"], it["title"], price["text"], price["converted"], it["shipping"]["text"])
ended = eb.completed("lego")["data"]
print(ended["total"], ended["sort"])
for it in ended["items"][:2]:
    print(it["title"], it["price"]["text"], it["price_estimate"]["text"], it["closed_at"])
item = eb.listing("230666573")["data"]
print(item["status"], item["title"], item["bid_price"]["text"], item["bid_price"]["estimate"]["text"])
print(item["bids"], item["reserve_text"], item["condition_text"], item["item_location"], item["views"])
print(item["shipping"]["services"][0]["text"], item["bid_history"], item["sale"])
seller = eb.seller("gusfirefly", country="us")["data"]
print(seller["feedback_score"], seller["positive_percent"], seller["positive"], seller["neutral"], seller["negative"])
print(seller["account_status"], seller["member_since"], seller["listings_running"], seller["seller_country"])
fb = eb.seller_feedback("gusfirefly", country="us")["data"]
print(fb["page_size"], fb["has_more"], [(f["rating"], f["role"], f["comment"]) for f in fb["items"][:2]])
store = eb.store("CoinOtter")["data"]
print(store["name"], store["total"], [(c["name"], c["count"]) for c in store["store_categories"][:2]])
cats = eb.categories("coins-banknotes")["data"]
print(cats["name"], cats["category_id"], cats["total_listings"], [(c["name"], c["count"]) for c in cats["subcategories"][:2]])
```

Captured in December 2026: on the uk site (GBP) "lego" counted 1,276 live
listings (59 a page, 22 pages), with Toys & Hobbies (category 17, 680
listings) leading the category counts. A Star Wars AT-AT building guide
showed a buy-now price of £14.65, eBid's estimate converted from the
seller's currency (`converted` true), with free shipping. "lego" ended
listings numbered 375, newest closed first; the first two, closed on 5
December 2026, were priced US$29.00 and US$45.00 by their seller with eBid's
estimates of £22.36 and £34.69 (ended, not necessarily sold). Listing
230666573, an Australian 1935 one penny coin, was live at a bid price of
A$0.45 (about £0.23) with 0 bids, No Reserve, Used, located in Australia,
104 views and Economy Air shipping to the United Kingdom at A$6.50 (£3.32);
its bid history was empty and it had no sale. On the us site, member
gusfirefly showed a feedback score of 27,718 at 100% positive (27,763
positive, 43 neutral, 45 negative), the PLATINUM tier, member since 8
November 2010, 266 listings running and the United States as country; the
newest feedback rows were positive with the member as SELLER. Store
CoinOtter listed 322 items under its own categories (Farthing 78, Penny
97), and the Coins & Banknotes category (642) counted 31,871 live listings,
Banknotes 1,720 of them. Failed calls and refused inputs are not charged; a
not-found is charged.

### 203. Fixed-price marketplace -- Bonanza listings, sold listings, booths and coupons

Bonanza (bonanza.com, the US fixed-price marketplace; no auctions). Prices
are returned in USD as shown by Bonanza; with `currency` (CAD, GBP, EUR,
MXN, AUD, BRL or INR) Bonanza's own display conversion is returned at the
rate it states (`currency.rate_usd`), labelled as converted. Search listings
by keyword and / or category (60 a page plus the Featured rows Bonanza
places on top, flagged `featured`; 5 sorts; price range, free shipping and
item-specific `traits` filters); listings sold within the last year
(`sold`, the price shown on the sold listing; Bonanza shows no sale date,
so none is returned); the refinements Bonanza shows (`filters`: categories,
item specifics and price ranges with counts); one listing with condition,
stock, item specifics, shipping, variations, the seller's booth and, with
`include_description`, the seller's description as plain text; the
category list and one category's listings; a seller's booth (24 listings a
page, searchable, with an optional `include_profile`); a user's feedback
(star counts, dated rows with the item, never the buyer's name); search box
suggestions; and coupons (`deals`: the coupons page, or listings that carry
a seller coupon). With a price range, free shipping or traits Bonanza
serves only page 1 (`first_page_only` true, `has_more` false), and some
categories serve only page 1 as well. `ebay_price_stated_by_seller` is the
price the seller states the item sells for on eBay, as Bonanza shows it;
Bonanza does not check it. A booth's feedback figure includes ratings
imported from other marketplaces (`feedback.imported_from_other_sites`).
Avatars, contact links and buyer or reviewer names are never returned, and
emails and phone numbers in free text are replaced by `[removed]`.
Bonanza's API needs developer registration. Namespace `bonanza`, 10
endpoints: `search`, `sold`, `filters`, `listing`, `categories`,
`category`, `booth`, `seller_feedback`, `suggestions`, `deals`. Credits: 1
per call; `listing` with `include_description` and `booth` with
`include_profile` 2. The request timeout is raised to at least 180s. See
the [Bonanza API
page](https://scavio.dev/bonanza-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/bonanza-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
bz = client.bonanza
res = bz.search("nintendo switch", sort="price_asc")["data"]
print(res["total"], res["page_size"], res["total_pages"], res["featured_count"], res["first_page_only"])
for it in [i for i in res["items"] if not i["featured"]][:2]:
    print(it["listing_id"], it["title"], it["price"], it["shipping"]["text"])
sold = bz.sold("pokemon")["data"]
print(sold["total"], sold["sold_note"])
print([(it["title"], it["price"]) for it in sold["items"][:2]])
filters = bz.filters("nintendo switch")["data"]
print([(t["name"], t["trait_id"], len(t["values"])) for t in filters["traits"][:3]])
item = bz.listing("776539556", include_description=True)["data"]
print(item["status"], item["price"], item["price_range"], item["condition"], item["stock_text"])
print(item["shipping"]["text"], item["ebay_price_stated_by_seller"], item["bcredits_price"])
print(item["seller"]["booth"], item["seller"]["user_id"], item["seller"]["transactions"], item["description_status"])
booth = bz.booth("RetroGamersUS", query="zelda", include_profile=True)["data"]
print(booth["total"], booth["feedback_count"], booth["membership"], booth["profile"]["joined"])
fb = bz.seller_feedback("32059770")["data"]
print(fb["feedback"], fb["stars"]["5"], [(r["rating"], r["left_by"], r["date"]) for r in fb["rows"][:2]])
cat = bz.category("139973", sort="newest")["data"]
print(cat["total"], cat["total_pages"], cat["count"], cat["featured_count"])
print(bz.suggestions("kitchenaid")["data"]["terms"][:3])
deals = bz.deals()["data"]
print(deals["mode"], deals["coupon_count"], [(c["discount"], c["booth"]) for c in deals["coupons"][:2]])
```

Captured in December 2026: "nintendo switch" sorted by price counted 765
listings (60 a page, 13 pages) with 8 Featured rows on top; the first
organic rows were priced $2 (calculated shipping) and $3.43 ($7.49
shipping) as shown by Bonanza. "pokemon" returned 61 listings sold in the
last year, the first two shown sold at $478 and $567, with no sale dates.
The "nintendo switch" filters listed item specifics such as Color, Brand
and Model. Listing 776539556, a Super Nintendo game, was available at
$29.99 (variations $29.99 - $36.99), Brand New, 999 in stock, $5.50 via
USPS Ground Advantage; the seller stated a $32.99 eBay price and Bonanza
showed a bCredits price of $26.99; booth RetroGamersUS showed 2,070 Bonanza
transactions. That booth had 35 listings matching "zelda", a feedback
figure of 3,146 (2,983 of them imported from other marketplaces, 164 on
Bonanza), Bonanza Gold Pro Member, joined 3 May 2018; 3,128 of its ratings
were five stars. Category 139973 (Video Games) counted 18,527 listings
over 167 pages. "kitchenaid" suggested kitchenaid dishwasher control and
kitchenaid food processor, and the coupons page featured 10 coupons across
18 categories, such as $1 off and 10% off. Failed calls and refused inputs
are not charged; a not-found is charged.

### 204. Music database and record marketplace -- Discogs releases, marketplace listings and sellers

Discogs (discogs.com, the music database and record marketplace for
vinyl, CDs and cassettes; one global site, visitor figures in USD as shown
by Discogs). Search the Discogs database (25 a page; `type` all, release,
master, artist or label, with format, genre, style, country, year and
decade filters; search rows carry no prices); one release with its
tracklist, formats, labels and catalogue numbers, identifiers, credits,
have / want counts, rating, the marketplace's for-sale count and lowest
price, and the release page's Statistics box as shown by Discogs (last sold
date and the lowest / median / highest sold price; the full sales history
needs a Discogs login and is not returned); one master release with the
first 40 of its versions (`versions_total` gives the full count); one
artist or label with its profile and the first 25 of its discography
(`discography_total` / `releases_total` give the full count; a label keeps
the business contacts Discogs lists); the marketplace offers for one
release (25, 50, 100 or 250 a page, filtered by ships-from country, media
grade or seller currency), each in the seller's own currency with the
"about $X" USD figure Discogs shows, media and sleeve condition, ships-from
country and the seller's public username, id and rating; one marketplace
listing; a marketplace search across every seller (the first 25 listings
only, with the total, facets and price buckets; later pages are not
available); a seller's storefront (rating, payment methods, ships-from
country, inventory, listings, and the business name and registration id
when Discogs shows a Business Seller block); and a seller's feedback (3 /
6 / 12-month counts, rating, comment and dates, filterable by rating).
Buyer names, avatars, seller locations and seller terms are never
returned. Discogs runs a developer API that needs a registered app for most
uses, with per-minute limits. Namespace `discogs`, 10 endpoints: `search`, `release`, `master`,
`release_listings`, `listing`, `marketplace_search`, `artist`, `label`,
`seller`, `seller_feedback`. Credits: 1 per call. The request timeout is
raised to at least 180s. See the [Discogs API
page](https://scavio.dev/discogs-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/discogs-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
dg = client.discogs
res = dg.search("nirvana nevermind", type="release", format="Vinyl")["data"]
print(res["total"], res["total_pages"], res["per_page"])
for r in res["results"][:2]:
    print(r["release_id"], r["title"], r["released"], r["country"], r["labels"][0]["catalog_number"])
rel = dg.release("249504")["data"]
print(rel["title"], rel["country"], rel["released"], rel["community"]["have"], rel["community"]["want"])
print(rel["statistics"])
print(rel["marketplace"]["for_sale_count"], rel["marketplace"]["lowest_price"])
offers = dg.release_listings("249504", sort="price_asc")["data"]
print(offers["total"], offers["has_more"])
for o in offers["listings"][:2]:
    print(o["price"], o["currency"], o["media_condition"], o["ships_from"], o["about_total_usd"])
master = dg.master("13814")["data"]
print(master["title"], master["versions_total"], master["versions_count"], master["marketplace"]["lowest_price"])
item = dg.listing("3742297405")["data"]
print(item["price"], item["currency"], item["shipping"]["price_usd"], item["media_condition"], item["ships_from"])
print(item["release"]["title"], item["release"]["released"], item["seller"]["username"])
market = dg.marketplace_search("miles davis kind of blue", format="Vinyl", sort="price_asc")["data"]
print(market["total"], market["count"], market["more_on_discogs"], market["price_buckets"][:2])
artist = dg.artist("125246")["data"]
print(artist["name"], artist["discography_total"], artist["discography_count"], artist["marketplace"]["for_sale_count"])
label = dg.label("281")["data"]
print(label["name"], label["releases_total"], label["releases_count"], label["parent_label"]["name"])
seller = dg.seller("recordsale-de")["data"]
print(seller["rating_percent"], seller["ratings_count"], seller["inventory_total"], seller["business_name"])
fb = dg.seller_feedback("decks.de")["data"]
print(fb["counts"], fb["recent"]["negative"], [(r["rating"], r["feedback_date"]) for r in fb["feedback"][:2]])
```

Captured in December 2026: "nirvana nevermind" as vinyl releases counted
297 results over 12 pages. Release 249504, the 1987 UK 7" of Never Gonna
Give You Up, showed 4,200 have and 598 want, 117 copies for sale from
$0.65, and a Statistics box of lowest $0.45, median $2.58 and highest
$11.69 sold, as shown by Discogs; its 118 offers sorted by price started at
GBP 0.50 (Very Good, ships from the United Kingdom, about $42.21 with
shipping as shown by Discogs) and SEK 10. Master 13814 (Nevermind) had 893
versions, of which the first 40 are returned, with a lowest price of $0.50.
Listing 3742297405 was a 1969 German release of Can's Monster Movie at
EUR 6,585.60 in Good condition, shipped from Germany. The marketplace
search for "miles davis kind of blue" on vinyl counted 2,742 listings and
returned the first 25. Artist 125246 (Nirvana) had 130 main releases (the
first 25 returned) and 22,839 items for sale; label 281 (Blue Note) had
19,846 releases under Capitol Music Group. Seller recordsale-de showed a
99.8% rating from 399,558 ratings and 1,364,066 items, as the business
recordsale & musicberlin GmbH; seller decks.de had 36,269 ratings (38
negative, 7 of them in the last 12 months). Failed calls and refused
inputs are not charged; a not-found is charged.

### 205. Live-shopping marketplace -- Whatnot listings, live shows and sellers

Whatnot (whatnot.com, the live-shopping marketplace: live auction shows
and buy it now listings). Every list is the first page only, because
Whatnot loads more by scrolling and has no page parameter; narrow with
filters, sorts or price bands instead. Search listings by keyword (24 a
page; sorts relevance, price_asc, price_desc, newest; filters
buying_format, price_min / price_max, condition, category, ship_from,
premier_shop) with Whatnot's total (counts stop at 600,000 for very broad
queries and `total_note` says so) and facets; `country` us (default), gb,
ca, de, au, fr, nl or at reads `search` and `listing` as a visitor in that
market. Prices are in the listing's own currency, as shown by Whatnot (USD,
GBP, CAD, EUR or AUD); Whatnot does not convert them for price sorts or
filters. In another market only the default best-match order puts that
market's local sellers first; with an explicit sort rows come from all
sellers, many of them in USD. One listing with its price, price type
(starting price for an auction, buy it now price), condition, attributes,
the show it is sold in, the seller and more of the seller's listings
(shipping cost is not returned: Whatnot prices it for a buyer address).
Live shows by keyword (live or upcoming, sorted by Whatnot's
recommendation or viewers, filtered by category tag ids); one category's
shows (live first, then upcoming, with `live_count` / `upcoming_count`);
one show (title, status, start time, viewers, tags, and its shop's first
items with flash-sale and giveaway counts); Whatnot's top-level categories
with subcategories and show counts. A seller profile (rating, review
count, followers, sold count, average ship days, Premier Shop, badges,
live now; display name and bio only for accounts Whatnot marks as business
sellers), a seller's shop (the first 20 listings with facets), a seller's
latest reviews (overall, shipping, packaging and accuracy ratings, text,
seller response and date; reviewers are never returned) and a seller
search by username (accounts without sales are left out). Bidder, buyer,
reviewer, viewer and chat names, avatars and pickup addresses are never
returned. Live bids, timers and winners are shown only to signed-in
viewers, and sold prices and price history are not shown to visitors, so
none of them is returned. Whatnot's own Seller API covers a seller's own
data, uses a per-seller token and is not accepting new applicants. Namespace `whatnot`, 10 endpoints: `search`,
`listing`, `shows`, `category_shows`, `show`, `categories`, `seller`,
`seller_shop`, `seller_reviews`, `seller_search`. Credits: 1 per call;
`search` and `listing` with `country` set to another market (gb, ca, de,
au, fr, nl or at) 2. The request timeout is raised to at least 180s. See
the [Whatnot API
page](https://scavio.dev/whatnot-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/whatnot-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
wn = client.whatnot
res = wn.search("charizard", sort="price_desc", buying_format="auction")["data"]
print(res["market"], res["total"], res["count"], res["has_more"])
for it in res["items"][:2]:
    print(it["title"], it["format"], it["price"], it["price_type"])
item = wn.listing("TGlzdGluZ05vZGU6MjY5MjIwMDYwNg==")["data"]
print(item["title"], item["format"], item["price"], item["condition"], item["accepts_offers"])
print(item["attributes"], item["seller"]["rating"], item["seller"]["review_count"], len(item["more_from_seller"]))
shows = wn.shows("jordan", status="upcoming")["data"]
print(shows["live_total"], shows["upcoming_total"], shows["count"])
cat = wn.category_shows("pokemon_cards")["data"]
print(cat["category"]["label"], cat["category"]["tag_id"], cat["live_total"], cat["upcoming_total"], cat["live_count"])
show = wn.show("21a2274f-7e60-4982-abb0-f808b6aa220f")["data"]
print(show["status"], show["viewers"], show["categories"], show["shop"]["total"], show["shop"]["count"])
for c in wn.categories()["data"]["categories"][:2]:
    print(c["name"], c["label"], c["tag_id"], c["show_count"], len(c["subcategories"]))
seller = wn.seller("clovrcards")["data"]
print(seller["display_name"], seller["rating"], seller["review_count"], seller["followers"], seller["sold_count"])
shop = wn.seller_shop("clovrcards")["data"]
print(shop["total"], shop["count"], [(i["title"], i["price"]) for i in shop["items"][:1]])
reviews = wn.seller_reviews("clovrcards")["data"]
print(reviews["total"], [(r["overall"], r["shipping"], r["reviewed_at"]) for r in reviews["reviews"][:2]])
found = wn.seller_search("sneakers")["data"]
print(found["count"], found["accounts_left_out"], [(s["followers"], s["sold_count"], s["rating"]) for s in found["sellers"][:2]])
```

Captured in December 2026 as a US visitor: "charizard" auction listings
sorted by price, highest first, counted 511 matches and returned the first
24; the top starting price was JPY 10,800,000 for a graded Crystal
Charizard card, ahead of rows at USD 12,000, each in its seller's currency
as shown by Whatnot. Listing 2692200606, a used pair of Jordan 1 Low in
size 14M, was buy it now at USD 949 with offers accepted, from a seller
rated 4.8 over 7,918 reviews, with 10 more of the seller's listings.
Upcoming shows for "jordan" counted 4,970 (127 live). The pokemon_cards
category (tag 907, under Trading Card Games) had 435 live and 88,691
upcoming shows, and its first page was 24 live shows. The show
21a2274f-7e60-4982-abb0-f808b6aa220f was live with 111 viewers, its shop
holding 404 items (the first 24 returned, 6 of them flash sales). The
categories endpoint listed 24 top-level categories, the first Women's
Fashion with 61,519 shows and 21 subcategories. The business seller
clovrcards (Clovr Cards) showed a rating of 5 from 31,690 reviews, 236,269
followers and 126,054 items sold; its shop held 32 listings (the first 20
returned) and its reviews returned the latest 24 of 31,690, without
reviewer names. A seller search for "sneakers" returned 23 sellers and
left out 1 account without sales. Failed calls and refused inputs are not
charged; a not-found is charged.

### 206. Menswear resale -- Grailed listings, sold prices, sellers and designers

Grailed (grailed.com, the menswear and womenswear resale marketplace for
designer, streetwear and vintage clothing; one global storefront, prices
in US dollars as shown by Grailed). Search listings for sale (40 a page,
pages 1-25, 1,000 results per query as on Grailed; sorts most_relevant,
latest_activity, new, heat, price_asc, price_desc; filters designers,
category, size, condition, department, strata, location (ships from),
badges and price_min / price_max) with Grailed's total, facets and price
range. One listing (by `listing_id` or `url`) with its price, earlier
prices, size, condition, designers, category, photos, the shipping price
per buyer region and the seller's public stats; on a sold listing
`sold_price` and `sold_shipping_price` as shown by Grailed, and the
seller rating left on it without who left it. Up to 30 similar listings.
A seller's rated sales, newest first, 25 a page: rating, note and tags,
date and the listing with `sold_price_incl_shipping` as the feed shows
it; sales without a rating do not appear. A seller's public stats (by
`seller_id`, `listing_id` or `url`; by `seller_id` the seller needs at
least one rated sale, otherwise a charged 404 asks for a `listing_id`)
and a seller's listings for sale (the first 30 and the total; there is
no next page). A designer's page (bio, followers, total and the first 40
listings; designer pages ignore sort, so use `search` with `designers`
for other orders and deeper pages), a category page (total and the first
40 listings), Grailed's designer directory (7,315 designers, filtered by
`query`) and the category tree with size charts. Sellers are returned by
id and username with their public stats; real names, avatars, addresses,
payment details, buyer identities and listing descriptions are never
returned. Keyword search of sold listings and seller profile pages need
a Grailed sign-in and are not available. Grailed has no public API. Namespace `grailed`, 10 endpoints: `search`,
`listing`, `similar`, `seller_sales`, `seller`, `seller_listings`,
`designer`, `category`, `designers`, `categories`. Credits: 1 per call;
`search` pages 6-10 2, 11-15 3, 16-20 4 and 21-25 5; `seller_listings` by
`seller_id` 2 (by `listing_id` or `url` 1). The request timeout is raised
to at least 180s. See the [Grailed API
page](https://scavio.dev/grailed-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/grailed-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
gr = client.grailed
res = gr.search("rick owens geobasket", sort="price_asc")["data"]
print(res["total"], res["total_pages"], res["count"], res["has_more"], res["price_range"])
for it in res["items"][:2]:
    print(it["title"], it["price"], it["designer_names"], it["size"], it["condition"], it["location"])
item = gr.listing(106008416)["data"]
print(item["title"], item["status"], item["price"], item["sold_price"], item["sold_shipping_price"])
print(item["condition"], item["shipping"]["us"], item["seller"]["rating_average"], item["seller"]["rating_count"])
similar = gr.similar(114379905)["data"]
print(similar["count"], [(i["title"], i["price"]) for i in similar["items"][:2]])
sales = gr.seller_sales(11211389)["data"]
for s in sales["sales"][:2]:
    print(s["rating"], s["tags"], s["rated_at"], s["listing"]["title"], s["listing"]["sold_price_incl_shipping"])
seller = gr.seller(listing_id=114379905)["data"]["seller"]
print(seller["location"], seller["sold_count"], seller["rating_average"], seller["rating_count"], seller["badges"])
shop = gr.seller_listings(listing_id=114379905)["data"]
print(shop["total"], shop["count"], [(i["title"], i["price"]) for i in shop["items"][:2]])
designer = gr.designer("rick-owens")["data"]
print(designer["designer"]["name"], designer["follower_count"], designer["total"], designer["count"])
cat = gr.category("low-top-sneakers")["data"]
print(cat["category"]["category_paths"], cat["total"], cat["count"], cat["facets"]["designers"][:3])
print(gr.designers("margiela")["data"]["designers"])
tree = gr.categories()["data"]
print(tree["count"], [(c["path"], len(c["subcategories"])) for c in tree["categories"][:3]])
print(tree["size_charts"]["footwear"][0])
```

Captured in December 2026: "rick owens geobasket" sorted by price,
lowest first, counted 1,152 listings for sale over 25 pages of 40, priced
from USD 162 to USD 14,321; the first was a worn pair in size 8 at USD
162, shipping from Asia. Listing 106008416, an Eastpak x Walter Van
Beirendonck mini bag in new condition, was sold: `sold_price` USD 220 and
`sold_shipping_price` USD 39 as shown by Grailed, from a seller rated 5
over 48 ratings. Listing 114379905 had 30 similar listings, the first two
Maison Margiela Replica GAT low tops at USD 699. The rated sales of seller
11211389 returned 25 a page, newest first; the first was that same bag at
USD 259 with shipping included as the feed shows it, rated 5 with the
tags item-as-described and fast-shipper, without who left the rating. The
seller of listing 114379905 showed 5,845 sales and a 4.9 average over
2,328 ratings, and its listings for sale returned the first 30 of 3,421
(the listing passed is left out of both). The rick-owens designer page
counted 59,345 listings for sale and 1,320,163 followers and returned the
first 40; the low-top-sneakers category counted 313,215, with Nike first
in the designer facet at 39,381. "margiela" matched 1 of 7,315 designers
(Maison Margiela, 48,462 listings), and the category tree held 14
top-level categories (6 menswear, 8 womenswear) with their size charts.
Failed calls and refused inputs are not charged; a not-found is charged.

### 207. Women's clothing resale -- Curtsy listings, brands, closets and seller reviews

Curtsy (curtsyapp.com, the US women's clothing resale app; US listings,
prices in US dollars as shown by Curtsy). Search listings for sale by
keywords (24 a page, pages 1-100; sorts featured, recent, popularity,
price_asc, price_desc; optionally within a `category` path or up to 5
`brand_id`s; filters size, shoe_size, pant_size, color, price_min /
price_max, nwt, free_shipping, occasion, formality, length and sleeve). A
brand name in the keywords opens that brand's page, reported as
`page_type` and `redirected_to`. One brand's, one category's or one of
Curtsy's editorial collections' listings with the same sorts and pages.
Curtsy shows no totals: `has_more` is true when a page came back full or
nearly full (20 or more), because Curtsy leaves out listings that sold
after the page was built. One listing (by `id` or `url`) with `price`,
`price_with_fees` (the price with Curtsy's buyer fee, as shown by
Curtsy), `buyer_fee`, `retail_price` (as entered on the listing),
`shipping_price`, condition, size, brand, category, badges, images and
the seller's public stats; `include_comments=True` adds the comments
(text and date only). Up to 50 similar listings. A seller's closet (the
listings for sale, 50 a page, and the public stats) and all the reviews
Curtsy shows for a seller in one answer (rating, label, text, date,
shipped label, compliments and problems; reviews Curtsy marks private
are dropped and counted in `private_dropped`). Curtsy's brand directory
(about 5,000 brands, by letter), the category tree (3 levels), search
suggestions and trending searches. Every seller is a private individual:
only the seller id and the closet's public stats (joined, last seen,
sales, purchases, positive ratings, time to ship, response time, loves,
item and review counts) are returned, never a name, handle, photo,
birthday, bio or body measurement, and never who wrote a review or a
comment. Sold listings and sold prices are not shown on Curtsy without
an account and are not available. A price sort on the largest brands can
take Curtsy over a minute and ends in an uncharged 502; recent,
popularity and featured answer in seconds. Curtsy publishes no public
API. Namespace `curtsy`, 12 endpoints: `search`,
`product`, `similar`, `brand`, `category`, `collection`, `closet`,
`seller_reviews`, `brands`, `categories`, `suggestions`, `trending`.
Credits: 1 per call; `product` with `include_comments` 2 (1 when the
comments do not answer, `comments_read` false). The request timeout is
raised to at least 180s. See the [Curtsy API
page](https://scavio.dev/curtsy-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/curtsy-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ct = client.curtsy
res = ct.search("red dress", sort="price_asc")["data"]
print(res["page_type"], res["redirected_to"], res["count"], res["has_more"])
for it in res["items"][:2]:
    print(it["id"], it["price"], it["shipping_price"], it["size"], it["seller_id"])
item = ct.product("XKLVmgckr0", include_comments=True)["data"]
print(item["title"], item["condition"], item["size"], item["brand"]["name"])
print(item["price"], item["price_with_fees"], item["buyer_fee"], item["retail_price"], item["shipping_price"])
print(item["badges"], item["seller"]["seller_id"], item["seller"]["positive_ratings"], item["comments_read"])
similar = ct.similar("XKLVmgckr0")["data"]
print(similar["count"], [(i["title"], i["price"], i["price_with_fees"]) for i in similar["items"][:2]])
brand = ct.brand("free-people")["data"]
print(brand["brand"]["name"], brand["count"], brand["has_more"])
print([(i["price"], i["price_with_fees"]) for i in brand["items"][:2]])
cat = ct.category("/footwear", size="8")["data"]
print(cat["category"]["name"], cat["size_filter"], cat["filters"]["shoe_size"], len(cat["subcategories"]))
col = ct.collection("NJWfxwpxrH", slug="hiking-layers")["data"]
print(col["collection"]["name"], col["collection"]["curated_by_curtsy"], col["count"])
closet = ct.closet("0C7Dv1HWNQ")["data"]
s = closet["seller"]
print(s["joined"], s["sales"], s["positive_ratings"], s["time_to_ship"], closet["count"], closet["has_more"])
reviews = ct.seller_reviews("vY8q0ubhYQ")["data"]
print(reviews["review_count"], reviews["count"], reviews["private_dropped"])
for r in reviews["reviews"][:2]:
    print(r["rating"], r["rating_label"], r["date"], r["shipped_label"])
brands = ct.brands("f")["data"]
print(brands["total_brands"], brands["count"], [(b["name"], b["route"]) for b in brands["brands"][:3]])
tree = ct.categories()["data"]
print(tree["top_level"], tree["count"], [c["path"] for c in tree["categories"][:3]])
print([(s["type"], s["text"]) for s in ct.suggestions("lulu")["data"]["suggestions"][:4]])
print(ct.trending()["data"]["searches"])
```

Captured in December 2026: "red dress" opened Curtsy's /style/red-dress
page (`page_type` search); sorted by price, lowest first, the first page
held 24 listings from USD 1, with `has_more` true. Listing XKLVmgckr0,
Free People barrel flare jeans in size 26 marked Never Worn, was USD 35:
`price_with_fees` USD 39.50 with a `buyer_fee` of USD 4.50 as shown by
Curtsy, `retail_price` USD 98.01 as entered on the listing, shipping USD
0 and a cart_adds badge of 3; its seller, by id only, showed 97% positive
ratings, and the comments were read. Curtsy showed 50 similar listings,
the first two Free People barrel jeans at USD 70 (USD 77.64 and USD 77.48
with Curtsy's buyer fee, as shown by Curtsy). The free-people brand page
returned 24 listings with `has_more` true. The /footwear category with
size 8 sent the size as a shoe size (`size_filter` shoe_size) and listed
9 subcategories. The Hiking Layers collection, curated by Curtsy,
returned 24 listings. Closet 0C7Dv1HWNQ showed a seller who joined in
Mar 2025 with 4 sales, 100% positive ratings and 1.2 days to ship, and 15
listings for sale on one page. For seller vY8q0ubhYQ Curtsy counted 88
reviews: 82 were returned and 6 private ones dropped; the first two were
rated 5 (Positive), shipped in 2 days and in 1 day, without who wrote
them. The letter f held 176 of 5,086 brands, the category tree 14
top-level categories and 498 in all, "lulu" returned 10 suggestions led
by the brands lulus and lulu, and Curtsy showed 10 trending searches.
Failed calls and refused inputs are not charged; a not-found is charged.

### 208. Music gear marketplace -- Reverb listings, Price Guide, shops and reviews

Reverb (reverb.com, the music gear marketplace for guitars, pedals,
synths and pro audio; new, used and vintage). One global store priced
for the buyer: `currency` USD (default), GBP, EUR, JPY, AUD or CAD,
`shipping_region` the buyer's country as a 2-letter code (default the
Continental U.S.; a multi-country region is refused) and `language` en,
de, fr, es, it or ja (Reverb's condition names and filter labels only;
listing titles stay as the seller wrote them). Prices, shipping and
totals are Reverb's own for that buyer, and the market is echoed back.
Search listings by keywords or filters (condition, `make`,
`product_type` and `category`, price and year range, `item_region`,
`country_of_origin`, deals, on sale, free shipping, accepts offers, local
pickup, Preferred Sellers, handmade and the facet filter tokens; sorts
best_match, newest, price_low, price_high), 60 a page up to 166 pages
(about 9,960 results per search, as on Reverb), with facets. Listings a
seller promoted are flagged `bumped`; Reverb mixes them into each page,
so a page can hold more rows than `total` counts. `sold=True` lists the
listings Reverb shows as sold, with the list price as shown and no sale
date. One listing (by `id` or `url`) with the price in the buyer
currency, condition, specs, shipping, views and watchers, the seller's
description and the shop; a sold or ended listing answers `live` false.
A catalog product (by `slug` or `url`) with its Price Guide ids, and the
live listings of that product (30 a page, sorted in Reverb's own order).
Reverb's Price Guide: products by name, the estimated value (low,
middle and high, now and 30 days ago) per used condition, completed
sales (date, condition and price, no buyer or seller) and monthly
averages, always Reverb's estimated value as shown by Reverb, never
Scavio's. A shop by storefront `slug` (business shops also name, city,
region and description), its listings (`status` live, sold or all; sold
returns sold and ended listings together, as the shop page mixes them,
with the list price as shown and no sale date), the feedback its owner
received (rating, message, date, item title, role) and the reviews of a
catalog product (title, text, rating, date, helpful votes, verified
purchase). Search suggestions, Reverb's brand directory (A to Z, about
995 makes; `slug` is the `make` filter) and the category tree with
listing counts for the shipping region. Private shops are returned by
shop id and storefront slug only: never a shop name, city or
description, and never an avatar or who left feedback or a review. Not
available: the nearest sort (it needs the buyer's location), feedback by
shop id and the Price Guide by product slug (`product` returns the Price
Guide ids). Reverb's API needs developer registration and an API key. Namespace `reverb`, 15 endpoints: `search`,
`listing`, `product`, `product_listings`, `price_guide_search`,
`price_guide`, `price_guide_transactions`, `price_guide_history`, `shop`,
`shop_listings`, `seller_feedback`, `product_reviews`, `suggestions`,
`brands`, `categories`. Credits: 1 per call; `listing` 2 (1 for a sold
or ended listing), `shop` 2, `seller_feedback` 2, `product_reviews` 2 by
`slug` or `url` (1 by `product_id`). The request timeout is raised to at
least 180s. See the [Reverb API
page](https://scavio.dev/reverb-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/reverb-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
rv = client.reverb
res = rv.search("fender stratocaster", condition="used", sort="price_low")["data"]
print(res["total"], res["total_pages"], res["count"], res["has_more"], res["currency"])
for it in res["listings"][:2]:
    print(it["listing_id"], it["price"], it["condition"]["label"], it["bumped"], it["shop"]["business"])
item = rv.listing(95766244)["data"]
print(item["live"], item["title"], item["condition"]["label"], item["price"], item["original_price"])
print(item["price_ribbon"], item["shipping"][0]["price"], item["price_guide_id"])
print(item["shop"]["name"], item["shop"]["business"], item["shop"]["rating_percent"])
product = rv.product("boss-ds-1-distortion")["data"]
print(product["product_id"], product["title"], product["year"], product["price_guide_ids"], product["reviews"])
offers = rv.product_listings("boss-ds-1-distortion", condition="used")["data"]
print(offers["total"], offers["count"], [(c["condition"], c["count"]) for c in offers["condition_counts"][:3]])
pg = rv.price_guide_search("boss ds-1")["data"]
print(pg["total"], [(p["title"], p["price_guide_ids"], p["estimated_value"]) for p in pg["products"][:1]])
est = rv.price_guide(881)["data"]
for e in est["estimates"][:2]:
    print(e["condition"], e["low"], e["middle"], e["high"], e["middle_30_days_ago"], e["currency"])
tx = rv.price_guide_transactions(881)["data"]
print(tx["total"], [(t["date"][:10], t["condition"], t["price"]) for t in tx["transactions"][:3]])
hist = rv.price_guide_history(881)["data"]
print(hist["since"], hist["count"], hist["months"][0], hist["months"][-1])
shop = rv.shop("guitarpedalshoppe")["data"]
print(shop["name"], shop["city"], shop["business"], shop["feedback_count"], shop["rating_percent"], shop["live_listings"])
listed = rv.shop_listings("guitarpedalshoppe")["data"]
print(listed["status"], listed["total"], listed["count"], listed["has_more"])
fb = rv.seller_feedback("guitarpedalshoppe")["data"]
print(fb["total"], fb["rating_percent"], [(f["rating"], f["date"][:10], f["received_as"]) for f in fb["feedback"][:2]])
reviews = rv.product_reviews(61)["data"]
print(reviews["review_count"], reviews["average_rating"], reviews["ratings"][-1])
for r in reviews["reviews"][:2]:
    print(r["title"], r["rating"], r["helpful_votes"], r["verified_purchase"])
print([s["query"] for s in rv.suggestions("fender jazz")["data"]["suggestions"][:3]])
brands = rv.brands("fender")["data"]
print(brands["total"], [(b["name"], b["slug"]) for b in brands["brands"]])
cats = rv.categories()["data"]
print(cats["count"], [(c["slug"], c["count"], len(c["subcategories"])) for c in cats["categories"][:2]])
```

Captured in December 2026: used "fender stratocaster", lowest price
first, counted 18,589 listings over 166 pages for a buyer in the
Continental U.S.; the first page held 53 listings from USD 1.99. Listing
95766244, a Fender Stratocaster in Very Good condition, was USD 501.49
on sale from USD 589.99 ("$88.50 off" as shown), with USD 89.99 shipping
and Price Guide id 195788, from GuitarPedalShoppe, a business shop in
Plymouth, MA with a 98% rating. The boss-ds-1-distortion product (id 61)
carried Price Guide id 881 and 248 reviews averaging 4.7; 217 of its 331
listings were used, 30 on the first page. A Price Guide search for "boss
ds-1" found 15 products. For id 881 Reverb's estimated value, as shown
by Reverb, was USD 42 / 47 / 52 in Mint (middle USD 54 thirty days
earlier) and USD 35 / 40 / 44 in Excellent; the Price Guide listed
10,534 completed sales, the newest an Excellent one at USD 50 on
2026-12-03, and monthly averages from December 2024 (115 sales, USD
43.91) to December 2026 (5 sales so far, USD 37.03). The
GuitarPedalShoppe shop, a physical store, showed 11,143 feedback at 98%
and 1,091 live listings shipping to the US (45 on the first page); its
two newest feedback entries were rated 5, received as seller, without
who left them. Product 61 showed 248 reviews, 197 of them 5 stars; the
first, "A Mandatory Pedal", had 27 helpful votes. "fender jazz" returned
7 suggestions led by "fender jazz bass v", "fender" matched 1 of 995
makes, and the category tree held 16 root categories, the largest
Accessories with 665,720 listings. Failed calls and refused inputs are
not charged; a not-found is charged.

### 209. Any store built on Shopify -- store, products, collections, search and recommendations

Any store built on Shopify, read by its domain (`domain`, the bare
hostname such as example.com or shop.example.com, required first on
every endpoint; IP addresses, localhost, internal names, paths, ports
and users are refused before any call and not charged). Scavio is not
affiliated with Shopify; each store's own terms apply. The store's
identity (name, city, province, country, primary currency, the countries
it ships to, its published product and collection counts; Shopify
reports large catalogs as 25000+), its catalog newest published first
(up to 250 a page; `page` times `limit` at most 25,000), one product by
`handle` or product `url` (variants with price, compare-at price,
availability, SKU, barcode and weight), its published collections
(`products_count` is the store's own figure and can be higher than what
the collection lists), one collection's products in the store's default
order or one of 8 sorts (sorted pages follow the store's theme, often 16
to 24 rows), the store's own search (sorts, `available_only`,
`price_min` and `price_max` in the store's currency; no total, about the
first 1,000 results, `page` up to 100), its search-box suggestions (up
to 10 products, collections and queries, no paging) and the products it
recommends with one product (by `product_id` or `handle`, up to 10).
Prices and compare-at prices as shown by the store; availability true or
false only, never a stock count. `country` (a 2-letter code) on every
endpoint asks for that market: the store answers in the currency it
prices that market in, and a country the store does not serve falls back
silently to its primary market, so read `market.currency` for what you
got; without `country` the answer is what a visitor from the United
States sees. A store whose storefront is a custom site answers search
and sorted collection pages with a charged 422, and its product
availability can be null with a note. Not a Shopify store (400),
password protected (403), not found (404) and a catalog that cannot be
read (422) are charged; refused inputs and failed calls are not. Reviews
are not offered (stores run them through separate review apps).
Shopify's Admin API needs the store owner's access, and its Storefront
API needs a token issued by each store. Namespace `shopify`, 8 endpoints:
`store`, `products`, `product`, `collections`, `collection_products`,
`search`, `suggestions`, `recommendations`. Credits: 1 per call. The
request timeout is raised to at least 180s. See the [Shopify store API
page](https://scavio.dev/shopify-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/shopify-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
sh = client.shopify
store = sh.store("www.leatherman.com")["data"]
info = store["store"]
print(info["name"], info["city"], info["country"], info["currency"], len(info["ships_to_countries"]))
print(info["published_products"], info["published_collections_count"], store["catalog_readable"])
latest = sh.products("shop.pbs.org", limit=5)["data"]
print(latest["count"], latest["has_more"], latest["market"]["currency"])
for p in latest["products"][:2]:
    print(p["title"], p["price_min"], p["available"], p["variant_count"])
product = sh.product("www.leatherman.com", "curl")["data"]["product"]
print(product["id"], product["title"], product["product_type"], product["price_min"], product["available"])
v = product["variants"][0]
print(v["title"], v["sku"], v["barcode"], v["price"], v["available"], v["weight"], v["weight_unit"])
cols = sh.collections("www.leatherman.com", limit=10)["data"]
print(cols["count"], cols["has_more"], [(c["handle"], c["products_count"]) for c in cols["collections"][:3]])
ranked = sh.collection_products("www.leatherman.com", "multi-tools", sort="price-ascending")["data"]
print(ranked["order"], ranked["count"], ranked["has_more"])
print([(p["title"], p["variant_title"], p["price"]) for p in ranked["products"][:3]])
found = sh.search("www.leatherman.com", "knife")["data"]
print(found["count"], found["has_more"], [(p["title"], p["price"]) for p in found["products"][:2]])
hints = sh.suggestions("www.leatherman.com", "knife", limit=5)["data"]
print([p["title"] for p in hints["products"]], [c["handle"] for c in hints["collections"]], [q["text"] for q in hints["queries"]])
recs = sh.recommendations("www.leatherman.com", 7818495262813)["data"]
print(recs["count"], [(p["title"], p["price"], p["available"]) for p in recs["products"][:3]])
```

Captured in December 2026, without `country`: www.leatherman.com is
Leatherman, in Portland, US, priced in USD, shipping to 28 countries,
with 124 published products and 74 published collections, its catalog
readable. The newest products on shop.pbs.org (5 a page) began with the
PBS 1970s Single Color Garment Dyed Shirt at USD 29.99 (available, 6
variants). The Curl (product 7818495262813, a Multi-Tool) was USD 89.95
and not available; its one variant, Stainless Steel, had SKU 832930,
barcode 037447007521 and weighed 212.62 g. The first 10 collections
began with adventure-gift-guide (4 products by the store's count) and
all (120). The multi-tools collection by price-ascending gave 24
products on page 1, led by the Leatherman Gift Card at USD 10 ($10.00),
then Rev and Wingman at USD 44.95 and 49.95. A store search for "knife"
gave 16 rows on page 1, led by the Skeletool KB at USD 39.95. The
suggestions for "knife" were 3 products led by Knifeless Rebar, the
collection folding-knife and the query "knifeless rebar". The store
recommended 5 products with the Curl, led by Rebar at USD 99.95. Failed
calls and refused inputs are not charged; a not-found is charged.

### 210. Pop culture merchandise -- Hot Topic and BoxLunch products, store stock and reviews

Hot Topic and BoxLunch (hottopic.com and boxlunch.com, one company), the
US store, prices in USD. `brand` picks the store on every endpoint:
`hottopic` (the default) or `boxlunch`; product, category and store ids
are per brand. Keyword search and category pages (departments, sale and
clearance, license and band pages; a `path` from `categories`, a
category link or a `category_id`), up to 120 a page, in the site's six
sorts (featured, best_sellers, new_arrivals, price_asc, price_desc,
top_rated) with `filters` (license, band, size, gender, product type,
color, rating, plus brand on Hot Topic or silhouette on BoxLunch; values
from an answer's `facets`), `clearance`, `min_price` / `max_price` and
`store_id` (items available for pickup at that store); the site menu;
one product by `pid` or product `url` (variants with SKU, color, size,
list price and availability, the pre-order shipping window, the
ship-to-me line, promotions and rating); the search box's suggestions;
the brand's stores near a US ZIP or a point (Hot Topic lists US and
Canadian stores, BoxLunch US stores; 25, 50 or 100 miles); one product's
availability at the stores near a ZIP or a point as the product page's
store panel shows it (pickup today, ship to store or unavailable, In
Stock or Low Stock, the ready time, presale and backorder flags; no unit
counts; for apparel send the variant SKU of one size); and the newest
reviews (up to 8) of one product with its review statistics, never the
reviewer's name, nickname or location. `price` is the price as shown by
Hot Topic / BoxLunch, `was_price` the struck list price shown next to
it, `price_is_from` marks a "From" price (lowest size); `promotions` are
the site's own text and are never applied to a price, and the site's
price sort may not follow the promotional price. Hot Topic publishes no
public API. Namespace `hottopic`, 8 endpoints: `search`, `category`,
`categories`, `product`, `suggestions`, `stores`, `store_stock`,
`reviews`. Credits: 1 per call. The request timeout is raised to at
least 180s (reviews take 30 to 80 seconds). See the [Hot Topic API
page](https://scavio.dev/hottopic-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/hottopic-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ht = client.hottopic
found = ht.search("funko")["data"]
print(found["total"], found["count"], found["has_more"], [f["name"] for f in found["facets"]])
for item in found["items"][:2]:
    print(item["pid"], item["name"], item["price"], item["was_price"], item["promotions"])
pops = ht.category("/toys-collectibles/funko/pop-vinyl/", sort="new_arrivals")["data"]
print(pops["total"], pops["count"], [(i["name"], i["price"]) for i in pops["items"][:2]])
menu = ht.categories(brand="boxlunch")["data"]
print(menu["section_count"], menu["category_count"], [c["name"] for c in menu["categories"][:3]])
product = ht.product("35215555")["data"]
print(product["name"], product["price"], product["was_price"], product["rating"])
print(product["max_order_quantity"], product["restrictions"], product["variant_count"])
print([(v["sku"], v["size"], v["list_price"], v["availability"]) for v in product["variants"][:3]])
hints = ht.suggestions("funk")["data"]
print(hints["found"], [(s["text"], s["in"]) for s in hints["suggestions"]])
stores = ht.stores("60601")["data"]
print(stores["count"], [(s["store_id"], s["name"], s["distance_mi"]) for s in stores["stores"][:2]])
stock = ht.store_stock("36606204", zip="11234")["data"]
print(stock["count"], stock["counts"])
for s in stock["stores"][:2]:
    print(s["store_id"], s["name"], s["distance_mi"], s["availability"], s["stock_level"], s["ready_time"])
reviews = ht.reviews("35215555")["data"]
print(reviews["total_reviews"], reviews["text_reviews"], reviews["average_rating"], reviews["count"])
print([(r["rating"], r["submitted_at"], r["verified_purchaser"]) for r in reviews["reviews"][:2]])
```

Captured in December 2026 on Hot Topic unless noted: a search for
"funko" gave 1,410 results, 20 a page, led by the Funko Disney X Formula
1 Pop! Rides Super Deluxe Mickey Mouse & Formula 1 Car Vinyl Figure at
USD 34.90 with no struck price, and eight filters (gender, license,
band, color, size, rating, brand, product type). The Pop Vinyl category
by new_arrivals held 1,270 items; its second, the Funko Elden Ring Pop!
Games Ranni The Witch Vinyl Figure, was USD 15.90 with two promotion
texts as shown by Hot Topic. The BoxLunch menu had 12 sections and 619
category links, beginning with Holiday, New and Toys & Collectibles.
Product 35215555, the Dungeons & Dragons Hell Creature Hoodie, showed
USD 23.60 with a struck list price of USD 58.99, a 4.6 rating, at most
5 per order and Final Sale, No Returns; its 7 sizes each listed at USD
58.99, XS out_of_stock and the other six online_only. The suggestions
for "funk" were 3 of the 11 the box found, led by Funkoween in Funko.
Within 25 miles of ZIP 60601 there were 8 Hot Topic stores, nearest
Lincolnwood Town Center (store 0585) at 9.89 miles. Product 36606204
within 50 miles of ZIP 11234 was at 19 stores: 16 pickup today, none
ship to store and 3 unavailable; the nearest, Kings Plaza (store 0809,
0.55 miles), showed Low Stock, ready for pickup in 3 - 4 hours. The
hoodie had 6 ratings (5 with text) averaging 5, and the 5 newest came
back, the latest dated 2026-12-02 from a verified purchaser. Failed
calls and refused inputs are not charged; a not-found is charged.

### 211. Gifts and costumes -- Spencer's and Spirit Halloween products, store stock and reviews

Spencer's and Spirit Halloween (spencersonline.com and
spirithalloween.com, one company), the US store, prices in USD and the
same online and in every store. `brand` picks the store on every
endpoint: `spencers` (the default) or `spirithalloween`; product,
category and store ids are per brand. Keyword search and category pages
(departments, licenses and fandoms, sale and clearance; a `path` from
`categories`, a category link or a `category_id`), 24 or 48 a page, in
the site's six sorts (featured, newest, top_rated, price_asc,
price_desc, best_sellers) with `filters` (one value per facet, names and
values from an answer's `facets`, up to 5) and `in_stock`; a keyword the
site answers with a category page returns that category's items
(`redirected_to`); the site menu; one product by `product_id` or product
`url` with every color and size (variants with their own price, original
price, ship-to-me units and availability, and which delivery options the
page offers); the search box's suggestions with its top products and
categories; the brand's stores from its store locator by `zip` (the
stores of the nearest cities in the ZIP's state within 10, 25, 50 or 100
miles; stores across a state line are not included), by `state` (its
cities), by `state` and `city` or by a locator link; store pickup for
one product near a ZIP or a city as the product page's store picker
shows it (up to 10 nearest stores for one variant, the exact units per
variant at one store, and the same-day delivery check with a ZIP); and
one page (6, newest first, up to page 10) of a product's reviews with
the review summary, never the reviewer's name, nickname, location or
photo captions. `price` and `original_price` are the prices as shown by
Spencer's / Spirit Halloween, `on_sale` marks a price below the original
price, and `promotions` are the site's own text, never applied to a
price. Spirit Halloween stores are seasonal: store pickup runs only
while its Halloween stores are open (about August to October), and
off-season the store locator lists its Spirit Christmas pop-ups with
their planned open and close dates. No public developer API is offered
for either store. Namespace `spencers`, 8 endpoints: `search`,
`category`, `categories`, `product`, `suggestions`, `stores`,
`store_stock`, `reviews`. Credits: 1 per call. The request timeout is
raised to at least 180s (stores, store stock and reviews take up to 15,
20 and 45 seconds). See the [Spencer's API
page](https://scavio.dev/spencers-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/spencers-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
sp = client.spencers
found = sp.search("hoodie", page_size=24)["data"]
print(found["total"], found["total_pages"], found["count"], [f["name"] for f in found["facets"]])
for item in found["items"][:2]:
    print(item["product_id"], item["name"], item["price"], item["original_price"], item["on_sale"])
lamps = sp.category(category_id="310", sort="price_desc", page_size=24)["data"]
print(lamps["total"], lamps["total_pages"], [(i["name"], i["price"]) for i in lamps["items"][:2]])
menu = sp.categories(brand="spirithalloween")["data"]
print(menu["section_count"], menu["category_count"], [c["name"] for c in menu["categories"][:3]])
product = sp.product("279305")["data"]
print(product["name"], product["price"], product["original_price"], product["rating"])
print(product["ship_to_me_units"], product["fulfillment"], product["variant_count"])
print([(v["variant_id"], v["size"], v["ship_to_me_units"], v["availability"]) for v in product["variants"]])
hints = sp.suggestions("lava")["data"]
print(hints["suggestions"], hints["total_products"], [c["name"] for c in hints["categories"][:2]])
stores = sp.stores("60504", radius=25)["data"]
print(stores["count"], [(s["store_id"], s["name"], s["city"], s["distance_mi"]) for s in stores["stores"]])
stock = sp.store_stock("175091", zip="33101")["data"]
print(stock["count"], stock["available_count"], stock["store_units"], stock["same_day_delivery"])
for s in stock["stores"][:2]:
    print(s["store_id"], s["name"], s["city"], s["distance_mi"], s["available"], s["pickup_text"])
reviews = sp.reviews("175091")["data"]
print(reviews["total_reviews"], reviews["rating_count"], reviews["average_rating"], reviews["pages_total"])
print([(r["rating"], r["created_at"], r["verified_buyer"]) for r in reviews["reviews"][:2]])
```

Captured in December 2026 on Spencer's unless noted: a search for
"hoodie" gave 124 results in 6 pages of 24, with five filters (color,
price, license, size, product type). The Lava Lamps category (310) by
price_desc held 64 items; its first, the 16.3 Inch Opalescent Pearl Lava
Lamp, was USD 49.99 with an original price of USD 49.99 (not on sale),
a 4.7 rating from 16 reviews and 266 units online as the site's search
index lists them. The Spirit Halloween menu had 11 sections and 753
category links, beginning with Christmas, Gifting and Halloween
Costumes. Product 279305, the Sleep Token Hoodie, was USD 49.99 with a
5 rating from 6 reviews and 413 units to ship; its 4 sizes were all
in_stock, the XXL size with 9 units to ship, and the page offered ship to
me, store pickup and same-day delivery. The suggestions for "lava" were
5 terms led by "lava lamp", with 65 matching products and the Lava
Lamps category first. Within 25 miles of ZIP 60504 there were 4
Spencer's stores, nearest Fox Valley Mall in Aurora (store 00889) at
1.75 miles. Product 175091, the 16 Inch Black Base Magma Lava Lamp, near
ZIP 33101 was available for pickup at all 8 stores listed; the nearest,
Dolphin in Miami (store 00622, 11.59 miles), showed 9 units of the
variant, and no store was in same-day delivery range. The lamp had 74
reviews and 84 ratings averaging 4.99 in 13 pages, the newest dated
2026-05-09 from a verified buyer. Failed calls and refused inputs are
not charged; a not-found is charged.

### 212. Party supplies -- Party City products, collections, store pickup and stores

Party City today is partycity.com: an online store (US only, prices in
USD) with pickup at franchise stores and Party City at Staples
locations. Party City's own product search, 24 a page, sorted by
relevance or price, with `in_stock` and facet `filters` (occasion,
themes, characters, color, material and more; keys and values from an
answer's `facets`, one value or up to 5 per key, up to 6 keys) and the
total the site states (the search reaches about the first 1,000
results); the search box's suggestions (products, collections and
queries); one product by `handle` or product `url` with every variant
(sku, which is Party City's item number, UPC barcode where listed,
price, `compare_at_price` and online availability); the published
collections (categories, themes, occasions, characters) with their
product counts; one collection's products in its default order (up to
250 a page) or in one of 8 sorts as the site's own collection page
shows it (36 a page when measured); store pickup for one variant
(`variant_id`, or a product `handle` / `url` with `sku`): the franchise
stores the site lists with its own availability text, address and
business phone, with no unit counts or store prices, and the list order
carries no meaning; locations from the store locator (Party City at
Staples shop-in-shops and franchise stores) by `zip` (the 3 nearest
locator cities in the ZIP's state within 10, 25, 50 or 100 miles;
locations across a state line are not included), by `state` (its
cities), by `state` and `city` or by a locator link, with weekly hours
and services; a product's rating summary and its first 5 reviews, never
the reviewer's name, location or photos; and the site's current
promotions with their own terms and dates. Prices are as shown by Party
City; `compare_at_price` is the store's own struck-through price, never
a saving Scavio computed. Namespace `partycity`, 9 endpoints: `search`,
`suggestions`, `product`, `collections`, `collection_products`,
`pickup`, `stores`, `reviews`, `deals`. Credits: 1 per call. The request
timeout is raised to at least 180s (collection products, stores and
reviews take up to 15, 15 and 40 seconds). See the [Party City API
page](https://scavio.dev/partycity-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/partycity-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
pc = client.partycity
found = pc.search("birthday balloons", filters={"occasion": "Birthday Party"})["data"]
print(found["total"], found["count"], found["has_more"], [f["key"] for f in found["facets"]])
for item in found["products"][:2]:
    print(item["handle"], item["title"], item["price"], item["currency"], item["variant_id"])
hints = pc.suggestions("plate")["data"]
print([q["text"] for q in hints["queries"]], [p["title"] for p in hints["products"][:2]])
product = pc.product("modern-birthday-latex-balloons-15ct")["data"]["product"]
print(product["title"], product["price_min"], product["compare_at_price_min"], product["available"])
print([(v["id"], v["sku"], v["barcode"], v["price"]) for v in product["variants"]])
cols = pc.collections()["data"]
print(cols["count"], [(c["handle"], c["products_count"]) for c in cols["collections"][:3]])
rows = pc.collection_products("balloons", sort="price-ascending")["data"]
print(rows["collection"]["title"], rows["count"], rows["has_more"])
print([(r["title"], r["price"]) for r in rows["products"][:2]])
pickup = pc.pickup("52439124738327")["data"]
print(pickup["product_title"], pickup["variant_text"], pickup["count"])
for s in pickup["stores"][:2]:
    print(s["name"], s["city"], s["state"], s["pickup_available"], s["availability_text"])
stores = pc.stores("75201", radius=25)["data"]
print(stores["count"], [(s["store_id"], s["name"], s["city"], s["distance_mi"]) for s in stores["stores"]])
reviews = pc.reviews("34in-number-balloon")["data"]
print(reviews["review_count"], reviews["average_rating"], reviews["star_distribution"])
print([(r["rating"], r["created_at"], r["verified_buyer"]) for r in reviews["reviews"]])
deals = pc.deals()["data"]
print(deals["count"], [(d["title"], d["valid_text"]) for d in deals["deals"]])
```

Captured in December 2026: a search for "birthday balloons" with the
occasion filter Birthday Party gave a total of 695, 24 on the first
page with 16 facets; its first row, Black, Gold & White Better With Age
Birthday Latex Balloons, 12in, 15ct, was USD 6. The suggestions for
"plate" were 5 queries led by "plate plates", 4 products and 1
collection. The Modern Birthday Latex Balloons, 15ct, had one variant
(sku AM111402-PC, UPC 192937557624) at USD 6 with no struck-through
price, available online. There were 208 published collections. The
Balloons collection by price-ascending gave 36 rows on page 1 with more
to come, led by Adhesive Balloons Tabs, 0.5in, 100pc at USD 1. Pickup
for variant 52439124738327 (34in Number (0-9) Balloon, Color: White
Gold, Number: 0) listed 5 franchise stores, the first Balcones Woods in
Austin, TX, "Pickup available, usually ready within 2 hours". Within 25
miles of ZIP 75201 there were 5 locations, nearest Party City at
Staples Dallas (store S1750) at 5.9 miles. The 34in Number Balloon had
4 reviews averaging 3. The promotions page listed 3 offers, the first
valid from November 9, 2026 through December 31, 2026. Failed calls and
refused inputs are not charged; a not-found is charged.

### 213. Variety store -- Five Below products, categories, stores and store stock

Five Below (fivebelow.com), US only, prices in USD. Five Below's own
product search, 24 a page in the site's order (the search page has no
sort menu), with the total, total pages and facets (when the site
answers a keyword with a category page, `redirected_to_category` names
it); one category's products by `path` (from `categories`) or category
`url`, 24 a page, sorted `featured` (default), `best_seller`,
`new_arrivals`, `price_asc` or `price_desc` (the category page's own
sort menu; Clearance is a category); the site's category map (650
paths); one product by `slug` or product `url` with every variant
(sku, which is Five Below's item number, UPC, price, color, style,
size, the site's product and price state, order limit, release date);
`avg_units_sold_past_7_days` and `avg_units_sold_past_14_days` on the
product and on search and category rows are Five Below's own published
average units sold over the past 7 / 14 days, as given by the site;
Scavio derives nothing from them (a listing normally carries only the
7-day figure; product has both);
exact units per SKU of one product at one store and at the online ship
center, as Five Below's product page shows them; the store directory
(by `state` its cities, by `state` and `city` or a directory link its
stores, with the stores' public phones and weekly hours); one store by
its page link or by `state`, `city` and `store_id` (address, phone,
coordinates, weekly and holiday hours, services); and the search box's
suggestions (up to 5) with the up to 5 searches it shows when empty.
Prices are as shown by Five Below and national (no store price); the
site shows no was or compare-at price: `on_clearance` is its own
clearance flag and `sticker` its own multi-buy text. `in_stock_online`
is a flag, not a unit count. Store stock is a two-step flow: `stores`
-> `store` -> `store_stock` with the store's `store_id`, `latitude` and
`longitude`; one store per request, stores near a ZIP code are not
offered, and coordinates where the site answers another store are a
charged 404 that names it. Namespace `fivebelow`, 8 endpoints:
`search`, `category`, `categories`, `product`, `store_stock`, `stores`,
`store`, `suggestions`. Credits: 1 per call. The request timeout is
raised to at least 180s on every endpoint (search, category,
suggestions and store stock take up to about 40 seconds). See the
[Five Below API
page](https://scavio.dev/fivebelow-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/fivebelow-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
fb = client.fivebelow
found = fb.search("headphones")["data"]
print(found["total"], found["total_pages"], found["count"], [f["name"] for f in found["facets"]])
for item in found["products"][:2]:
    print(item["slug"], item["name"], item["price"], item["currency"], item["in_stock_online"])
rows = fb.category("tech/headphone-shop", sort="price_asc")["data"]
print(rows["name"], rows["total"], rows["has_more"], [(r["name"], r["price"]) for r in rows["products"][:2]])
cats = fb.categories()["data"]
print(cats["count"], [(c["path"], c["level"]) for c in cats["categories"][:3]])
product = fb.product("bluetooth-elite-wireless-headphones-with-mic")["data"]["product"]
print(product["name"], product["style_number"], product["price_min"], product["variant_count"])
print([(v["sku"], v["upc"], v["color"], v["price"]) for v in product["variants"][:3]])
city = fb.stores("TX", city="Dallas")["data"]
print(city["count"], [(s["store_id"], s["location_name"], s["url"]) for s in city["stores"]])
store = fb.store("https://locations.fivebelow.com/ny/astoria/22-23-31st-street")["data"]["store"]
print(store["store_id"], store["store_name"], store["phone"], store["services"])
stock = fb.store_stock(
    store["store_id"], store["latitude"], store["longitude"],
    slug="bluetooth-elite-wireless-headphones-with-mic",
)["data"]
print(stock["store"]["name"], stock["ship_center"]["name"], stock["count"])
print([(v["sku"], v["style"], v["store_units"], v["ship_center_units"]) for v in stock["variants"][:3]])
hints = fb.suggestions("slime")["data"]
print([s["text"] for s in hints["suggestions"]], [t["text"] for t in hints["trending"]])
```

Captured in December 2026: a search for "headphones" gave a total of
137 in 6 pages, 24 on the first page with 10 facets; its first row,
the Bluetooth Elite Wireless Headphones With Mic, was USD 8 with 17
variants. The Headphones category (`tech/headphone-shop`) by
`price_asc` gave a total of 98, led by the Silicone Headphone
Accessory at USD 3. The category map listed 650 paths. The headphones
product (style number 9097983, brand bass jaxx) had 17 variants at USD
8. At store 8116 (31st St Queens NY, Astoria, NY) the Black variant
(sku 9097984) showed 9 units at the store and 84 at Ship Center
Indiana; 3 of the 17 SKUs had units at that store. The Dallas, TX
directory page listed 7 stores. Store 8116 listed buy online and pick
up in store, helium inflated balloons and same day delivery, open
since 2023-10-06. The suggestions for "slime" were led by "slime kit",
and the empty box showed 5 searches led by "christmas". Failed calls
and refused inputs are not charged; a not-found is charged.

### 214. Variety store -- Family Dollar products, store stock, stores, coupons and weekly ad

Family Dollar (familydollar.com, the US variety store chain), US only,
prices in USD. Keyword search, 48 a page, sorted `relevance`
(default), `price_low`, `price_high`, `newest` or `rating`, filtered
by `category`, `deals` (`sale` or `clearance`; `deals` alone lists
every sale or clearance item, so `query` is optional with it),
`brand`, `price_point`, `rating` (1-4 stars and up), `in_store_only`,
a price range or any facet value id in `filters`; one category
listing by `dimension_id`, id or category link, paged and filtered
the same way (clearance is a category); the category tree; one item
by item number (`FD` and digits) or product link with the list and
sale price as shown, unit price text, case price and case pack,
minimum quantity, UPCs, the clearance, new, SNAP and in-store-only
flags, the rating and review count, specifications and its online
stock; the online stock answer alone (`online_stock`); the units of
one item on hand at one store (`store_stock`, with the store's
`store_id` from `stores` or `store`) with Family Dollar's own status,
the list and promo price the product page received for that store,
and ship-to-store lines from the distribution centre Family Dollar
names (units, whole cases, estimated date); the 12 stores nearest a
US ZIP with hours, coordinates, the pickup flag and services (EBT,
WIC, ATM, propane and more); the store directory by state, city or
store page (`url` or `slug`); the 8 newest reviews with the rating
breakdown (no paging, no reviewer names; brand responses as text and
date only); the digital coupons as the coupon page lists them to a
visitor who is not signed in (offer, terms and dates as shown); and
the weekly ad for one store (`store_number` and `store_id` together)
with each item's price text, pre and post text and validity dates
exactly as the ad prints them. Prices are as shown by Family Dollar:
online prices come from one national list, most items show out of
stock online while a store's own stock differs, and weekly ad prices
are regional. Namespace `familydollar`, 11 endpoints: `search`,
`category`, `categories`, `product`, `online_stock`, `store_stock`,
`stores`, `store`, `reviews`, `coupons`, `weekly_ad`. Credits: 1 per
call. The request timeout is raised to at least 180s on every
endpoint (store stock, stores, reviews, coupons and the weekly ad
take about 15 to 30 seconds). See the
[Family Dollar API
page](https://scavio.dev/familydollar-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/familydollar-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
fd = client.familydollar
found = fd.search("paper towels")["data"]
print(found["total"], found["count"], [f["name"] for f in found["facets"]][:4])
for item in found["items"][:2]:
    print(item["item_id"], item["name"], item["price"], item["case_price"], item["case_pack"])
rows = fd.category("2434039999", sort="price_low")["data"]
print(rows["category"], rows["total"], rows["total_pages"], [(i["name"], i["price"]) for i in rows["items"][:2]])
tree = fd.categories("fd-household")["data"]
print(tree["count"], [(c["id"], c["name"], c["dimension_id"]) for c in tree["categories"][:3]])
product = fd.product("FD3000628")["data"]
print(product["name"], product["price"], product["rating"], product["review_count"], product["online_stock"])
online = fd.online_stock("FD1402341")["data"]
print(online["status"], online["units"])
near = fd.stores("79603")["data"]
print(near["count"], [(s["store_id"], s["store_number"], s["distance_miles"]) for s in near["stores"][:3]])
store = fd.store(slug="tx/abilene/866-grape-street")["data"]["store"]
print(store["store_id"], store["store_number"], store["address"]["line1"], store["services"]["ebt"])
stock = fd.store_stock(store["store_id"], item_id="FD1402341", zip="79601", state="TX")["data"]
print(stock["store"]["units"], stock["store"]["status"], stock["store_price"], stock["ship_to_store"])
reviews = fd.reviews("FD3000628")["data"]
print(reviews["rating"], reviews["review_count"], reviews["rating_breakdown"], len(reviews["reviews"]))
coupons = fd.coupons(category="fd-household")["data"]
print(coupons["total"], coupons["count"], [(c["offer"], c["brand"]) for c in coupons["coupons"][:2]])
ad = fd.weekly_ad("1722", "21722")["data"]
print(ad["ad"]["name"], ad["ad"]["valid_from"], ad["count"])
print([(i["name"], i["pre_price_text"], i["price_text"]) for i in ad["items"][:3]])
```

Captured in December 2026: a search for "paper towels" gave a total of
36, all on the first page, with 10 facets; its first row, the Viva
Signature Cloth 1-Ply Towels (item FD3099443), was USD 2.95 with a
case of 24 at USD 70.80, shown out of stock online. The Laundry Care
category (`2434039999`) by `price_low` gave a total of 336 in 7 pages,
led by the Plastic Children's Hangers, 7 pk. at USD 1.15. The
Household department (`fd-household`) listed 10 sub-categories, 59
at every level.
Item FD3000628 (Sparkle Paper Towel White 6 Double Rolls) was USD 8,
rated 4.75 from 16,655 reviews, out of stock online. Item FD1402341
showed IN_STOCK online with 1,060 units. ZIP 79603 listed 12 stores,
the nearest at 8.39 miles. Store 23635 (store number 3635, 866 Grape
Street, Abilene, TX) listed EBT, propane and bill pay. At that store
item FD1402341 (Snuggle Crystals Morning Breeze, 4/11.5oz) showed 3
units on hand, LIMITED_STOCK, with a store list price of USD 4.20 and
a promo price of USD 3.78 (online USD 4), and ship-to-store from
distribution centre 9560 showed 232 units in 58 cases of 4, estimated
2026-12-18. The newest 8 reviews of item FD3000628 came with a 4.75
rating from 16,656 reviews, 13,635 of them 5 stars. The coupon page
listed 231 coupons, 65 of them in `fd-household`. The weekly ad for
store 1722 (Abilene, TX) had 4 flyers, the Current Ad valid December 6
to 12, 2026 with 121 items. Failed calls and refused inputs are not
charged; a not-found is charged.

### 215. Office supplies -- Office Depot products, categories, reviews and stores

Office Depot and OfficeMax share one online store (officedepot.com;
officemax.com is the same site), US only, prices in USD. Keyword, item
number or manufacturer number search, 24 a page up to page 100, sorted
`relevance` (default), `newest`, `rating`, `price_asc` or
`price_desc` and refined with up to 3 tokens in `filters`, exactly as
an earlier answer gives them in `facets` (brand, color, availability
and the Featured Items On Sale, Clearance and Pickup & Save); one
category listing by id, path or link (`url`), sorted, refined and
paged the same way, with the category's own tree (brand pages and
deals are refinements of a category); one item by item number (`sku`)
or product link with the price, the regular price and the site's own
savings figures as shown, bulk price tiers, the subscription price,
the quantity shown available online, the delivery message, the
same-day, pickup, delivery-only, walk-in, clearance and overstock
flags, specifications, images, breadcrumbs, alternate items, variants
and review counts; the reviews of one item as its page shows them (the
4 newest written reviews and the photo reviews the page loads, with
the rating distribution; no paging, no reviewer names); what the
search box suggests for a text (20 suggestions and categories); and
one Office Depot or OfficeMax store by store number (address, the
store's public phone, hours and services). Prices are as shown by
Office Depot to a visitor who is not signed in; business account
contract prices are not covered, and `online_quantity` is not a
store's stock. Not offered: store stock or store prices, store search
by ZIP or city, review paging, question and answer text. Namespace
`officedepot`, 6 endpoints: `search`, `category`, `product`,
`reviews`, `suggestions`, `store`. Credits: 1 per call. The request
timeout is raised to at least 180s on every endpoint (search,
category, product, reviews and suggestions take about 10 to 60
seconds). See the
[Office Depot API
page](https://scavio.dev/officedepot-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/officedepot-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
od = client.officedepot
found = od.search("stapler")["data"]
print(found["total"], found["total_pages"], [f["name"] for f in found["facets"]][:4])
for item in found["items"][:2]:
    print(item["sku"], item["name"], item["price"], item["regular_price"], item["online_quantity"])
deals = od.category("electronics/N-9021", filters=["Featured_Items--On_Sale"], sort="price_desc")["data"]
print(deals["category"]["name"], deals["total"], [(i["sku"], i["price"], i["regular_price"]) for i in deals["items"][:2]])
print([c["name"] for c in deals["categories"][:3]])
product = od.product("196517")["data"]
print(product["name"], product["price"], product["regular_price"], product["savings"]["text"])
print(product["subscription"], product["online_quantity"], product["delivery_message"])
reviews = od.reviews("196517")["data"]
print(reviews["rating"], reviews["review_count"], reviews["total_written"], len(reviews["reviews"]))
print(reviews["photo_reviews_total"], reviews["rating_distribution"])
hints = od.suggestions("toner")["data"]
print([s["text"] for s in hints["suggestions"][:3]], [(c["id"], c["name"]) for c in hints["categories"]])
store = od.store("3248")["data"]["store"]
print(store["brand"], store["address"]["city"], store["phone"], store["hours"][0], store["services"]["shredding"])
```

Captured in December 2026: a search for "stapler" gave a total of 120
in 5 pages with 11 facets, led by the Swingline Standard Staplers (item
7380230) at USD 8.99 with 27 shown available online. The Electronics
category (`electronics/N-9021`) refined to On Sale and sorted
`price_desc` gave a total of 283 in 12 pages, led by an Elite Screens
120-inch projection screen (item 363348) at USD 671.99 with a regular
price of USD 873.49, and its tree listed 12 sub-categories. Item 196517
(Boise X-9 Multi-Use Printer & Copy Paper, 10 reams) was USD 48.99
with a regular price of USD 71.89 and the site's own savings figure of
$22.90 through 12/26/26, a subscription price of USD 46.54 (5%),
9,762 shown available online and Next Business Day Delivery, rated
4.68 from 20,121 reviews. Its reviews came as the 4 newest of 19,886
written reviews and 50 of 217 photo reviews, with 16,555 five-star
ratings. The suggestions for "toner" were 20, led by "brother toner",
with 3 categories led by Ink & Toner (`1819363`). Store 3248 (Office
Depot, Sterling, VA) listed USPS, shredding and curbside pickup.
Failed calls and refused inputs are not charged; a not-found is
charged.

### 216. Office supplies -- Quill products, categories, Hot Deals and reviews

Quill (quill.com, the US online office supply retailer), US only,
prices in USD, online only (no stores). Keyword, item number or model
number search, 24 a page up to page 100, sorted `best_match`
(default), `price_asc`, `price_desc`, `rating` or `on_sale` and
refined with up to 5 tokens in `filters`, exactly as an earlier answer
gives them in `facets` (brand, category, delivery speed, price range,
rating, product attributes; a token can hold spaces and commas, e.g.
`Number of Reams_8,400-Ream`, and is sent as is); a search that Quill
answers with one product or one category page says so in
`redirected_to_product` or `redirected_to_category`, and a search with
no results is an empty answer. One category listing (`cbc`, `cbk`,
`cbl`, `cbd`) or department page (`cbu`) by path or link (`url`),
sorted, refined and paged the same way, with the page's own category
links; the first page of Quill's Hot Deals (up to 48, no input) with
the deal price as shown on that page, which can differ from the item's
own page, and a selection and total that change from one answer to the
next; one item by SKU (`sku`) or product link with the price, was price
and percent-off text as shown, the selling unit and per-unit price,
quantity price tiers, the subscribe + save offer, availability, the
delivery estimate, free shipping and returns terms, rating, key and
full specifications, description bullets, breadcrumbs and the
compatible printers for ink and toner; the reviews of one item, 10 a
page, sorted `newest` (default), `helpful`, `rating_desc` or
`rating_asc` (`sort_shown` is the order Quill applied), with the
rating distribution, verified buyer flag and helpful votes, never who
wrote them; and what the search box suggests for a text (keywords and
top products with prices). Prices are as shown by Quill to a visitor
who is not signed in; Rewards+ member and business account prices are
not covered. Not offered: stores, question and answer text, delivery
dates by ZIP, Hot Deals pages after the first. Namespace `quill`, 6
endpoints: `search`, `category`, `deals`, `product`, `reviews`,
`suggestions`. Credits: 1 per call. The request timeout is raised to
at least 180s on every endpoint (Quill can take up to about 60
seconds). See the
[Quill API
page](https://scavio.dev/quill-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/quill-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ql = client.quill
found = ql.search("copy paper")["data"]
print(found["total"], found["total_pages"], [f["name"] for f in found["facets"]][:4])
for item in found["items"][:2]:
    print(item["sku"], item["name"], item["price"], item["unit"], item["unit_price_text"])
paper = ql.category("copy-paper/cbc/228", filters=["Brand_Hammermill"], sort="price_asc")["data"]
print(paper["category"]["name"], paper["total"], [(c["name"], c["count"]) for c in paper["categories"][:3]])
deals = ql.deals()["data"]
for item in deals["items"][:2]:
    print(item["sku"], item["price"], item["was_price"], item["percent_off_text"])
product = ql.product("200885")["data"]
print(product["name"], product["price"], product["unit_conversion"], product["subscribe_save"])
print(product["delivery_estimate"], product["returns"], product["key_specs"][:2])
reviews = ql.reviews("200885", sort="newest")["data"]
print(reviews["rating"], reviews["review_count"], reviews["total_pages"], reviews["rating_distribution"][0])
for r in reviews["reviews"][:3]:
    print(r["date"], r["rating"], r["title"], r["verified_buyer"])
hints = ql.suggestions("toner")["data"]
print(hints["keywords"][:3], [(p["sku"], p["price"]) for p in hints["products"]])
```

Captured in December 2026: a search for "copy paper" gave a total of
2,005 in 84 pages with 20 facets, led by Quill Brand 8.5" x 11" Copy
Paper, 10 reams (SKU 200885) at USD 72.99 per carton ($7.30/Ream as
shown) with next-day delivery, rated 4.6 from 4,354 reviews. The Copy
& Printer Paper category (`copy-paper/cbc/228`) gave a total of 1,754
in 74 pages with 19 facets and 18 category links, led by 10 Ream copy
paper (86). The Hot Deals page listed 48 of 1,671 deals, led by Quill
Brand Multipurpose Copy Paper (SKU 163147) at USD 64.99 with a was
price of USD 84.99 and "24% off" as shown. Item 200885 read USD 72.99
per carton (1 carton = 10 each), subscribe + save "Extra 5% off" at
USD 69.34, delivery "Tomorrow, Dec 7", free shipping and free returns
within 30 days, with 5 key specs and 18 specifications. Its reviews
came 10 a page over 436 pages, rated 4.6 from 4,355 reviews, 3,432 of
them 5 stars (79%). The suggestions for "toner" were 14 keywords and 2
products, led by an HP 148X black high yield toner cartridge (SKU
55426809) at USD 281.99. Failed calls and refused inputs are not
charged; a not-found is charged.

### 217. Off-price retail -- T.J. Maxx products, categories and stores

T.J. Maxx (tjmaxx.tjx.com, the US off-price retailer's online store),
US only, prices in USD, online assortment only. Keyword search up to
180 a page (`page_size`, default 180) up to page 200, sorted
`relevance` (the site's featured order, default), `newest`,
`brand_asc`, `brand_desc`, `price_asc` or `price_desc` and refined
with up to 8 ids in `filters`, exactly as an earlier answer gives them
in `facets` (category, size, color, price; each value carries a
`selected` flag), sent as a list; a search with no results is an empty
answer. One category listing by path, N- id or link (`url`), including
clearance and new arrivals, sorted, refined and paged the same way,
with breadcrumbs and the page's own subcategory links; the main menu;
one item by style id (`style_id`) or product link with the price,
`price_type`, the clearance flag, the original price and the Compare
At price as shown by T.J. Maxx with the site's own explanation of it
(`compare_at_help_text`), the exact units T.J. Maxx shows as available
online per SKU and in total, colors, sizes, the shipping surcharge,
detail bullets, breadcrumbs and images (an optional `color_id` picks
the color; a collection id starting COL returns the collection and its
items); the brand behind a grid tile whose brand is hidden
(`brand_hidden`); the store directory (every US store it lists,
including Puerto Rico) filtered by `state`, `city`, the start of a
`zip` and `features` (`delivery_service`, `homegoods`, `the_runway`),
in the directory's own order; and one store by `store_id` or store
page link with hours, features, position and the page's own nearby
stores. Not offered: stores near a ZIP by distance, search
suggestions, reviews and questions (the site has none), store stock,
store prices or pickup, UPCs. Namespace `tjmaxx`, 7 endpoints:
`search`, `category`, `categories`, `product`, `reveal_brand`,
`stores`, `store`. Credits: 1 per call. The request timeout is raised
to at least 180s on every endpoint (a search without results can take
up to about 60 seconds). See the
[T.J. Maxx API
page](https://scavio.dev/tjmaxx-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/tjmaxx-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
tj = client.tjmaxx
found = tj.search("throw blanket")["data"]
print(found["total"], found["total_pages"], [f["name"] for f in found["facets"]])
for item in found["items"][:2]:
    print(item["style_id"], item["brand"], item["title"], item["price"], item["compare_at_price_text"])
under_25 = tj.search("throw blanket", filters=["58827"], sort="price_asc")["data"]
print(under_25["total"], under_25["filters_applied"])
clearance = tj.category("clearance/_/N-3951437597", sort="newest")["data"]
print(clearance["category"]["name"], clearance["total"], [s["name"] for s in clearance["subcategories"][:3]])
menu = tj.categories()["data"]
print([c["name"] for c in menu["categories"]])
lamp = tj.product("1001204350")["data"]
print(lamp["name"], lamp["price"], lamp["price_type"], lamp["compare_at_price_text"], lamp["online_units_total"])
for sku in lamp["skus"]:
    print(sku["sku_id"], sku["color"]["name"], sku["size"]["name"], sku["online_units"])
hidden = [i for i in found["items"] if i["brand_hidden"]]
if hidden:
    print(tj.reveal_brand(hidden[0]["style_id"])["data"]["brand"])
pa = tj.stores(state="PA")["data"]
print(pa["directory_total"], pa["total"], [s["store_id"] for s in pa["stores"][:3]])
store = tj.store("611")["data"]
print(store["name"], store["address"]["city"], store["hours"], store["features"], len(store["nearby_stores"]))
```

Captured in December 2026: a search for "throw blanket" gave a total of
816 in 5 pages of 180 with 4 facets (category, size, color, price),
led by a MARTHA STEWART Chenille Santa Hat Throw Blanket (style
1001068078) at USD 34.99 with a Compare At price of $48 as shown by
T.J. Maxx; 21 of the 180 tiles had the brand hidden. The clearance
category (`clearance/_/N-3951437597`) gave a total of 13,889 in 78
pages with 14 subcategory links, led by an MV FASHION Made In Italy
Loose Fit Unstructured Blazer at USD 22.00, original price USD 39.99
and a Compare At price of $58 as shown. The main menu had 11 top links,
from new arrivals to trending now. Style 1001204350, an 18.5x26 Table
Lamp With Linen Shade by ESTATE BY HUDSON VALLEY LIGHTING, read USD
119.99 (`price_type` regular) with a Compare At price of $225 as shown
and 22 units shown as available online in its one SKU (White/Brass,
OS). The hidden brand of style 1001243798 was NAUTICA. The directory
listed 1,374 stores, 60 of them in Pennsylvania; store 611 (Abington,
PA) opens Mon-Thu 8:00AM-11:00PM and Fri-Sun 7:00AM-11:00PM, has the
delivery_service feature and lists 3 nearby stores. Failed calls and
refused inputs are not charged; a not-found is charged.

### 218. Grocery -- Albertsons, Safeway, Vons, Jewel-Osco and 8 more Albertsons Companies banners

Twelve Albertsons Companies grocery banners on one namespace, one
banner per request with `banner`: `safeway` (Safeway, default), `vons`
(Vons), `pavilions` (Pavilions), `albertsons` (Albertsons),
`jewelosco` (Jewel-Osco), `acmemarkets` (ACME Markets), `shaws`
(Shaw's), `starmarket` (Star Market), `tomthumb` (Tom Thumb),
`randalls` (Randalls), `carrsqc` (Carrs) and `haggen` (Haggen). US
only, prices in USD, as each banner's site shows them to a visitor who
is not signed in. One product by `product_id` (the same id works on
every banner) or product link, priced at the banner's default store
(`store_id` in the answer says which store; the product page does not
take a store), with `price`, `regular_price`, unit prices and `promo`:
the promotion exactly as shown, with its own label (Club Card Price,
Member Price or Sale Price), its amount, the text verbatim and its end
date; plus the UPC, aisle, the units shown for delivery, pickup and in
store, nutrition, allergens, ingredients, images, the review rollup
and the first page of reviews (never reviewer names). A product the
store does not sell comes back with `available` false and every price
null. One department (`department` from `categories`, or a department
link) at one store (`store_id` from `stores`): the department page's
own product carousels at that store's prices and stock, up to 14
products each with the carousel's own total, and the department's
aisles with their ids. The departments (with a `store_id`, each with
its `department_id`). The grocery stores near a 5-digit `zip` from the
banner's store locator, nearest first, with the business phone, hours,
holiday hours, services and pharmacy flag; a ZIP with none is an empty
answer. The current weekly ad of the banner's default store and its
division (`weekly_ad` takes no store): the opened publication's items
with the price line as the ad prints it and the ad's own deal line,
plus the names and dates of the other publications it lists. The
search box's suggestions for what a shopper has typed. Scavio computes
no discount or saving. Not offered: keyword search, the deals listings
and coupons. Namespace `albertsons`, 6 endpoints: `product`,
`department`, `categories`, `stores`, `weekly_ad`, `suggestions`.
Credits: 1 per call. The request timeout is raised to at least 180s on
every endpoint (the weekly ad and suggestions take about 15-60
seconds). See the
[Albertsons API
page](https://scavio.dev/albertsons-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/albertsons-product?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ab = client.albertsons
oat = ab.product("960536091")["data"]
print(oat["name"], oat["store_id"], oat["price"], oat["regular_price"], oat["unit_price"], oat["unit"])
print(oat["promo"]["label"], oat["promo"]["price"], oat["promo"]["ends_at"], oat["aisle"]["aisle"])
print(oat["inventory"], oat["rating"]["average"], oat["reviews_total"], len(oat["reviews"]))
stores = ab.stores("60657", banner="jewelosco")["data"]
for s in stores["stores"][:3]:
    print(s["store_id"], s["location_name"], s["address"]["street"], s["distance_miles"], s["phone"])
menu = ab.categories(banner="vons", store_id="2053")["data"]
print(menu["count"], [(d["department_id"], d["department"]) for d in menu["departments"][:4]])
cereal = ab.department("breakfast-cereal", store_id="1635")["data"]
print([a["name"] for a in cereal["subcategories"]])
for carousel in cereal["carousels"]:
    first = carousel["items"][0]
    print(carousel["title"], carousel["total"], first["name"], first["price"], first["promo"])
ad = ab.weekly_ad(banner="vons")["data"]
pub = ad["publications"][0]
print(ad["store"]["name"], ad["store"]["division"], pub["name"], pub["valid_from"], pub["valid_to"], pub["count"])
for item in pub["items"][:3]:
    print(item["name"], item["pre_price_text"], item["price_text"], item["post_price_text"], item["sale_story"])
print([s["text"] for s in ab.suggestions("chees")["data"]["suggestions"][:5]])
```

Captured in December 2026: product 960536091 on Safeway, Oatly Full
Fat Oatmilk - 64 Oz, was priced at the banner's default store 3132 at
USD 4.99 (`regular_price` 5.99, USD 0.08 per fl.oz) with a promo
labelled Club Card Price ending 2026-12-29, in the Dairy aisle (Milk &
Cream, Milk Alternatives), 39 units shown for delivery, pickup and in
store, rated 4.79 from 19 reviews (6 returned). Jewel-Osco listed 27
grocery stores near ZIP 60657, nearest store 3514 (Broadway &
Addison, 3531 N Broadway St, Chicago) at 0.57 miles, open 06:00 to
midnight and closed on 2026-12-25. Vons store 2053 had 20 departments,
from Baby Care to Wine, Beer & Spirits. The Breakfast & Cereal
department at Safeway store 1635 had 6 aisles and two carousels
(Trending now and Best sellers, 813 products each, 14 shown), led by
Nature Valley Oats n Honey Crunchy Granola Bars - 6-1.49 Oz at USD
2.99 (`regular_price` 5.99) with a Club Card Price promo ending
2026-12-08, in Aisle 5. The Vons weekly ad (default store Vons Midway
Dr, San Diego, division SoCal) opened Weekly Ad - SoCal, valid
2026-12-02 to 2026-12-08 with 205 items, such as CLIF Bars at 7.99
Member Price. Safeway's search box gave 20 suggestions for "chees",
starting with cheese (Dairy, Eggs & Cheese, Lucerne), cheesecake and
cheese slices. Failed calls and refused inputs are not charged; a
not-found is charged.

### 219. Skateboarding -- Skate Warehouse products, categories, brands and reviews

Skate Warehouse (skatewarehouse.com, the US online skate shop), US
only, prices in USD, online only (no store prices or store stock).
Keyword search, 20, 50 (default) or 100 a page (`page_size`) up to page
200, sorted `relevance` (default), `price_asc`, `price_desc`,
`name_asc` or `name_desc` and filtered with up to 8 `filters`: a list
of `{facet, value}` objects exactly as an earlier answer gives them in
`facets` (Brand, Size, Color, Price, New, Clearance, Bestseller and
type-specific facets, each value with its count), sent unchanged (a
value can contain a comma). Search returns the site's full filtered
list of matches, which can hold more items than the site's quick
search box, since that box sends some words straight to a category
page. One category, brand or clearance listing by code (`category`,
e.g. `SALESHOE`, `BONESBR`), category page (`decks.html`) or link
(`url`), sorted, filtered and paged the same way, with the page's own
sub-category links; `product_type` (for example `Shoes`, `Wheels`,
`Decks`) adds the filters the site offers within that type, and
`category.name` is null for a category sent by code. One product by
`code` or link (optional `color`) with every size and color the page
offers to buy: price, GTIN-13 and the stock text exactly as shown
(`in_stock_text` is "Yes", a number or "6+"; `in_stock_units` is set
only when a plain number is shown), plus the MSRP and the site's own
"You Save" line as shown, the sale badge, the deal line, the style
number, the season code, the description bullets, the rating, the star
distribution and the reviews. All of a product's reviews in one answer
(rating, title, text, date, the site's own "Would Recommend" mark;
never reviewer names or places). Every brand on the brands page (149
in December 2026) and the category menu. Prices are as shown by Skate
Warehouse; Scavio computes no saving of its own. Namespace
`skatewarehouse`, 6 endpoints: `search`, `category`, `product`,
`reviews`, `brands`, `categories`. Credits: 1 per call. The request
timeout is raised to at least 180s on every endpoint (most calls answer
in a few seconds). See the
[Skate Warehouse API
page](https://scavio.dev/skatewarehouse-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/skatewarehouse-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
sw = client.skatewarehouse
found = sw.search("bones reds bearings", sort="price_asc", page_size=20)["data"]
print(found["total"], found["total_pages"], [f["name"] for f in found["facets"]])
for item in found["items"][:3]:
    print(item["code"], item["name"], item["price_text"], item["flags"], item["rating"])
brand = found["facets"][1]["values"][0]["filter"]  # {"facet": "Brand", "value": "Bones Bearings"}
print(sw.search("bones reds bearings", filters=[brand])["data"]["filters_applied"])
shoes = sw.category("SALESHOE", sort="price_asc", page_size=20)["data"]
print(shoes["category"]["code"], shoes["total"], shoes["total_pages"])
for item in shoes["items"][:2]:
    print(item["name"], item["price_text"], item["msrp_text"], item["flags"])
truck = sw.product("INELSTR", color="SI")["data"]
print(truck["full_name"], truck["brand"], truck["price"], truck["price_high"], truck["style_number"])
for sku in truck["skus"]:
    print(sku["sku"], sku["price"], sku["in_stock_text"], sku["in_stock_units"], sku["gtin13"])
wheels = sw.reviews("SFBNWH")["data"]
print(wheels["name"], wheels["rating"], wheels["review_count"])
for r in wheels["reviews"]:
    print(r["rating"], r["title"], r["date"], r["would_recommend"])
brands = sw.brands()["data"]
print(brands["count"], [b["name"] for b in brands["brands"] if b["popular"]][:5])
menu = sw.categories()["data"]
print(menu["count"], [(c["name"], c["group"], c["code"] or c["path"]) for c in menu["categories"][:4]])
```

Captured in December 2026: a search for "bones reds bearings" sorted
`price_asc` (20 a page) gave a total of 7 on one page with 3 facets
(Bestseller, Brand, Price), from a Bones Swiss Type Filled Sticker Red
at $2.99 to Bones Ceramic Super Reds Bearings at $79.95; Bones Reds
Bearings (code BSREDBR) read $24.95 with the Best Seller badge, rated 5
from 3 reviews. The SALESHOE category sorted
`price_asc` gave a total of 34 in 2 pages of 20, led by Adidas Campus
ADV Shoes Cardboard/Black/White at $40.00 with an MSRP of $100.00 as
shown and the site's badge "Clearance -60%". Product INELSTR in color
SI, the Independent Stage 11 Standard Truck Silver (style number
33131982, season 26Q2-C1), read $20.95 to $30.95 across 6 truck sizes
from 7.75" to 9", each with the stock text "6+" as shown (so
`in_stock_units` is null) and its GTIN-13, with the notice "Trucks
sold individually. For a pair (2 trucks) please select Quantity 2.".
Spitfire Burners Wheels (SFBNWH) had 2 reviews, both 5 stars. The
brands page listed 149 brands, 12 of them in its Popular Brands block,
led by Independent, Nike SB and Spitfire, and the category menu 47
links, from the Holiday Gift Guide and Clearance to Decks (`decks.html`)
and Complete Skateboards. Failed calls and refused inputs are not
charged; a not-found is charged.

### 220. Books -- Books-A-Million books, bargains, store stock, lists and reviews

Books-A-Million (booksamillion.com, the US bookstore chain), US only,
prices in USD. Keyword search (a title, an author or an ISBN), 20 a
page up to page 500, sorted `relevance` (default), `bestseller`,
`release_date`, `price_asc` or `price_desc` and filtered with up to 6
`filters`: a list of `{facet, value}` objects exactly as an earlier
answer gives them in `facets` (product type, subject, author, format,
series, price range, age range, language, new releases, each value with
its count), one value per facet, sent unchanged (a value can contain a
comma, e.g. the author `Frost, Mark`); `in_stores_only=True` keeps the
items the site marks as available in its stores. The site counts at
most 10,000 results (`total_capped` says when that cap is hit). `deals`
is the same search on the site's Bargains product type (equal to
`search` with the filter `product_type` = `Bargains`, so a
`product_type` filter is refused there), bestselling first, with the
struck-through retail price as shown. One product by `id` (ISBN-13,
ISBN-10 or the site's id), `isbn` or link (`url`) with the price shown,
the online, in-store, Millionaire's Club and retail prices and the
site's own `savings_pct` / `savings_amt` as shown by Books-A-Million
(online and in-store prices can differ for the same book), ISBN-13,
ISBN-10, UPC, format, publisher, dates, dimensions, page count, other
formats, subject paths, online availability, promotions and notices.
`store_stock` gives the exact copies on hand (`units_on_hand`) at the
stores within 50 miles of a US ZIP, with each store's status line,
address, phone, hours and distance; `stores` the stores near a ZIP. The
site's store locator lists at most 5 stores even when it counts more
(`total_results` is its count, `count` the stores listed), and
`units_on_hand` is null for items where the site shows no unit counts
(some non-book items). `lists` reads a curated list (bestsellers, coming
soon, staff and seasonal picks) by name or link, every item in the
site's order. `reviews` gives 10 reviews a page, newest first, with the review summary
(average, counts, star histogram, share who recommend it, tags); never
reviewer names or places. Scavio computes no saving of its own.
Namespace `booksamillion`, 7 endpoints: `search`, `deals`, `product`,
`store_stock`, `stores`, `lists`, `reviews`. Credits: 1 per call. The
request timeout is raised to at least 180s on every endpoint (search
and reviews can take about 15-35 seconds). See the
[Books-A-Million API
page](https://scavio.dev/booksamillion-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/booksamillion-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
bam = client.booksamillion
found = bam.search(
    "cookbook",
    filters=[
        {"facet": "product_type", "value": "Books"},
        {"facet": "bisac_descriptions", "value": "Courses & Dishes - General"},
    ],
    in_stores_only=True,
)["data"]
print(found["total"], found["total_capped"], found["total_pages"], [f["name"] for f in found["facets"]])
for item in found["items"][:3]:
    print(item["id"], item["title"], item["format"], item["price"], item["availability_text"])
deals = bam.deals(filters=[{"facet": "bisac_descriptions", "value": "Fantasy - General"}])["data"]
for item in deals["items"][:3]:
    print(item["title"], item["format"], item["price"], item["retail_price"])
author = deals["facets"][1]["values"][0]["filter"]  # {"facet": "authors", "value": "Frost, Mark"}
print(bam.deals(filters=[author])["data"]["filters_applied"])
book = bam.product("9780593201886")["data"]
print(book["title"], book["online_price"], book["store_price"], book["club_price"], book["retail_price"])
print(book["saving_text"], book["savings_pct"], book["savings_amt"], book["notices"])
stock = bam.store_stock("32801", id="9780441172719")["data"]
print(stock["total_results"], stock["count"], stock["stores_with_units"])
for s in stock["stores"]:
    print(s["store_id"], s["short_name"], s["distance_mi"], s["availability"], s["units_on_hand"])
near = bam.stores("30303")["data"]
print(near["total_results"], [(s["short_name"], s["phone"], s["hours"]) for s in near["stores"][:2]])
fiction = bam.lists("bestfiction")["data"]
print(fiction["name"], fiction["count"], [(i["title"], i["price"], i["saving_text"]) for i in fiction["items"][:3]])
reviews = bam.reviews("9780441172719")["data"]
print(reviews["summary"]["average_rating"], reviews["summary"]["review_count"], reviews["total_pages"])
for r in reviews["reviews"][:3]:
    print(r["rating"], r["title"], r["created_at"], r["would_recommend"], r["verified_buyer"])
```

Captured in December 2026: a search for "cookbook" filtered to
`product_type` Books and the subject "Courses & Dishes - General", with
`in_stores_only=True`, gave a total of 189 in 10 pages of 20 with 6
facets (New Releases, Format, Series, Author, Price Range, Language),
led by Best of the Best from Bell's Best Cookbook (paperback, $17.95,
"In Stock") and Tasting History (hardcover, $32.50). The bargain books
in "Fantasy - General" were 7, bestselling first, led by Alliance: The
Paladin Prophecy Book 2 (Bargain - Paperback) at $3.97 with the retail
price $9.99 struck through, and its Author facet listed the value
"Frost, Mark". Frank Herbert's Dune Saga 6-Book Boxed Set
(9780593201886) read $89.60 online and for Millionaire's Club members,
$112.00 in stores and $112.00 retail, with the site's "Save 20%"
($22.40) and the notice "Item may not be eligible for special
discounts or coupons.". For Dune (9780441172719) near ZIP 32801 the
locator counted 6 stores and listed 5, 4 of them with copies: 0 at
Kissimmee (The Loop), 14.19 miles away ("OUT OF STOCK"), 3 at Orlando
(Posner Commons), 4 at Leesburg, 3 at Merritt Island and 3 at Viera.
Near ZIP 30303 it counted 7 stores and listed 5, nearest Sandy Springs
at 8.82 miles. The Bestselling Fiction list held 63 items, led by A
Court of Splintered Harmony (hardcover, $24.00, "Save 25%"). Dune had
an average rating of 4.78 from 50 ratings and 43 reviews (5 pages of
10). Failed calls and refused inputs are not charged; a not-found is
charged.

### 221. Toys and gifts -- Disney Store search, listings, products, availability, suggestions, reviews and menu

Disney Store (disneystore.com, the US store), US only, prices in USD
(`country` takes `us` only). Keyword search and listing pages (a
category, brand, character, franchise or movie page, or `/sale/`, by
`path` or link) share the same controls: the site's four sorts
(`most_popular`, `newest`, `price_asc`, `price_desc`; omitted, the site's
default order), `page` and `page_size` up to 48 (24 by default),
`on_sale`, `min_price` / `max_price` and up to 6 `filters` as a dict of
filter name to one value or a list of values (`product_type`,
`character`, `franchise`, `movie_show`, `gender`, `age`, `size`,
`brand`, `toys_by_age`, `department`), with values from an answer's
`facets`. Filters are sent unchanged: a value with a comma, such as
`Cars, Trains & RC Toys`, is one value and is never split. The site
sends some keywords to a character, brand or category page:
`redirected_to` names it and the items are that page's, with your sort,
filters and page kept. A guessed listing path the site sends elsewhere
also answers with `redirected_to`. `product` by `pid` (case-sensitive; a
master id ends in M) or link gives the price, badges, every size and
color with its variant id and price, details, features, images and the
rating. `availability` gives one product or variant's price, was price,
the date the shown price ends (e.g. a sale's end date), pre-order,
back-order and low-stock flags, the maximum quantity and the promotion
text as shown; stock is flags only, the site shows no unit counts (for a
master id send `options`, e.g. `{"size": "M"}`). `suggestions` returns
the search box's terms and products, `reviews` the newest reviews of a
product, up to 8 (older reviews are not offered), with the totals and
rating breakdown and no reviewer names, nicknames or places (customer
photo links are kept), and `categories` the site menu. Prices are as
shown by Disney Store; Scavio computes no saving. Namespace
`disneystore`, 7 endpoints: `search`, `listing`, `product`,
`availability`, `suggestions`, `reviews`, `categories`. Credits: 1 per
call. The request timeout is raised to at least 180s on every endpoint
(a page of 48 can take about 30 seconds, reviews about 15). See the
[Disney Store API
page](https://scavio.dev/disneystore-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/disneystore-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ds = client.disneystore
found = ds.search("lightsaber", page_size=24)["data"]
print(found["total"], found["has_more"], found["redirected_to"], [f["name"] for f in found["facets"]])
for item in found["items"][:3]:
    print(item["pid"], item["name"], item["price"], item["was_price"], item["rating"], item["badges"])
toys = ds.search("stitch", filters={"product_type": ["Cars, Trains & RC Toys", "Plush"]})["data"]
print(toys["filters"], toys["count"])
plush = ds.listing("/toys-plush/plush/", sort="newest")["data"]
print(plush["canonical_url"], plush["total"], plush["price_range"])
shirt = ds.product("5201058381487M")["data"]
print(shirt["name"], shirt["price"], shirt["variant_count"], shirt["max_quantity"])
for v in shirt["options"][0]["values"]:
    print(v["value"], v["variant_id"], v["price"], v["selectable"])
stock = ds.availability("5201058381487M", options={"size": "M"})["data"]
print(stock["pid"], stock["price"], stock["price_ends_at"], stock["availability_messages"])
print(stock["low_stock"], stock["pre_order"], stock["back_order"], stock["promotions"])
typed = ds.suggestions("elsa")["data"]
print([(t["text"], t["kind"], t["path"]) for t in typed["terms"]], typed["product_count"])
reviews = ds.reviews("419079084116")["data"]
print(reviews["total_reviews"], reviews["average_rating"], reviews["rating_distribution"], reviews["count"])
for r in reviews["reviews"][:3]:
    print(r["rating"], r["title"], r["submitted_at"], r["recommended"])
menu = ds.categories()["data"]
print(menu["section_count"], menu["category_count"], [c["name"] for c in menu["categories"]])
```

Captured in December 2026: a search for "lightsaber" counted 58 items
(24 on the first page, prices from $19 to $401), led by the Obi-Wan
Kenobi Legacy LIGHTSABER Set at $249.99, with six facets (Product Type,
Gender, Age, Franchise, Movie/Show, Character). The Plush listing
(`/toys-plush/plush/`) sorted newest held 353 items, led by the Mickey
Mouse Basketball Plush mini bean bag at $19.99 with the site's "New"
badge. The Sorcerer Mickey Mouse Pullover Sweatshirt for Adults
(5201058381487M) read $69.99 in 6 sizes (S to 3XL) with a maximum
quantity of 20; its size M (variant 452012202871) was available, "In
Stock", not low stock, pre-order or back-order, priced from 2026-07-27
with no end date. "elsa" suggested the Elsa character page and 6
products, led by the Elsa Costume for Kids at $59.99. Product
419079084116 had 9 ratings averaging 5, of which 8 had text, and all 8
came back. The menu
held 8 sections and 183 links. Failed calls and refused inputs are not
charged; a not-found is charged.

### 222. Toys and gifts -- Build-A-Bear search, listings, products, workshops, workshop availability, suggestions and menu

Build-A-Bear Workshop (buildabear.com, the US store), prices in USD
(`country` takes `us` only). Keyword search and listing pages (a
category, character or collection page, `/new-arrivals` or `/sale`, by
`path` or link) share the same controls: the site's six sorts
(`best_match`, `best_sellers`, `newest`, `alphabetical`, `price_desc`,
`price_asc`; omitted, the site's default order), `page` and `page_size`
up to 48 (12 by default), `min_price` / `max_price` (a price band from
the answer's `price_bands`) and up to 8 `filters` as a dict of the
site's own refinement ids to one value or a list of values (several
values of one id match any of them), with the ids and values from an
answer's `facets` (`facets[].attribute`, e.g. `color` or
`filtersAnimal`, and `options[].value`; the site shows no counts).
Filters are sent unchanged: a value with a comma is one value and is
never split. The site sends some keywords (a character or collection)
to its listing page: `redirected_to` names it and the items are that
page's, with your sort, filters and page applied. `product` by `pid`
(a string; keep the leading zeros, e.g. `028682`; a gift set id joins
several ids with underscores) or link gives the price, availability,
the in-store pickup flags, UPC, promotions, the parts of a gift set
(`bundle_items`), the average rating, breadcrumbs, FAQs and images.
`stores` lists the workshops near a US ZIP or a point (`latitude` /
`longitude`) within 15, 30 (default) or 50 miles; the US store's finder
also lists Canadian workshops, returned as listed with their `country`.
Each workshop has its published business phone, the `build_party` flag
and `hours` as the site lists them: a dated list of days, as given,
which can lag. `store_availability` tells which nearby workshops have a
product: yes or no per workshop only, no unit counts. `suggestions`
returns the search box's did-you-mean spelling and products, and
`categories` the site menu. Reviews are not available. Prices are as
shown by Build-A-Bear; Scavio computes no saving. Namespace
`buildabear`, 7 endpoints: `search`, `listing`, `product`, `stores`,
`store_availability`, `suggestions`, `categories`. Credits: 1 per call.
The request timeout is raised to at least 180s on every endpoint (most
answer in 1 to 8 seconds). See the [Build-A-Bear API
page](https://scavio.dev/buildabear-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/buildabear-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
bab = client.buildabear
found = bab.search("stitch", sort="price_asc")["data"]
print(found["total"], found["has_more"], found["redirected_to"], [f["attribute"] for f in found["facets"]])
for item in found["items"][:3]:
    print(item["pid"], item["name"], item["price"], item["was_price"], item["in_stock"], item["badges"])
bears = bab.search("bear", filters={"filtersAnimal": ["Teddy Bears", "Bunnies"], "color": "Pink"})["data"]
print(bears["filters"], bears["count"], [(b["label"], b["min_price"], b["max_price"]) for b in bears["price_bands"]])
plush = bab.listing("/stuffed-animals", sort="best_sellers", page_size=24)["data"]
print(plush["canonical_url"], plush["total"], plush["count"])
stitch = bab.product("028682")["data"]
print(stitch["name"], stitch["price"], stitch["availability"], stitch["upc"], stitch["rating"])
print(stitch["available_for_in_store_pickup"], stitch["sellable_in_store"], [p["name"] for p in stitch["promotions"]])
gift = bab.product("35078_35060")["data"]
for part in gift["bundle_items"]:
    print(part["pid"], part["name"], part["price"], part["available"])
near = bab.stores("63103", radius=50)["data"]
for w in near["stores"][:3]:
    print(w["store_id"], w["name"], w["city"], w["state"], w["country"], w["build_party"], w["hours"][:2])
have = bab.store_availability("028682", zip="10001")["data"]
print(have["nearby_store_count"], have["in_stock_count"], [w["name"] for w in have["not_in_stock_at"]])
typed = bab.suggestions("poke")["data"]
print([d["text"] for d in typed["did_you_mean"]], [(p["name"], p["price"]) for p in typed["products"]])
menu = bab.categories()["data"]
print(menu["section_count"], menu["category_count"], [c["name"] for c in menu["categories"]])
```

Captured in December 2026: Build-A-Bear sent the keyword "stitch" to
its Stitch character page (`/stuffed-animals/shop-by-character/stitch`),
which held 27 items; sorted price low to high, the first 12 were led by
Disney's Stitch 6-in-1 Sound at $7.50, with 13 facets and 3 price bands.
The Stuffed Animals listing (`/stuffed-animals`) sorted by best sellers
held 553 items, led by the Timeless Teddy Bear at $30, with 10 facets
and 6 price bands. The Disney Stitch Plush (028682) read $42, "In
Stock", available for in-store pickup, UPC 889794060274, an average
rating of 5 and 7 FAQs. The Moodicorn Unicorn Plush Gift Set
(35078_35060) read $49.50 with the site's "Sold Out" badge; its parts
were the Moodicorn Unicorn Plush at $36 (not available) and the Black
and Pink Skull Dress at $13.50 (available). Within 50 miles of ZIP
63103 the site listed 6 workshops, led by Build-A-Bear Workshop at
Union Station in Saint Louis. Within 30 miles of ZIP 10001, 13 of 15
nearby workshops had the Stitch plush. "poke" suggested "pokemon" and 5
products, led by the Pokémon Giant-Sized Gengar Plush Bundle at $149.
The menu held 8 sections and 185 categories. Failed calls and refused
inputs are not charged; a not-found is charged.

### 223. Cards, gifts and ornaments -- Hallmark search, listings, products, stores, store availability, reviews, suggestions and menu

Hallmark (hallmark.com, the US store), prices in USD (`country` takes
`us` only). Keyword search and listing pages (a category, collection or
theme page, `/sale/` or a pre-order listing, by `path` or link) share
the same controls: the site's eight sorts (`featured`, `best_sellers`,
`newest`, `top_rated`, `price_asc`, `price_desc`, `our_picks`,
`trending`; omitted, the site's default order), `page` and `page_size`
up to 99 (99 by default), `min_price` / `max_price` (a price band from
the answer's `price_bands`) and up to 8 `filters` as a dict of the
site's own refinement ids to one value or a list of values (several
values of one id match any of them), with the ids and values from an
answer's `facets` (`facets[].attribute`, e.g. `occasion`, `recipient`
or `Customer Rating`, and `options[].value`, each with the site's own
count). Values are plain text, e.g. `For Her` or `4,5`, and are sent
unchanged: a value with a comma is one value and is never split. The
site sends some keywords to a listing page: `redirected_to` names it and
the items are that page's, with your sort, filters and page applied; an
item number can land straight on its `product`. Each item carries
`units_available_online`, the site's own exact online unit count,
returned as the site's figure and never totalled. `product` by item
number (`pid`) or link gives the price, the was price and the site's own
`discount_percent` as shown, `units_available_online` and the site's
"Only N left" text, availability flags, pre-order, the delivery
estimate, specs and the rating; member prices are not offered. `stores`
lists Hallmark stores (most are independently owned Gold Crown stores)
near a US ZIP or a point (`latitude` / `longitude`), 8 per page up to
page 10, within the site's own 120-mile radius (there is no radius
parameter), each with its published business phone, weekly hours and
pickup flags. `store_availability` gives one product's status at those
stores as the site shows it (in stock, out of stock, ships to store with
its dates, call for availability, the site's own low-stock words): no
unit counts per store. `reviews` returns 4 per page in 4 sorts and
never names who wrote them. `suggestions` returns the search box's
phrases, products, categories and popular searches, and `categories`
the site menu. Prices are as shown by Hallmark; Scavio computes no
saving. Namespace `hallmark`, 8 endpoints: `search`, `listing`,
`product`, `stores`, `store_availability`, `reviews`, `suggestions`,
`categories`. Credits: 1 per call. The request timeout is raised to at
least 180s on every endpoint (most answer in 2 to 9 seconds). See the
[Hallmark API
page](https://scavio.dev/hallmark-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/hallmark-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
hmk = client.hallmark
found = hmk.search("keepsake ornament", sort="best_sellers", page_size=24)["data"]
print(found["total"], found["has_more"], found["redirected_to"], [f["attribute"] for f in found["facets"]])
for item in found["items"][:3]:
    print(item["pid"], item["name"], item["price"], item["was_price"], item["availability"], item["units_available_online"])
sale = hmk.listing("/sale/", page_size=24)["data"]
print(sale["canonical_url"], sale["total"], [(b["label"], b["min_price"], b["max_price"], b["count"]) for b in sale["price_bands"]])
recipient = next(f for f in sale["facets"] if f["attribute"] == "recipient")
print([(o["value"], o["count"]) for o in recipient["options"]])
gifts = hmk.listing("/sale/", filters={"recipient": ["For Her", "For Him"]}, sort="price_asc")["data"]
print(gifts["filters"], gifts["total"], [(i["name"], i["price"], i["was_price"], i["badges"]) for i in gifts["items"][:3]])
ornament = hmk.product("5QXR8102")["data"]
print(ornament["name"], ornament["price"], ornament["was_price"], ornament["discount_percent"], ornament["availability_messages"])
print(ornament["units_available_online"], ornament["low_stock_message"], ornament["highlight"], ornament["rating"], ornament["review_count"])
print([(d["name"], d["arrives"]) for d in ornament["delivery_options"]], [(s["name"], s["value"]) for s in ornament["specs"][:2]])
near = hmk.stores("64108")["data"]
print(near["radius_miles"], near["has_more"])
for s in near["stores"][:3]:
    print(s["store_id"], s["name"], s["city"], s["state"], s["distance"], s["phone"], s["store_pickup"], s["ship_to_store"])
status = hmk.store_availability("5QXR8102", zip="64108")["data"]
for s in status["stores"]:
    print(s["name"], s["distance"], s["product"]["status"], s["product"]["label"], s["product"]["in_stock"])
said = hmk.reviews("5QXR8102", sort="newest")["data"]
print(said["has_more"], [(r["rating"], r["title"], r["date"], r["bought_for"]) for r in said["reviews"]])
typed = hmk.suggestions("snoopy")["data"]
print(typed["phrases"], [(p["pid"], p["name"], p["price"]) for p in typed["products"]], [c["path"] for c in typed["categories"]])
menu = hmk.categories()["data"]
print(menu["section_count"], menu["category_count"], [c["name"] for c in menu["categories"]])
```

Captured in December 2026: Hallmark sent the keyword "keepsake
ornament" to its Keepsake Ornaments listing
(`/ornaments/keepsake-ornaments/`), which held 585 items with 11 facets;
sorted by best sellers, the first page of 24 was led by the Sweet Decade
2026 Ornament at $19.99 with 19,999 units available online as the site
gave them. The sale listing (`/sale/`) held 118 items with 10 facets
and 5 price bands, led by the Suns Out Mugs Out Mug, 16 oz. at $8.49
with a was price of $16.99, the site's SALE badge and 12 units online.
The Sweet Decade 2026 Ornament (5QXR8102) read $19.99, "In Stock",
"Only 19,800 left", Continuing Series, a rating of 5 from 36 reviews and
shipping that "Arrives 12/14–12/16", with store pickup offered. Near ZIP
64108 the site listed 8 stores on the first page within its 120-mile
radius, with more pages; for the same ornament, 5 of those 8 showed "In
stock", 2 "Call for availability" and the nearest "Ships to store
12/14–12/16". Its 4 newest reviews were rated 5, 5, 4 and 5. "snoopy"
suggested the phrase "snoopy", 3 products led by the Peanuts® Spotlight
on Snoopy The Perfect Gift Ornament at $20.99, and the Snoopy category.
The menu held 8 sections and 272 links. Failed calls and refused inputs
are not charged; a not-found is charged.

### 224. Collectibles, action figures and pre-orders -- Entertainment Earth search, listings, products, categories, deals, Drop Zone and suggestions

Entertainment Earth (entertainmentearth.com, the US store), prices in
USD (`country` takes `us` only). Keyword search and listing pages (a
theme, product type, company, character, collection or shop page, or a
combination, by `path` such as `/s/godzilla/t` or by link) share the
same controls: the site's seven sorts (`best_sellers`, `price_asc`,
`price_desc`, `newly_added`, `hot_off_the_truck`, `name_asc`,
`name_desc`; omitted, the site's default order), `page`, `page_size` of
60 (default), 99 or 198 (the site's own page sizes), `availability`
(`in_stock` or `pre_order`) and up to 8 `filters` as a dict of facet
names to one value or a list of values (several values of one facet
match any of them), with the names and values from an answer's `facets`
(`facets[].attribute`, e.g. `Theme`, `Product Type` or `Company`, and
`options[].value`, each with the site's own count). Values are plain
text as the facets show them, e.g. `Monsters, Inc.` or `Vinyl Figures`,
and are sent unchanged: a value with a comma is one value and is never
split. `applied_filters` is the site's own echo of what it applied; a
value the site ignored gets a note. A keyword the site answers with one
of its landing pages returns that page's items and its `landing_page`;
an item number can land straight on its `product`. Each item carries
the price and the was price as shown, the site's own stock words
(`availability`, e.g. In Stock, Sold Out or Estimated to Arrive in
February 2027), the pre-order `arrival_month` exactly as shown (a month
and year, never a day) and the site's company, theme, product type and
character labels. `product` by item number (`sku`) or link gives the
price, the was price and the site's own savings words as shown, stock
and pre-order flags, sizes for apparel, the UPC, company, theme, type,
character, collection, studio, age, country of origin, package size and
weight, the site's shipping notes and its related items; the site shows
no reviews. `categories` returns the site's A-Z pages of companies,
themes, product types or characters (`kind`; `letter` `top` for its Top
100, `all`, a letter or `#`) with each category's item count as shown.
`deals` returns the site's deals page with its current offers, or with
`section="not_mint"` its discounted Not Mint listing with struck
prices (sorts, paging, filters and availability apply to `not_mint`
only). `drop_zone` returns the site's Drop Zone launch calendar with the
date and time (Pacific Time) as shown, without a year. `suggestions`
returns the search box's own suggestions (shops, themes, collections,
characters, companies and items); a suggestion's count is the site's own
field and is not always the listing's total. Prices are as shown by
Entertainment Earth; Scavio computes no saving. Namespace
`entertainmentearth`, 7 endpoints: `search`, `listing`, `product`,
`categories`, `deals`, `drop_zone`, `suggestions`. Credits: 1 per call.
The request timeout is raised to at least 180s on every endpoint (most
calls answer in 3 to 15 seconds). See the [Entertainment Earth API
page](https://scavio.dev/entertainmentearth-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/entertainmentearth-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ee = client.entertainmentearth
found = ee.search("black series", sort="price_desc", page_size=99)["data"]
print(found["total"], found["has_more"], found["landing_page"], [f["attribute"] for f in found["facets"]])
for item in found["items"][:3]:
    print(item["sku"], item["name"], item["price"], item["was_price"], item["availability"], item["arrival_month"])
pops = ee.listing("/s/funko/c", filters={"Theme": "Monsters, Inc.", "Product Type": "Vinyl Figures"})["data"]
print(pops["total"], pops["applied_filters"], [(i["name"], i["price"], i["arrival_month"]) for i in pops["items"][:3]])
figure = ee.product("SUP82734Z")["data"]
print(figure["name"], figure["brand"], figure["price"], figure["was_price"], figure["availability"], figure["arrival_month"])
print(figure["upc"], figure["studio"], figure["age"], figure["country_of_origin"], figure["package"], figure["free_usa_shipping"])
print(figure["shipping_notes"], [(s["name"], s["value"]) for s in figure["specs"][:4]], len(figure["also_bought"]))
themes = ee.categories(kind="theme", letter="g")["data"]
print(themes["title"], [(c["name"], c["count"], c["path"]) for c in themes["categories"][:5]])
not_mint = ee.deals(section="not_mint", sort="price_asc")["data"]
print(not_mint["total"], [(i["name"], i["price"], i["was_price"]) for i in not_mint["items"][:3]])
calendar = ee.drop_zone()["data"]
print([(d["status"], d["date"], d["time"], d["label"]) for d in calendar["drops"][:5]])
typed = ee.suggestions("godz")["data"]
print([(s["term"], s["type"], s["count"], s["path"], s["query"]) for s in typed["suggestions"]])
```

Captured in December 2026: "black series" sorted by price, highest
first, returned 721 items over 11 facets, 99 to a page, led by the Men
in Black Noisy Cricket Limited Edition 1:1 Scale Prop Replica at
$494.99, "Estimated to Arrive in January 2027". The Funko company
listing (`/s/funko/c`) filtered to Theme "Monsters, Inc." and Product
Type "Vinyl Figures" held 12 items, both values echoed in
`applied_filters`, led by the Monsters, Inc. 20th Anniversary Mike with
Mitts Funko Pop! Vinyl Figure #1155 at $14.99, arriving March 2027.
The Godzilla ULTIMATES! Wave 09 King Ghidorah (Minus Zero) Action Figure
(SUP82734Z, Super7) read $195, "Estimated to Arrive in February 2027",
UPC 840418827345, studio Toho International, age 14 +, country of origin China,
a 3.43 lb package, free USA shipping and 20 related items. The themes
under G listed 50 entries led by G.I. Joe with 188 items. The Not Mint
listing, lowest price first, held 339 items, led by the Space Jam: A
New Legacy White Mamba Funko Pop! Vinyl Figure #1089, Not Mint at $4.80
with a was price of $11.99. The Drop Zone listed 21 launches: one
marked "Just Dropped" with its product, then 20 dated from "Monday,
December 7" to "Thursday, December 31" with times such as "9:00 am PT".
"godz" suggested the Godzilla shop, the godzilla theme (count 8), a
collection, a character and 5 items. Failed calls and refused inputs
are not charged; a not-found is charged.

### 225. Shoes, sneakers and store stock -- Journeys search, categories, brands, products, store stock, stores, suggestions and reviews

Journeys and Journeys Kidz (journeys.com, the US store), prices in USD
(`country` takes `us` only). Keyword search, category pages (by `path`
such as `/products/athletic-shoes-and-sneakers` or by link) and brand
pages (by the brand page's slug such as `vans`, or by link) share the
same controls: the site's five sorts (`relevance`, the default,
`newest`, `best_sellers`, `price_desc`, `price_asc`), `page` (48 items a
page, the site's fixed page size, so `page_size` takes only 48) and up
to 8 `filters` as a dict of facet names to one value or a list of values
(several values of one facet match any of them), with the names and
values from an answer's `facets` (`facets[].attribute`, e.g. `brand`,
`womens-sizes`, `price` or `product-type`, and `options[].value`, each
with the site's own count). Values are plain text as the facets show
them, e.g. `$50 - $75` or `casual shoes`, and are sent unchanged; a
value may not contain a comma, so send several values as a list.
`applied_filters` is the site's own echo of what it applied. `kidz=True`
searches the Journeys Kidz section (category paths under `/kidz/` and
Kidz brand links carry it themselves). Each item carries the price and
the list price as shown, the site's own `on_sale` flag, and `quantity`
(the style's stock quantity) and `times_bought` (its popularity figure):
both are Journeys' own figures exactly as the grid gives them, never
derived or totalled by Scavio. `product` by handle (`items[].handle`,
the slug with the style id) or link gives the price, list price, rating,
attributes, bullets, images, related colors and every size with its SKU,
size id, UPC, price and the site's own `in_stock_units`,
`warehouse_units` and `on_order_units` figures, backorder date and
availability. `store_stock` takes a product, a `size` (as the size
picker shows it, its short value or its `sku_id`) and a US `zip`, and
returns the nearby stores the site's own pickup check shows, nearest
first, each with its exact units for that size, pickup and
ship-to-store flags, published phone and hours; the site leaves out
stores in Puerto Rico, Hawaii and Alaska from this check. The check can
take 15 to 45 seconds, and the site sometimes refuses its own store
check: that call fails and is not charged. `stores` lists every store
the site's directory shows for a state (Journeys, Journeys Kidz, SHI
and Underground stores) and `store` one store's page with its weekly
hours. `suggestions` returns the search box's own terms and products.
`reviews` returns the review rollup (average, counts, star histogram,
recommended ratio and the site's fit, comfort and quality figures where
shown) and the 5 newest reviews only: later pages are not offered, and
reviewer names and locations are never returned. Prices are as shown
by Journeys; Scavio computes no saving. Namespace `journeys`, 9
endpoints: `search`, `category`, `brand`, `product`, `store_stock`,
`stores`, `store`, `suggestions`, `reviews`. Credits: 1 per call. The
request timeout is raised to at least 180s on `search`, `category`,
`brand`, `store_stock`, `suggestions` and `reviews`. See the [Journeys
API
page](https://scavio.dev/journeys-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/journeys-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
jr = client.journeys
found = jr.search("vans", sort="price_asc", page=2, filters={"price": "$50 - $75"})["data"]
print(found["total"], found["total_pages"], found["applied_filters"], [f["attribute"] for f in found["facets"]])
for item in found["items"][:3]:
    print(item["style_id"], item["name"], item["price"], item["list_price"], item["on_sale"], item["quantity"], item["times_bought"])
sneakers = jr.category(
    "/products/athletic-shoes-and-sneakers",
    filters={"price": "$50 - $75", "product-type": ["casual shoes", "sneakers"]},
)["data"]
print(sneakers["total"], sneakers["applied_filters"], [(i["name"], i["price"], i["list_price"]) for i in sneakers["items"][:3]])
old_skool = jr.brand("vans", filters={"brand-style": "vans old skool"})["data"]
print(old_skool["total"], [(i["name"], i["price"], i["handle"]) for i in old_skool["items"][:3]])
shoe = jr.product("vans-old-skool-skate-shoe-black-498066")["data"]
print(shoe["name"], shoe["price"], shoe["list_price"], shoe["rating"], shoe["review_count"])
for size in shoe["sizes"][:3]:
    print(size["size"], size["sku_id"], size["upc"], size["in_stock_units"], size["warehouse_units"], size["on_order_units"])
nearby = jr.store_stock(handle="vans-old-skool-skate-shoe-black-498066", size="8", zip="30301")["data"]
print(nearby["size"], nearby["stores_with_units"])
print([(s["name"], s["city"], s["distance_miles"], s["units"], s["pickup_available"]) for s in nearby["stores"][:5]])
tennessee = jr.stores("tn")["data"]
print(tennessee["count"], [(s["name"], s["banner"], s["slug"]) for s in tennessee["stores"][:3]])
shop = jr.store("journeys-tanger-outlets-nashville")["data"]
print(shop["title"], shop["address"], shop["city"], shop["hours"])
typed = jr.suggestions("nik")["data"]
print(typed["terms"], [(p["name"], p["price"], p["handle"]) for p in typed["products"]])
said = jr.reviews("vans-old-skool-skate-shoe-black-498066")["data"]
print(said["rollup"]["average_rating"], said["rollup"]["properties"], [(r["rating"], r["headline"]) for r in said["reviews"]])
```

Captured in December 2026: "vans" filtered to the price band "$50 -
$75" and sorted by price, lowest first, held 68 items over 2 pages;
page 2 held the last 20, led by the Vans Super Lowpro Skate Shoe - Big
Kid - Black at $64.99 with a quantity of 347 and times_bought 344 as
Journeys gives them. Page 2 of the athletic shoes and sneakers category
in the same price band (178 items, 4 pages) was led by the Converse
Chuck Taylor All Star High-Top Dark Swan Sneaker - Black / Pink at
$59.98 with a list price of $74.99, marked on sale and Exclusive. The
Vans brand page filtered to brand style "vans old skool" held 68 items,
led by the Vans Old Skool Skate Shoe - Black at $74.99. That product
(style 498066) read $74.99, a rating of 5 from 234 reviews and 21 sizes;
Mens 8/Womens 9.5 showed UPC 700053803855 with in_stock_units 34,
warehouse_units 769 and on_order_units 1. Store stock for size "8" near
ZIP 30301 resolved to Mens 8/Womens 9.5 and listed 20 stores with
units, nearest first: Locust Grove, GA at 10.51 miles with 2 units,
Morrow, GA with 1, and Lithonia, GA with 30 (pickup flag off,
ship-to-store flag on). The
Tennessee directory listed 24 stores across Journeys, Journeys Kidz,
SHI by Journeys and Underground by Journeys; the Tanger Outlets
Nashville store page gave its address in Antioch, TN and its weekly
hours. "nik" suggested 4 terms (nike, nike vomero 5, nike air force 1,
nike socks) and 3 products. The reviews rollup read an average of 4.77
from 2,617 ratings with a recommended ratio of 0.96 and a fit histogram
led by "Just Right", followed by the 5 newest reviews. Failed calls and
refused inputs are not charged; a not-found is charged.

### 226. Apparel and streetwear -- PacSun search, categories, brands, sale, products, store stock, stores and suggestions

PacSun (pacsun.com, the US store), prices in USD (`country` takes `us`
only; other countries and currencies are not offered). Keyword search,
listing pages (`category`, by `path` such as `/mens/graphic-tees/` or by
link), brand pages (`brand`, by the brand page's slug such as `adidas`,
with an optional `department` of `mens`, `womens` or `kids`) and the
sale page (`sale`, all or one `department`) share the same controls: the
site's five sorts (`featured`, `newest`, `best_sellers`, `price_asc`,
`price_desc`; omitted = the site's default order), `page` and
`page_size` (1 to 48 items a page, 48 by default) and up to 6 `filters`
as a dict of refinement ids to one value or a list of values (several
values of one refinement match any of them, up to 10 each), with the ids
and values from an answer's `facets` (`facets[].attribute`, e.g.
`brand`, `size`, `color` or `mens-shop-by-style`, and
`options[].value`). Values are plain text as the facets show them, e.g.
`Graphics & Tees` or `Fear of God ESSENTIALS`, and are sent unchanged;
a value may not contain `|`, so send several values as a list.
`applied_filters` is what the site reports as applied. Search returns
the site's own matches, which are loose: an unusual query can still
return items. Each item carries the price and the struck-through list
price as shown by PacSun, the site's own price texts, `on_sale` (the
site shows the price as reduced), the site's own promotion lines and
badges returned verbatim, and `likes`, the site's own like count.
`product` by `pid` (a product id or a variant id) or link gives the
same price fields, breadcrumbs, features, images, colors and every size
with its variant id (`sku`), the size picker's `in_stock` and
`selectable` flags and `availability`; each color is its own product
id. `store_stock` takes a US `zip` and either `sku` alone or `pid` /
`url` with `size`, and returns the nearby stores the site's own pickup
check lists, nearest first, each with the site's status for that size
as shown (e.g. Available, Out of Stock): a status, never a unit count.
`stores` lists the stores the site's store finder shows near a `zip` or
a `latitude` / `longitude` point within a `radius` of 15, 30, 50, 100 or
300 miles, and `store` one store's page with its in-store pickup flag
and hours. `suggestions` returns the search box's own terms and
products. Reviews are not offered. Scavio computes no saving. Namespace
`pacsun`, 9 endpoints: `search`, `category`, `brand`, `sale`,
`product`, `store_stock`, `stores`, `store`, `suggestions`. Credits: 1
per call. The request timeout is raised to at least 180s on `category`,
`brand`, `product` and `store_stock`. See the [PacSun API
page](https://scavio.dev/pacsun-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/pacsun-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ps = client.pacsun
found = ps.search("hoodie", filters={"brand": "Fear of God ESSENTIALS"})["data"]
print(found["total"], found["total_pages"], found["applied_filters"], [f["attribute"] for f in found["facets"]])
for item in found["items"][:3]:
    print(item["pid"], item["name"], item["price_text"], item["list_price_text"], item["on_sale"], item["likes"])
tees = ps.category("/mens/graphic-tees/", sort="best_sellers", filters={"size": ["M", "L"]})["data"]
print(tees["total"], [(i["name"], i["price"], i["list_price"], i["badges"]) for i in tees["items"][:3]])
adidas = ps.brand("adidas", department="mens", filters={"mens-shop-by-style": "Graphics & Tees"})["data"]
print(adidas["total"], adidas["applied_filters"], [(i["name"], i["price"]) for i in adidas["items"][:3]])
womens_sale = ps.sale(department="womens")["data"]
print(womens_sale["total"], [(i["name"], i["price"], i["list_price"], i["promotions"]) for i in womens_sale["items"][:3]])
hoodie = ps.product("0193519271044")["data"]
print(hoodie["name"], hoodie["price_text"], hoodie["list_price_text"], hoodie["promotions"], hoodie["badges"])
for size in hoodie["sizes"]:
    print(size["size"], size["sku"], size["in_stock"], size["availability"])
nearby = ps.store_stock("60601", pid="0193519271044", size="MED")["data"]
print(nearby["sku"], nearby["stores_available"], [(s["name"], s["city"], s["distance_miles"], s["status"]) for s in nearby["stores"]])
near_me = ps.stores("92627", radius=50)["data"]
print(near_me["count"], [(s["name"], s["slug"], s["distance_miles"]) for s in near_me["stores"][:3]])
shop = ps.store("fashion-island-newport-beach-ca-1237")["data"]
print(shop["title"], shop["address"], shop["phone"], shop["in_store_pickup"], shop["hours"])
typed = ps.suggestions("jean")["data"]
print([t["term"] for t in typed["terms"]], [(p["name"], p["price"], p["pid"]) for p in typed["products"]])
```

Captured in December 2026 (the grids were captured at `page_size` 12 to
keep the samples small; the default is 48): "hoodie" filtered to the
brand "Fear of God ESSENTIALS" held 23 items over 2 pages, led by the
Women's Yellow Modern Hoodie at $126.00 with a list price of $180.00 as
shown by PacSun and 51 likes. The men's graphic tees listing sorted by
best sellers held 3,062 items, led by the West Coast Choppers Raid
T-Shirt at $32.00 with a list price of $40.00 as shown, the badge "PS
Exclusive" and 8,658 likes. The adidas men's page sorted by price,
highest first, held 111 items, and the women's sale page filtered by
one of the site's Special Offer values held 215. Product 0193519271044,
the Pacsun Parallel Applique Striped Fleece Hoodie, read $67.96 with a
list price of $84.95 as shown, three promotion lines and the badge "New
Arrival" as shown by PacSun, 95 likes and five sizes, SML to XXLRG,
with XXLRG out of stock. Store stock for size MED (variant 10043635)
near ZIP 60601 listed 8 stores, nearest first from Skokie, IL at 13.7
miles: the Woodfield store in Schaumburg, IL read Available and the
other 7 read Out of Stock. The store finder near ZIP 92627 within 50
miles listed 19 stores, nearest Fashion Island in Newport Beach, CA at
3.36 miles; that store's page showed in-store pickup and its weekly
hours. "jean" suggested 5 terms (jeans, jeans men, jean skirt, jeans
for women, jean shorts) and 4 products. Failed calls and refused inputs
are not charged; a not-found is charged.

### 227. Shoes and store stock -- Rack Room Shoes search, categories, sale, brands, products, stores, store stock and reviews

Rack Room Shoes (rackroomshoes.com, one US store shared with Off
Broadway Shoe Warehouse), prices in USD (`country` takes `us` only).
Keyword search, category pages (`category`, by `code` such as `womens`
or `womens-boots`, or by link), the site's On Sale page (`sale`) and
brand pages (`brand`, by the brand page's code such as `nike`, `crocs`
or `dr.martens`) share the same controls: the site's seven sorts
(`relevance`, `new_arrivals`, `top_rated`, `brand_asc`, `brand_desc`,
`price_asc`, `price_desc`), `page` and `page_size` (30 or 90 items a
page, 30 by default) and `filters` as a dict of facet names to one
value or a list of values, with the names and values from an answer's
`facets` (`facets[].name`, e.g. `category`, `style`, `sizeWomens` or
`priceRange`, and `options[].value`). Values are plain text as the
facets show them, e.g. `Bootie & Ankle Boots` or `$20 - $29.99`, and
are sent unchanged; several values of a `multi_select` facet match any
of them, several values of a facet with `multi_select` false must all
match (the site's own rule). `applied_filters` is what the site
applied; the site's own search can add a filter of its own for a
keyword, and that shows there with a note. The site serves up to 1,000
items of one grid (34 pages of 30, 12 of 90) even when `total` is
higher; `total_exhaustive` is the site's own flag for an exact count.
Each item carries `price` and `compare_price` as shown by Rack Room
Shoes; when the site shows "See Price in Cart" instead, both are null
and `price_visible` is false. `product` by `code` (6 digits) or link
gives the same price fields, `price_type`, `min_price` / `max_price`,
the site's own pickup, ship and expedited flags, categories, features,
the style's other colors and every size with its 12-digit
`variant_code`, width, size conversion, UPC and price. `stores` lists
the store finder's stores near a `zip` or a `latitude` / `longitude`
point (`radius_miles` up to 100), nearest first, each with its banner
(Rack Room Shoes or Off Broadway Shoe Warehouse), published phone,
status, pickup and curbside flags, weekly hours and dated special
hours. `store_stock` takes a `variant` and either one `store` (its
`store_number`) or a US `zip` with `max_stores` (1 to 20, 4 by
default), and returns the site's own `stock_level` and `status`
(`inStock`, `lowStock` or `outOfStock` as the site writes it) per
store, nearest first, with the site's `value_rounded` flag; an unknown
store is a charged 404, never a 0. `reviews` returns the rollup and the
first page of 10 newest reviews only, with no reviewer names. Scavio
computes no saving and never totals the stock figures. Namespace
`rackroomshoes`, 8 endpoints: `search`, `category`, `sale`, `brand`,
`product`, `stores`, `store_stock`, `reviews`. Credits: 1 per call,
except `store_stock` by `zip`: ceil((N + 1) / 5) for N stores checked
(4 stores = 1 credit, 5 = 2, 20 = 5; held for `max_stores`, charged
for the stores actually checked); `credits_used` in the response is
the exact charge. The request timeout is raised to at least 180s on
`search`, `category`, `sale`, `brand`, `store_stock` and `reviews`. See
the [Rack Room Shoes API
page](https://scavio.dev/rackroomshoes-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/rackroomshoes-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
rr = client.rackroomshoes
found = rr.search("boots", filters={"style": "Bootie & Ankle Boots"})["data"]
print(found["total"], found["total_exhaustive"], found["total_pages"], found["applied_filters"], [f["name"] for f in found["facets"]])
for item in found["items"][:3]:
    print(item["code"], item["brand"], item["name"], item["price"], item["compare_price"], item["price_visible"], item["on_sale"])
womens = rr.category("womens", page=2, filters={"style": "Bootie & Ankle Boots"})["data"]
print(womens["total"], [(i["name"], i["price"], i["price_note"]) for i in womens["items"][:3]])
on_sale = rr.sale(sort="price_asc", filters={"priceRange": "$20 - $29.99"})["data"]
print(on_sale["total"], [(i["name"], i["price"], i["compare_price"]) for i in on_sale["items"][:3]])
crocs = rr.brand("crocs", filters={"sizeWomens": ["8", "8.5"]})["data"]
print(crocs["total"], crocs["applied_filters"], [(i["name"], i["price"]) for i in crocs["items"][:3]])
shoe = rr.product("402698")["data"]
print(shoe["brand"], shoe["name"], shoe["price"], shoe["compare_price"], shoe["price_type"], len(shoe["colors"]))
for size in shoe["sizes"][:3]:
    print(size["variant_code"], size["size"], size["width"], size["upc"], size["pickup_available"])
near_me = rr.stores("27601")["data"]
print(near_me["total"], [(s["store_number"], s["name"], s["banner"], s["distance_miles"]) for s in near_me["stores"][:3]])
one_store = rr.store_stock("060724026984", store="442")["data"]
print([(s["name"], s["stock_level"], s["status"], s["value_rounded"]) for s in one_store["stores"]])
by_zip = rr.store_stock("070724026983", zip="27601", max_stores=4)["data"]
print(by_zip["count"], by_zip["stores_in_stock"], [(s["name"], s["city"], s["stock_level"], s["status"]) for s in by_zip["stores"]])
said = rr.reviews("402698")["data"]
print(said["total"], said["rollup"]["average_rating"], said["rollup"]["recommended_ratio"], said["rollup"]["rating_histogram"])
for review in said["reviews"][:3]:
    print(review["rating"], review["headline"], review["created_at"], review["verified_buyer"])
```

Captured in December 2026: "boots" filtered to the style "Bootie &
Ankle Boots" held about 747 items (not an exact count, as the site
flags it) over 25 pages of 30, led by the Bjorndal Womens Judy Boot at
$29.99 with a compare price of $84.99 as shown by Rack Room Shoes. Page
2 of the womens category with the same style (689 items) opened with a
Sorel boot showing "See Price in Cart" (price null). The On Sale page
sorted by price, lowest first, and filtered to "$20 - $29.99" held 450
items, and the crocs brand page held 479. Product 402698, the Nike
Womens Court Vision Low Sneaker, read $59.97 with a compare price of
$84.99 as shown (price type FROM), 10 sizes, each with its 12-digit
variant code and UPC, and 30 other colors. The store finder near ZIP
27601 listed 18 stores, nearest Crabtree Valley Mall in Raleigh, NC at
5.3 miles. Store stock for variant 070724026983 at the 4 stores nearest
ZIP 27601 (1 credit) read a stock level of 1 (inStock) at 2 of them and
0 (outOfStock) at the other 2. The reviews of product 402698 showed a
4.77 average from 200 ratings with a recommended ratio of 0.98, followed
by the 10 newest reviews. Failed calls and refused inputs are not
charged; a not-found is charged.

### 228. Sporting goods and store stock -- Scheels search, categories, brands, products, store stock, stores, reviews and suggestions

Scheels (scheels.com, one US store), prices in USD (`country` takes
`us` only). Keyword search, category pages (`category`, by `slug` such
as `running-shoes` or `fishing-reels`, optionally one `brand` within
it, or by link) and brand pages (`brand`, by the brand name as the site
shows it, optionally within a `category` slug) return the FIRST 24
items of the grid only, in the site's own order: the site loads further
items as the shopper scrolls, and that is not offered, so there is no
`page` parameter. Use the site's four sorts (`most_popular`, `newest`,
`price_asc`, `price_desc`) or `on_sale=True` (the site's own On Sale
refinement) to reach other items; `total` is the site's own count and
`has_more` says more items exist. No other filters of the site's filter
panel are offered. Each item carries `min_price` / `max_price` and
`min_regular_price` / `max_regular_price` as shown by Scheels, the
site's own `on_sale` and `promotional_sale` flags, rating, review count,
badge and its variants' SKUs. A category the site has moved answers a
charged 404 naming its new address. `product` by `product_id`, `sku` or
link gives the product's details as its page shows them (category,
specifications, features, restricted states, the ships-from-vendor
flag, the site's own social proof and callout labels) and every variant
with its SKU, UPC, color, size, price, list price and the site's EXACT
`online_units`. `store_stock` (same product reference) gives the
site's EXACT units of each variant at each Scheels store, with
`in_stock` and `low_stock` flags; filter by `sku` (one or a list),
`store` (one or a list of store numbers), `state` or the stores nearest
a `zip` (`max_stores`, 1 to 50, 5 by default; the distance is computed
by Scavio). `other_channels` (a banquet table, Scheels Hardware, Canada
availability) are never stores and never counted as stores. `stores`
lists every Scheels store, or those in a `state`, or nearest first from
a `zip`, with the published phone, weekly hours and the site's pickup
flags. `reviews` returns the rollup (rating, 1-5 star breakdown, the
averages of the rating dimensions) and the reviews the page shows in
one visit, up to 63, with buyer comments; there is no paging, and no
reviewer or commenter names. `suggestions` returns the search box's own
terms and products for a few letters. Scavio computes no saving and
never totals the stock figures. Namespace `scheels`, 8 endpoints:
`search`, `category`, `brand`, `product`, `store_stock`, `stores`,
`reviews`, `suggestions`. Credits: 1 per call. `search`, `category`,
`brand`, `reviews` and `suggestions` can take 20 to 60 s; some calls
fail at the source and are answered as an unbilled 502.
The request timeout is raised to at least 180s on those five. See the
[Scheels API
page](https://scavio.dev/scheels-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/scheels-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
sc = client.scheels
found = sc.search("yeti cooler", sort="price_asc")["data"]
print(found["total"], found["has_more"], found["count"], [s["sort"] for s in found["sorts"]])
for item in found["items"][:3]:
    print(item["product_id"], item["sku"], item["name"], item["min_price"], item["max_price"], item["min_regular_price"], item["on_sale"])
reels = sc.category("fishing-reels", sort="price_asc", on_sale=True)["data"]
print(reels["url"], reels["total"], [(i["name"], i["min_price"], i["min_regular_price"]) for i in reels["items"][:3]])
yeti = sc.brand("YETI", category="drinkware")["data"]
print(yeti["total"], [(i["name"], i["min_price"], i["max_price"], i["badge"]) for i in yeti["items"][:3]])
jacket = sc.product(sku="19277618041")["data"]
print(jacket["product_id"], jacket["name"], jacket["min_price"], jacket["max_price"], jacket["restricted_states"], jacket["ships_from_vendor"])
for v in jacket["variants"][:3]:
    print(v["sku"], v["upc"], v["color"], v["size"], v["price"], v["list_price"], v["in_stock"], v["online_units"])
stock = sc.store_stock("35481-104050", zip="58103", max_stores=3)["data"]
for v in stock["variants"][:3]:
    print(v["sku"], v["size"], v["online_units"], [(s["name"], s["units"], s["low_stock"], s["distance_miles"]) for s in v["stores"]], v["other_channels"])
nd = sc.stores(state="ND")["data"]
print(nd["count"], [(s["store_number"], s["name"], s["phone"], s["pickup_available"]) for s in nd["stores"]])
said = sc.reviews("35481-104050")["data"]
print(said["rating"], said["review_count"], said["rating_breakdown"], [(d["name"], d["average"]) for d in said["dimensions"]])
for review in said["reviews"][:3]:
    print(review["rating"], review["title"], review["text"], review["created_at"], review["recommended"])
typed = sc.suggestions("yet")["data"]
print(typed["suggestions"], [(p["name"], p["min_price"]) for p in typed["products"]])
```

Captured in December 2026: "yeti cooler" sorted by price, low to high,
held 159 items (the first 24 offered), led by the YETI Replacement
MagSlider at $3. The fishing-reels category On Sale, sorted the same
way, held 27 items, led by the Abu Garcia Vengeance Tactical Spinning
Reel at $19.99 with a regular price of $39.99 as shown by Scheels. YETI
within drinkware held 232 items, led by the YETI Rambler with Magslider
Lid 20 oz. Tumbler at $24.50 to $40 (regular $35 to $40) with the
site's "Best Seller" badge. SKU 19277618041 opened the Men's Carhartt
Washed Duck Insulated Active Jacket (product 35481-104050) at $129.99
to $139.99 with 24 variants in 5 colors; that variant (Carhartt Brown,
2XLarge) read $129.99 with 3,934 units online. Store stock of the same
product at the 3 stores nearest ZIP 58103 (Fargo 2.1 miles, Moorhead
2.7, Grand Forks 73.5) read 12 units of that variant at Fargo and 3 at
Grand Forks. North Dakota has 4 Scheels stores. The reviews showed a 4.6
average from 1,530 reviews with Sizing, Value and Quality averages,
followed by 63 reviews and 9 buyer comments. "yet" suggested 5 searches
(yeti, yeti cooler, yeti rambler, yeti tumbler, yeti camino) and 4
products. Failed calls and refused inputs are not charged; a not-found
is charged.

### 229. Farm, home and outdoor -- Blain's Farm & Fleet search, categories, deals, products, store stock and stores

Blain's Farm & Fleet (farmandfleet.com, one US store), prices in USD
(`country` takes `us` only); its stores are in Wisconsin, Illinois,
Iowa and Michigan. Keyword search, category pages (`category`, by
`slug` such as `dog-food` or `chainsaws`, or by link) and the site's
Today's Deals page (`deals`, by its own Current Offers: `clearance`,
`on_sale`, `rewards_offer`, `special_offer`, `free_shipping`, one or a
list; all five by default) return 60 items a page (`page` 1 to 200) in
the site's six sorts (`best_match`, the page's own order, by default;
`best_sellers`, `highest_rated`, `name_asc`, `price_asc`,
`price_desc`), with the site's own filters and their counts in
`facets`. Send `filters` as a dict of `facets[].param` to one
`facets[].options[].value` or a list of values, plain text exactly as
returned (for example `{"brand": ["Royal Canin"]}`); several values of
one facet match any of them. A keyword the site sends to a category
page answers that page's items with the requested sort, page and
filters, and `redirected_to` names the page. Each item carries its
Blain number, maker's item number, UPC, the price as shown by Blain's
Farm & Fleet with the site's own `price_label` (such as "Today's Price"
or "Clearance"), promotion text and dates as shown, the site's own
flags and Blain's EXACT `online_units`. When the site hides a price on
the page ("See Price In Cart"), `price_hidden` is true,
`current_price` is null and `map_safe_price` is the price the page
does show. `product` by `blain_number` or link gives the item as its
page shows it: GTIN, specifications, key attributes, promotions,
Blain's EXACT `online_units` and `online_status`, `incoming_stock` as
the site lists it, every size or color as its own Blain number in
`variants`, the rating and review count, up to the 10 newest reviews
the page carries (no paging, no reviewer names) and `popularity`,
Blain's own figures exactly as the page shows them ("5+ in carts now",
"10+ purchased this week"; never sales figures). `store_stock` takes a
`store` number with a `blain_number` or link (one item) or a `query`
(a search's items, with `sort`, `page` and `filters`) and gives
Blain's EXACT units on hand at that store, the units offered for
pickup, the aisle, the site's not-carried flag, the nearest store with
stock and incoming stock, plus the store record with its published
phones and hours. `stores` lists every store, those in a `state`, or
the nearest to a `zip` (`max_stores`, 1 to 50, 10 by default; the
straight-line distance is computed by Scavio). Scavio computes no
saving and never totals the stock figures. Namespace `farmandfleet`, 6
endpoints: `search`, `category`, `deals`, `product`, `store_stock`,
`stores`. Credits: 2 per call, on every endpoint. All six keep the
client's own timeout. See the [Blain's Farm & Fleet API
page](https://scavio.dev/farmandfleet-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/farmandfleet-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ff = client.farmandfleet
found = ff.search("muck boots")["data"]
print(found["total"], found["total_pages"], [(f["param"], f["name"]) for f in found["facets"]])
for item in found["items"][:3]:
    print(item["blain_number"], item["name"], item["brand"], item["current_price"], item["online_units"], item["rating"], item["review_count"])
brand = ff.search("muck boots", filters={"brand": "The Original Muck Boot Company"}, sort="price_asc")["data"]
print(brand["filters"], brand["count"], [(i["name"], i["current_price"]) for i in brand["items"][:3]])
dog = ff.category("dog-food", sort="price_asc", page=2)["data"]
print(dog["total"], dog["total_pages"], dog["has_more"])
for item in dog["items"][:3]:
    print(item["name"], item["current_price"], item["price_hidden"], item["price_hidden_text"], item["map_safe_price"])
clearance = ff.deals("clearance", sort="price_asc")["data"]
print(clearance["offers"], clearance["total"], [(i["name"], i["current_price"], i["price_label"]) for i in clearance["items"][:3]])
boots = ff.product("725537")["data"]
print(boots["name"], boots["mfg_item_number"], boots["gtin13"], boots["current_price"], boots["price_label"], boots["online_units"], boots["online_status"])
print(boots["rating"], boots["review_count"], len(boots["reviews"]), boots["popularity"]["shown"], [(v["blain_number"], v["options"]) for v in boots["variants"][:3]])
stock = ff.store_stock("22", blain_number="725537")["data"]
item = stock["product"]
print(stock["store"]["name"], stock["store"]["hours"], item["store_units"], item["store_pickup_units"], item["aisle"], item["incoming_stock"])
wi = ff.stores(state="WI")["data"]
print(wi["count"], [(s["store_number"], s["name"], s["city"], s["phone"]) for s in wi["stores"][:3]])
```

Captured in December 2026: "muck boots" held 16 items with 11 filters,
led by The Original Muck Boot Company Men's Hi Chore Waterproof
Insulated Rubber Boots (Blain number 725527) at $129.99 with 72 units
online and a 4.3 rating from 492 reviews. The dog-food category sorted
by price, low to high, held 757 items over 13 pages; page 2 opened with
IAMS ProActive Health Adult Canned Dinner Wet Dog Food at $2.59 with
309 units online, and a Royal Canin puppy food on it read "See Price In
Cart" with $2.79 as the price the page shows. Today's Deals on
Clearance held 42 items, led by a 6 oz Palo Popcorn at $1.88 labeled
"Clearance". Blain number 725537 opened the Men's Mid Chore Waterproof
Insulated Rubber Boots (maker's item CHM-000A-6) at $124.99, labeled
"Today's Price", with 56 units online (In Stock), a 4.3 rating from 245
reviews with the 10 newest attached, "5+ in carts now" as the page
shows it, and 9 sizes, each its own Blain number. At store 22
(Madison, WI) the same boots read 2 units on hand, 2 offered for
pickup, in aisle B10. Wisconsin has 16 Blain's Farm & Fleet stores.
Failed calls and refused inputs are not charged; a not-found is
charged.

### 230. Fishing tackle -- TackleDirect search, products, product groups, reviews and suggestions

TackleDirect (tackledirect.com, one US store), prices in USD (`country`
takes `us` only). It is an online store: there are no store or store
stock endpoints. Keyword search returns 50 items a page (`page` 1 to
200; page 1 shows 49 items, its 50th slot being the site's own banner)
in the site's seven sorts (`relevance` by default, `most_popular`,
`highest_rated`, `best_selling`, `newest`, `price_asc`, `price_desc`),
with the site's own filters and their counts in `facets`. Send
`filters` as a dict of `facets[].param` to one `facets[].options[].value`
or a list of values, plain text exactly as returned (for example
`{"manufacturer": ["St. Croix"]}`); several values of one facet match
any of them. The range facets (`ss_price`, `pd_rating`,
`item_on_sale_percent`) take one `"low-high"` value with `*` for an
open end (`"10-24.99"`, `"1499-*"`) or `{"low": ..., "high": ...}`.
`query` is optional when `filters` are sent, which browses the whole
store by filters. There is no category endpoint. The items on sale
are a search filter, `{"nt_item_availability": "On Sale"}` (closeouts:
`"Closeout"`). Each item carries its SKU, brand, image, the price as
shown by TackleDirect (or `price_from` / `price_to` for a page of
several models), the MSRP as shown, the site's own `on_sale`,
`sale_percent_off`, `free_shipping` and `new` flags, and the site's
own stock code and words (`stock_code` / `stock_text`: 1 In-Stock, 2
Available, 3 Pre-Order). `product` by link or `sku` gives the item as
its page shows it: SKU, UPC, MPN, GTIN, the price with the site's own
label ("Now"), the Was price, the site's own "% Off" text, the MSRP,
`in_stock`, `purchasable`, availability, rating and count, the
Prop 65 text and the breadcrumbs. The site publishes no unit counts,
and `product` has no image field (use `items[].image` of search). A
page for several models answers `item_type` "group" with every price
null: send its link to `product_group`, which lists each model's SKU,
name, link, price, availability and image. `reviews` gives the rating,
review count, 1-5 breakdown, the share who recommend the item as the
site shows it, and the FIRST 10 reviews only (no paging): rating,
title, text, date, the Verified Buyer badge, pros and cons; reviews
are shared by a product family (`review_family`) and reviewer names
and locations are never returned. `suggestions` gives the site's own
search-box terms. Anonymous view only: members-only items are not
offered and member prices are never returned. Scavio computes no
saving. Namespace `tackledirect`, 5 endpoints: `search`, `product`,
`product_group`, `reviews`, `suggestions`. Credits: 1 per call, on
every endpoint. `product_group` is the slowest endpoint (20 to 60 s);
its request timeout is raised to at least 180s. The other four keep
the client's own timeout. See the [TackleDirect API
page](https://scavio.dev/tackledirect-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/tackledirect-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
td = client.tackledirect
found = td.search("gamakatsu octopus hook")["data"]
print(found["total"], found["total_pages"], [(f["param"], f["label"], f["type"]) for f in found["facets"]])
for item in found["items"][:3]:
    print(item["sku"], item["name"], item["price"], item["price_from"], item["price_to"], item["rating"], item["stock_text"])
cheap = td.search("gamakatsu octopus hook", filters={"ss_price": "*-10"}, sort="price_asc")["data"]
print(cheap["applied_filters"], cheap["count"], [(i["name"], i["price"], i["price_from"]) for i in cheap["items"][:3]])
on_sale = td.search(filters={"nt_item_availability": "On Sale", "manufacturer": "Gamakatsu"})["data"]
print(on_sale["total"], [(i["sku"], i["price"], i["msrp"], i["sale_percent_off"]) for i in on_sale["items"][:3]])
hooks = td.product(sku="OTI-5106-10")["data"]
print(hooks["name"], hooks["upc"], hooks["price"], hooks["price_label"], hooks["was_price"], hooks["percent_off_text"], hooks["in_stock"])
group = td.product_group("https://www.tackledirect.com/penn-ally-ii-boat-conventional-rods.html")["data"]
print(group["name"], group["count"], [(m["sku"], m["price"], m["availability"]) for m in group["children"][:3]])
said = td.reviews("https://www.tackledirect.com/seaguar-invisx-fluorocarbon-line.html")["data"]
print(said["rating"], said["review_count"], said["rating_breakdown"], said["recommend_percent_text"])
for review in said["reviews"][:3]:
    print(review["rating"], review["title"], review["date"], review["verified_buyer"], review["pros"], review["cons"])
print(td.suggestions("penn re")["data"]["suggestions"])
```

Captured in December 2026: "gamakatsu octopus hook" held 9 items with
14 filters, led by Gamakatsu Octopus Hooks at $1.99 to $64.99 over 70
models, rated 5, with the site's "Best Sellers" tag and Free Shipping.
SKU OTI-5106-10 opened the OTI Raptor Lure Hooks 10/0 - 3 Pack (UPC
810679012385) at $4.49, labeled "Now", with a Was price of $8.99 and
"50% Off" as shown by TackleDirect, in stock, rated 5 from 15 ratings.
The Penn Ally II Offshore Boat Conventional Rods page listed 11 models
from $179.95 (PEN-2227) to $489.95, two of them in stock. Seaguar
InvizX Fluorocarbon Fishing Line read 4.8 from 29 reviews, 25 of them
5 stars, with 97% recommending it, followed by the first 10 reviews.
"penn re" suggested 6 searches, led by "penn reel". Failed calls and
refused inputs are not charged; a not-found is charged.

### 231. Sportswear and sneakers -- adidas search, categories, deals, products, availability, reviews, stores and store stock

adidas (adidas.com, the US store), prices in USD (`country` takes `us`
only). Keyword search, category pages (`category`, by `path` such as
`women-running-shoes` or `samba`, or by link) and the site's own Sale
page (`deals`) return 48 items a page (`page` 1 to 100) in the site's
sorts (`relevance`, the site's own order, by default; `price_asc`,
`price_desc`, `newest`, `top_sellers`), with the site's own filters
and their counts in `facets`. Send `filters` as a dict of
`facets[].options[].param` to one `facets[].options[].value` or a list
of values, exactly as returned (for example `{"searchcolor": "white"}`
or `{"division": "shoes"}`); several values of one facet match any of
them. `search` also returns `search_term` and `search_pass`, the
keyword the site searched and its own match pass, as the site reports
them. Each item carries its article number (`product_id`), model
number (`model_id`), the price as shown by adidas (`price` the
standard price, `sale_price` the price today, `sale_percentage` the
site's own text), the site's badge, rating and rating count, its
colors and the sizes on offer. `product` by `article` (such as
`B75806`) or link gives the article as the site shows it: model
number, name, color, category, sport, materials, the current and
standard price as shown, `on_sale` and `outlet`, badges and promo
callouts as shown, `orderable`, the maximum order quantity, the
site's own launch flags (flash sale, waiting room, special launch),
every size with its SKU and GTIN in `variants`, the other colors,
images and highlights. `availability` by `article` or link gives each
size's status and adidas' own online units: EXACT below 15; at the
site's cap `online_units` is null, `online_units_text` is "15+" and
`online_units_capped` is true (at least 15, never a plain 15).
`reviews` by `model` (the model number) gives the newest or most
helpful reviews, 1 to 10 a call (`limit`) with `offset` paging and the
site's own `total`: rating, title, text, date, recommended, the
verified purchaser and incentivized flags and the helpful votes;
reviewer names and the site's review summary are never returned.
`stores` by `zip` or `latitude` / `longitude` gives up to 20 nearest
adidas stores with address, published phone, the site's own distance
in km, weekly hours and features. `store_stock` by `store_id` and one
size's `sku` gives adidas' own status and EXACT units of that size at
that store. Member, app-only and early-access prices are never
returned as a price; such flags appear as the site shows them. Scavio
computes no saving. Namespace `adidas`, 8 endpoints: `search`,
`category`, `deals`, `product`, `availability`, `reviews`, `stores`,
`store_stock`. Credits: 2 per call, on every endpoint. Every method
keeps the client's own timeout. See the [adidas API
page](https://scavio.dev/adidas-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/adidas-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ad = client.adidas
found = ad.search("running shorts")["data"]
print(found["search_term"], found["search_pass"], found["total"], found["total_pages"], [f["param"] for f in found["facets"]])
for item in found["items"][:3]:
    print(item["product_id"], item["model_id"], item["name"], item["price"], item["sale_price"], item["sale_percentage"], item["rating"], item["rating_count"])
white = ad.search("samba", filters={"searchcolor": "white"}, sort="price_asc")["data"]
print(white["applied_filters"], white["count"], [(i["name"], i["price"], i["sale_price"]) for i in white["items"][:3]])
running = ad.category("women-running-shoes")["data"]
print(running["title"], running["total"], running["total_pages"], running["has_more"])
sale = ad.deals(sort="price_asc")["data"]
print(sale["total"], [(i["name"], i["price"], i["sale_price"], i["sale_percentage"]) for i in sale["items"][:3]])
samba = ad.product("B75806")["data"]
print(samba["name"], samba["model_number"], samba["color"], samba["current_price"], samba["standard_price"], samba["on_sale"], samba["badges"], samba["max_order_quantity"])
print([(v["sku"], v["size"], v["gtin"]) for v in samba["variants"][:3]], len(samba["colors"]))
stock = ad.availability("B75806")["data"]
for size in stock["sizes"][:5]:
    print(size["sku"], size["size"], size["status"], size["online_units"], size["online_units_text"], size["online_units_capped"])
said = ad.reviews("SAMBAU2312", sort="newest", limit=10)["data"]
print(said["total"], said["has_more"], [(r["rating"], r["title"], r["date"], r["verified_purchaser"], r["incentivized"]) for r in said["reviews"][:3]])
near = ad.stores("90012")["data"]
print(near["count"], [(s["store_id"], s["name"], s["city"], s["phone"], s["distance_km"]) for s in near["stores"][:3]])
units = ad.store_stock("9990004026", "B75806_590")["data"]
print(units["status"], units["units"])
```

Captured in December 2026: "running shorts" was searched as "running
shorts" with an EXACT match pass and held 52 items over 2 pages with
12 filters, led by the ADI365 Running Iconic Shorts (article KQ8640,
model VT717) at a $35 standard price and an $18 sale price with
"45%" as shown by adidas, rated 4.7 from 357 ratings, in 12 colors.
The women-running-shoes category held 213 items over 5 pages. The Sale page sorted by price, low to high, held
5,453 items, led by Sock Holders for Soccer Shin Guards at $5, standard
price $7, "25%" as shown. Article B75806 opened the Samba OG Shoes
(model SAMBAU2312) in Cloud White / Core Black / gum at $100, not on
sale, with the badge "Best selling gift", a maximum order of 12, 28
sizes each with its SKU and GTIN, and 26 other colors. Its
availability read 14 sizes at "15+" online (capped), one size (M 11.5
/ W 12.5) with exactly 4 units online and 13 sizes not available. The
model's reviews read a total of 4,233, the 10 newest attached. ZIP
90012 found 13 adidas stores, nearest the adidas Store Glendale at
9.073 km, and at the adidas Outlet Store Commerce, Citadel Outlets
(store 9990004026) size M 7 / W 8 of the Samba OG (SKU B75806_590)
read "LOW_ON_STOCK" with exactly 2 units. Failed calls and refused
inputs are not charged; a not-found is charged.

### 232. Handbags and accessories -- Coach and Kate Spade Outlet search, categories, products, inventory, store stock, stores, reviews and suggestions

Coach (`brand` `coach`, the default: coach.com) and Kate Spade Outlet
(`brand` `katespadeoutlet`: katespadeoutlet.com, the outlet store), on
one namespace. Every method takes `brand`. Coach answers the US store
in USD on every endpoint, and Canada (`country` `ca`, CAD, `language`
`en` or `fr`) and Australia (`country` `au`, AUD) on `search`,
`product` and `inventory` only; `category`, `categories`,
`store_stock`, `stores`, `reviews` and `suggestions` are US only. Kate
Spade Outlet is US only. Keyword search returns the site's own page
size (16 items a page; `page` 1 to 100) in its sorts (`relevance`, the
site's own order, by default; `price_desc`, `price_asc`,
`top_rated`), with the site's own filters and their counts in
`facets`; on search the site's facet counts count colors while `total`
counts styles, so a filtered total can be below an option's count.
`category` by `path` (such as `women/handbags/shoulder-bags-hobos` or
`sale/view-all`; Kate Spade Outlet `deals/clearance` or
`deals/todays-deal`) or by link returns up to 48 items a page
(`page_size`) in the page's own sorts (Kate Spade Outlet also
`best_sellers`, `top_rated`, `almost_gone`, `newest`). Send `filters`
as a dict of `facets[].id` to one `facets[].options[].value` or a list
of values, exactly as returned (for example
`{"fabrication": "Smooth Leather"}` or `{"colorVal": "Black"}`);
several values of one facet match any of them, and a value sent as its
label is matched to the site's own. There is no price filter
(`price_range` is information only). `categories` gives the store's
navigation tree, every category once, with the `path` (and any
`filters`) to send to `category`. Each item carries its ids
(`product_id`, `style`, `vg_id`), the price as shown by Coach or by
Kate Spade Outlet (`price` the price today, `list_price` the
comparable price the site shows and `discount_percent` its own
percentage), the site's own online units, rating and review count, its
promotions as the site's own text, its flags (best seller, new
arrival, final sale, clearance) and its colors. When the site hides a
comparable price, `list_price` and `discount_percent` are null and
`comparable_price_hidden` is true. A member-only, early-access or
employee price is never returned as a price: every price field is null
and `member_flags` carries the site's own flags. A coupon shows only
inside the site's own promotion text, never as a price; Scavio
computes no saving. `product` by `id` (a color such as `CCX04-B4BAT`,
a style or a size's variant id) or link gives the product as its page
shows it: prices, promotions, the final sale, clearance and member
flags, rating and counts, the details list, every color with its
price, and every variant with its UPC. `inventory` by `vg_id` gives
the site's EXACT online units for that color, for every color of the
style and for every size of the color (null means no stock record).
`store_stock` by one variant's `product_id` and a US `zip` gives the
site's EXACT units at each store near it, 5 stores a page (`start`,
then `next_start`, or `page`), with the store's own status
(`IN_STOCK`, `LIMITED_INVENTORY`, `NOT_AVAILABLE`), address and
published phone. `stores` gives the store finder's stores within
`radius` miles (10, 20, 50, 100 or 250; default 100) of a US `zip`.
`reviews` by `upc` gives a style's reviews, up to 100 a call (`limit`)
with `offset` paging, newest, highest or lowest rating first, with the
rating histogram and the site's own review property histograms (such
as "Best Uses" and "Product Standouts"): headline, text, rating, date,
recommended, bottom line, the incentivized flag, properties, helpful
votes and the photo count; reviewer names, locations, ages and sizes
and the site's review summary are never returned. `suggestions` gives
the search box's products (with the price the box shows) and
categories. Namespace `coach`, 9 endpoints: `search`, `category`,
`categories`, `product`, `inventory`, `store_stock`, `stores`,
`reviews`, `suggestions`. Credits: 1 per call with `brand` `coach`
(the default), 2 per call with `brand` `katespadeoutlet`, on every
endpoint. Every method keeps the client's own timeout. See the [Coach
API
page](https://scavio.dev/coach-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/coach-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
co = client.coach
found = co.search("tabby")["data"]
print(found["total"], found["total_pages"], [f["id"] for f in found["facets"]])
for item in found["items"][:3]:
    print(item["vg_id"], item["product_id"], item["name"], item["price"], item["list_price"], item["discount_percent"], item["online_units"], item["rating"], item["review_count"])
leather = co.category("women/handbags/shoulder-bags-hobos", filters={"fabrication": "Smooth Leather"}, page_size=24)["data"]
print(leather["title"], leather["total"], leather["total_pages"], leather["applied_filters"], [(i["name"], i["price"], i["online_units"]) for i in leather["items"][:3]])
nav = co.categories()["data"]
print(nav["count"], [(c["id"], c["path"], c["filters"]) for c in nav["categories"][:5]])
bag = co.product("CCX04-B4BAT")["data"]
print(bag["name"], bag["color_name"], bag["price"], bag["online_units"], bag["upc"], bag["rating"], bag["review_count"])
print([(v["variant_id"], v["upc"], v["price"], v["availability"]) for v in bag["variants"][:3]], len(bag["colors"]))
units = co.inventory("CGT55-BRB")["data"]
print(units["online_units"], units["size_count"], [(s["variant_id"], s["size"], s["online_units"]) for s in units["sizes"][:3]])
near = co.store_stock("CCX04 B4BAT", "10001")["data"]
print(near["has_more"], near["next_start"], [(s["name"], s["city"], s["distance_miles"], s["status"], s["units"]) for s in near["stores"]])
finder = co.stores("10001", radius=20)["data"]
print(finder["count"], [(s["store_id"], s["name"], s["phone"]) for s in finder["stores"][:3]])
said = co.reviews("198685389098", sort="newest", limit=20)["data"]
print(said["total"], said["rating_histogram"], [h["key"] for h in said["histograms"]])
for r in said["reviews"][:3]:
    print(r["rating"], r["headline"], r["date"], r["recommended"], r["incentivized"], r["properties"])
typed = co.suggestions("wallet")["data"]
print([(p["product_id"], p["name"], p["price"]) for p in typed["products"]])
# Kate Spade Outlet: the same methods with brand="katespadeoutlet" (2 credits per call).
kso = co.search("crossbody", brand="katespadeoutlet", sort="price_asc")["data"]
print(kso["store"], kso["total"], [(i["vg_id"], i["name"], i["price"], i["list_price"], i["discount_percent"], i["promotions"]) for i in kso["items"][:3]])
mini = co.product("KP075-001", brand="katespadeoutlet")["data"]
print(mini["name"], mini["price"], mini["online_units"], mini["promotions"])
```

Captured in December 2026: "tabby" held 54 styles over 4 pages with 8
filters, led by the Tabby Shoulder Bag 26 in Brass/Ballet Pink
(CCX04-B4BAT) at $475 as shown by Coach, no comparable price shown,
rated 4.8 from 158 reviews, with 3,240 units online. The
women/handbags/shoulder-bags-hobos category filtered to Smooth
Leather, 24 a page, held 53 items over 3 pages, led by the Chelsea
Shoulder Bag 30 at $325. The
store's navigation listed 297 categories. CCX04-B4BAT opened at $475
with 3,239 units online, UPC 198685389098, rated 4.8 from 218 reviews,
8 colors and 8 variants. The inventory of CGT55-BRB read 1,073 units
online over 12 sizes, size 7 D with 44. Near ZIP 10001, CCX04 B4BAT
read IN_STOCK at the five nearest stores, from 6 units at Hudson Yards
(0.37 miles) to 12 at Soho, with more stores after `next_start` 5; the
store finder listed 17 stores within 20 miles. The style's reviews
read a total of 218, 198 of them five stars, with "Would you recommend
it to a friend?" at 180 yes and 14 no. "wallet" suggested 3 products,
led by the Restored L-Zip Card Case at $95. On Kate Spade Outlet,
"crossbody" by price, low to high, held 275 styles over 18 pages, led
by the Juliette Mini Crossbody Bag (KP075-001) at $59 with a $279
comparable price and `discount_percent` 79, as shown by Kate Spade
Outlet, with the promotion text "$25 OFF $150+". Failed calls
and refused inputs are not charged; a not-found is charged.

### 233. Footwear -- Crocs search, categories and products

Crocs (crocs.com and its country storefronts). `country` picks the
store: `us` (the default: crocs.com, USD), `ca` (crocs.ca, CAD;
`language` `en` or `fr`), `gb` (GBP), `de`, `fr`, `nl`, `fi` and `eu`
(crocs.eu, the pan-European store in English) in EUR, `jp` (JPY), `kr`
(KRW), `au` (AUD) and `sg` (SGD). `search` and `product` answer on
every store, each in its own currency and language (facet and badge
text in the local language; many product and color names on the
European stores stay in English, as the site shows them); `category`
is US only. Keyword search returns 24 items a page (`page` 1 to 42:
the site stops at 42 pages) in the site's sorts (`recommended`, the
site's own order, by default; `price_asc`, `price_desc`, `newest`,
`best_sellers`, `top_rated`), with the site's own filters and their
counts in `facets` and `price_min` / `price_max` in the store's
currency. Send `filters` as a dict of `facets[].id` (`lifestyle`,
`size`, `color`, `jibbitable`, `jibbitz`) to one
`facets[].options[].value` or a list of values, exactly as returned
(for example `{"color": ["black", "white"]}` or `{"size": "W8"}`);
several values of one facet match any of them. The site marks its
facet counts as approximate (`facet_counts_exact` false), and a sorted,
filtered page can hold fewer items than its own total, as on the site.
`category` by `path` (such as `women/footwear`, `footwear/clogs`,
`sale` or `jibbitz-deal`) or by link adds the title and breadcrumbs.
Each item carries its `product_id`, name, the price fields as shown by
Crocs (`sale_price_low` / `sale_price_high`, `regular_price` and the
site's own `discount_percent`), the listing's rating summary, badges
and its colors. `product` by `id` (a product such as `10001`, a color
such as `10001-001` or one size such as `10001-001-M4W6`) or link, with
an optional `color`, gives every color and size: each variant's UPC,
`price`, `list_price`, Crocs' own EXACT `online_units`, the orderable
flag, the back-in-stock alert flag and any coming-soon date, plus the
colors with their hex, the sizes, the rating and rating count (the site
has no review text) and badges. A Jibbitz charm (a simple product)
carries no unit count, only orderable. The site's own unit figures are
the same across the `gb`, `de`, `fr`, `nl`, `fi` and `eu` stores.
Scavio computes no saving. No store locator, store stock, review text,
suggestions or gender filter are offered. Namespace `crocs`, 3
endpoints: `search`, `category`, `product`. Credits: 1 per call on
every endpoint and store. Every method keeps the client's own timeout.
See the [Crocs API
page](https://scavio.dev/crocs-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/crocs-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
cr = client.crocs
found = cr.search("clog")["data"]
print(found["total"], found["total_pages"], found["facet_counts_exact"], [f["id"] for f in found["facets"]])
for item in found["items"][:3]:
    print(item["product_id"], item["name"], item["sale_price_low"], item["regular_price"], item["discount_percent"], item["rating_percent"], item["rating_count"])
flips = cr.category("women/footwear", filters={"lifestyle": "Flip Flops"})["data"]
print(flips["title"], flips["total"], [b["name"] for b in flips["breadcrumbs"]], [(i["name"], i["sale_price_low"], i["regular_price"]) for i in flips["items"][:3]])
clog = cr.product("10001")["data"]
print(clog["name"], clog["price"], clog["list_price"], clog["rating"], clog["rating_count"], clog["color_count"], clog["size_count"], clog["variant_count"])
black = cr.product("10001", color="001")["data"]
print([(v["variant_id"], v["upc"], v["price"], v["online_units"], v["orderable"]) for v in black["variants"][:3]])
# Germany: the same methods with country="de" (EUR, German).
de = cr.search("hausschuhe", country="de")["data"]
print(de["currency"], de["total"], [(i["product_id"], i["name"], i["sale_price_low"]) for i in de["items"][:3]])
slipper = cr.product("209386", country="de")["data"]
print(slipper["name"], slipper["price"], slipper["list_price"], slipper["badges"])
```

Captured in December 2026: "clog" on crocs.com held 393 styles over 17
pages with 5 filters (facet counts marked approximate), led by the
Classic Clog (10001) at $30 with a $49.99 regular price as shown by
Crocs, rated 90% from 28,392 ratings. The women/footwear category
filtered to Flip Flops held 7 items, led by the Miami Square Flatform
Flip at $29.99 with a $39.99 regular price. The Classic Clog opened at
$30 with a $49.99 list price, rated 4.5 from 28,392 ratings, in 24
colors and 16 sizes over 315 variants; in Black (001), size M4W6
(variant 10001-001-M4W6) read 9,335 units online at $49.99. On crocs.de, "hausschuhe" held 25 styles over 2 pages, led by
the Classic Cozzzy Slipper (209386) at 44.99 EUR, which opened at 44.99
EUR with a 49.99 EUR list price and the badge "Neue Farben". Failed
calls and refused inputs are not charged; a not-found is charged.

### 234. Running shoes -- On search, categories, products and stores

On (on.com, the On running brand's own store). `product` answers on
seven stores, each in its own currency and language: `us` (the
default, USD), `de` (EUR, German), `jp` (JPY, Japanese), `gb` (GBP),
`ca` (CAD, Canada in French), `kr` (KRW, Korean) and `au` (AUD); color
and style names stay in English in every market, as the site shows
them. `search`, `category` and `stores` are US only (`country` `us`).
On has no search results page: `search` returns what the search box
in the site's navigation shows for the words typed, its top 6
products, the site's total count of matching styles and up to 8
suggested searches, with no paging, sort or filters; for a full
listing use `category`. `category` by `path` (such as `shoes`,
`apparel`, `trail-running` or `shoes/cloudmonster`), by link, or with
neither for the whole shop, in the site's four sorts (`featured`, the
site's own order, by default; `price_asc`, `price_desc`, `newest`),
55 items a page (`page` 1 to 18; the site loads further pages below
the first, so a deeper page takes longer). Its own filter boxes come
back in `facets` with a value and a label each and no counts (the page
shows none); send `filters` as a dict of `facets[].id` to ONE
`facets[].options[].value`, exactly as returned (for example
`{"terrain": "all_terrain"}` or `{"colorCodes": "black"}`). Each item
carries its `product_id`, `style_id`, name, color, gender, the price
fields as shown by On (`price`, `was_price` where the site shows a
discount and its own `discount_percent`), the `members_only` flag and
its colors with their `product_path`. `product` by `path` (an item's
`product_path`) or link gives one color: `price`, `was_price` and
`discount_percent` as shown, the site's flags (`members_only`,
`early_access`, `app_only`, `retail_only`, `coming_soon`,
`last_season`, `subscription`), facts, scales, materials,
technologies, every color with its price and availability, and every
size with its EAN and On's own EXACT `online_units`. A members-only
item keeps only the price the site shows for members; an early-access
or app-only item returns no price. `stores` lists On's own stores (not
other retailers that sell On) with region, city, name, store page,
address, opening hours and map link, narrowed by `region`, `city` or
`query`; no phone numbers are listed. Reviews and store stock are not
offered. Scavio computes no saving. Namespace `onrunning`, 4
endpoints: `search`, `category`, `product`, `stores`. Credits: 1 per
call on every endpoint and market. `search` and `category` usually take
15 to 80 seconds, so the request timeout is raised to at least 180s on
those two; `product` and `stores` keep the client's own timeout. See
the [On API
page](https://scavio.dev/onrunning-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/onrunning-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
on = client.onrunning
found = on.search("cloudsurfer")["data"]
print(found["total"], found["count"], found["suggestions"][:3])
for item in found["items"][:3]:
    print(item["product_id"], item["name"], item["color"], item["price"], item["was_price"], item["discount_percent"])
trail = on.category("shoes", sort="price_desc", filters={"terrain": "all_terrain"})["data"]
print(trail["total"], trail["page_size"], [f["id"] for f in trail["facets"]][:5])
print([(i["name"], i["color"], i["price"]) for i in trail["items"][:3]])
shoe = on.product("/products/cloudmonster-3-hyper-ls-u-3ug1001/unisex/white-cherrywood-shoes-3UG10016459")["data"]
print(shoe["name"], shoe["color"], shoe["price"], shoe["label"], shoe["color_count"], shoe["size_count"])
print([(v["size"], v["ean"], v["price"], v["online_units"]) for v in shoe["variants"][:3]])
print([(s["title"], s["value"], s["max"]) for s in shoe["scales"]])
# Germany: the same method with country="de" (EUR, German).
de = on.product("/products/cloud-6-m-3mf1007/mens/navy-black-shoes-3MF10070516", country="de")["data"]
print(de["currency"], de["name"], de["color"], de["price"], [(v["size"], v["online_units"]) for v in de["variants"][:3]])
stores = on.stores(region="North America")["data"]
print(stores["total"], stores["count"], [(s["city"], s["name"], s["hours"]) for s in stores["stores"][:2]])
```

Captured in December 2026: "cloudsurfer" in the search box of on.com
showed the site's count of 21 matching styles and its top 6 products,
led by the women's Cloudsurfer Next (3WE30051200) in White | White at
$95 with a $150 was price and the site's own 35% discount, plus 8
suggested searches such as "cloudsurfer next" and "cloudsurfer trail".
The shoes listing filtered to all-terrain and sorted by price, high to
low, held 22 styles on one page of 55 with 20 filter boxes, led by the
women's Cloudultra Pro at $260. The LightSpray Cloudmonster 3 Hyper
(3UG10016459) in White | Cherrywood opened at $280 with the label
limited_edition, in 6 colors and 21 sizes; size W5.5 / M4 (EAN
7619503167061) read 5 units online, and its scales read Cushioning 5
of 5. On on.com/de-de, the men's Cloud 6 in Navy | Black read 160 EUR
in 15 sizes, size 40 with 31 units online. The stores page listed 60
On stores, 21 of them in North America, starting with Austin South
Congress. Failed calls and refused inputs are not charged; a not-found
is charged.

### 235. Sportswear -- Under Armour search, products, reviews, stores and store

Under Armour (underarmour.com, the brand's own store). `search` and
`product` answer on two stores, each in its own currency and language:
`us` (the default, USD) and `de` (Germany: underarmour.de, EUR, in
German); `reviews`, `stores` and `store` are US only (`country` `us`).
`search` returns the site's search results for the words typed, 24
items a page (`page` 1 to 100), with the site's total and its own
refinement boxes with their counts in `facets`. On the US store it
takes the site's two sorts (`now_trending`, the site's own order, by
default; `price_low_high`) and `filters` as a dict of `facets[].id` to
ONE `facets[].values[].value`, exactly as returned, up to 3 filters
(for example `{"icons": "Keeps You Warm"}` or `{"gender": "Womens"}`);
price and rating boxes are listed in `reference_facets` for reference
only. The German store has no sorts or filters: it returns its own
default order, and its refinement boxes are listed for reference.
Category pages are not available: the site's refinements (`gender`,
`subsilhouette`, ...) stand in for them. Each item carries its
`style_id`, name, `sub_header`, `product_path`, the price range as
shown by Under Armour (`price_min` / `price_max` and the list price
range), the site's promotion callouts with their end dates as written,
the `members_only` flag and its colors with their own prices. `search`
usually takes 12 to 75 seconds, up to about 135, and sometimes fails at
the source: such a call is an unbilled 502, and trying again later
usually works. `product` by `path` (an item's `product_path`) or link
gives one style with every color and every SKU: price and list price
per SKU as shown, promotions, UPC, sizes, lengths, colors, features,
specs, care, icons, the rating, and Under Armour's own EXACT
`online_units` per SKU (`purchase_limit` is the site's per-order
limit, not a unit count); `color` narrows the variants to one color
code. Items or colors sold to signed-in members only, and SKUs the site
marks exclusive, carry no price. `reviews` gives a product's rating
average, total, distribution, recommendation counts, secondary rating
averages, question and answer counts and its FIRST 10 reviews (title,
text, rating, date, recommended, badges, secondary ratings, helpful
votes, `photo_count`, brand responses); later pages are not available,
and reviewer names and locations are never returned. `stores` gives the
store directory (countries and their regions) or, with `region` (such
as `US/TX`), that region's stores with their `store_id`; `store` gives
one store by `store_id` or link: address, the store's published phone,
weekly and special hours as written, coordinates, store type and the
in-store pickup flag. Store stock is not available. Scavio computes no
saving. Namespace `underarmour`, 5 endpoints: `search`, `product`,
`reviews`, `stores`, `store`. Credits: 1 per call on every endpoint and
market. The request timeout is raised to at least 180s on `search`;
`product`, `reviews`, `stores` and `store` keep the client's own
timeout. See the [Under Armour API
page](https://scavio.dev/underarmour-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/underarmour-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
ua = client.underarmour
found = ua.search("hoodie", filters={"icons": "Keeps You Warm"})["data"]
print(found["total"], found["total_pages"], [f["id"] for f in found["facets"]][:5])
for item in found["items"][:3]:
    print(item["style_id"], item["name"], item["sub_header"], item["price_min"], item["list_price_min"])
style = ua.product("/p/ua_rival_fleece_mens_hoodie/1379861.html")["data"]
print(style["name"], style["sub_header"], style["rating"], style["color_count"], style["sku_count"])
print([(v["sku"], v["upc"], v["price"], v["list_price"], v["online_units"]) for v in style["variants"][:3]])
# Germany: the same method with country="de" (EUR, German).
de = ua.product("/p/ua-icon-fleece/6013544.html", country="de")["data"]
print(de["currency"], de["name"], de["sub_header"], [(v["size"], v["price"], v["online_units"]) for v in de["variants"][:3]])
reviews = ua.reviews("/p/ua_rival_fleece_mens_hoodie/1379861.html")["data"]
print(reviews["average"], reviews["total"], reviews["distribution"], reviews["question_count"])
print([(r["rating"], r["title"], r["submitted_at"]) for r in reviews["reviews"][:3]])
texas = ua.stores(region="US/TX")["data"]
print(texas["title"], texas["count"], [(s["store_id"], s["name"]) for s in texas["stores"][:2]])
store = ua.store("UABH-10300LPPS2")["data"]
print(store["name"], store["store_type"], store["address"]["city"], store["in_store_pickup"], store["hours"][:2])
```

Captured in December 2026: "hoodie" on underarmour.com, filtered to
the site's "Keeps You Warm" refinement, held 267 styles on 12 pages of
24 with 13 refinement boxes, led by the UA Rival Fleece Men's Hoodie
(1379861) at $22.78 with a $60 list price and the site's "UA Holiday
Countdown Sale" callout ending 12/14. Its product page listed 9 colors
and 59 SKUs with a 4.8 rating from 1,730 reviews; SKU 1379861-390-SM
(UPC 196884206482) read 399 units online at $22.78. Its reviews read
an average of 4.83 from 1,730, 1,527 of them five stars, with 19
questions and 22 answers. On underarmour.de, the UA Icon Fleece
("Hoodie für Damen", 6013544) came in 5 colors and 30 SKUs, size XS in
color 009 at 65 EUR with 33 units online. The Texas region listed 14
stores, and the Under Armour Brand House - Columbia (UABH-10300LPPS2,
Columbia, MD) showed in-store pickup with its weekly and special hours.
Failed calls and refused inputs are not charged; a not-found is
charged.

### 236. Outdoor and drinkware -- YETI search, categories, products, variants, suggestions, reviews and stores

YETI (yeti.com and yeti.ca, the brand's own store). `search`,
`category`, `product`, `variant` and `suggestions` answer on two
stores, each in its own currency and language: `country` `us` (the
default: yeti.com, USD) with `language` `en` (the default) or `es`, and
`ca` (yeti.ca, CAD) with `language` `en` or `fr`. `reviews` and
`stores` are US only. YETI's other country storefronts are not offered.
`search` returns the site's search results for the words typed and
`category` one category page by `path` (such as `/bags/backpacks`, as
breadcrumbs link it; a `/es` or `/fr` prefix sets the language) or
link: 32 items a page (`page` 1 to 60), the site's total, its own
filters with their counts in `facets` and its 5 sorts (`best_matches`,
`price_asc`, `price_desc`, `best_selling`, `newest`; omit `sort` for
the site's own order). `filters` is a dict of `facets[].id` to one
`facets[].options[].value` or a list of them, exactly as returned, up
to 6 (for example `{"productType": "Gift Sets"}`); a price band goes in
`min_price` / `max_price`. A filter value the site does not have
answers an empty list. Each item carries its `pid`, name, `subline`,
the price and list price as shown by YETI, a price the site writes as
text (such as "Starting at") as written, the site's badges and
promotion callouts and its color swatches. `product` by `pid` or link
gives the variant shown with its price, list price and UPC (null on
yeti.ca), the site's badges and promotions, breadcrumbs, features and
every color and size it comes in with the site's selectable flag and
note. `variant` gives one color and size, by `variant_id` or by
`master_id` with `color` and / or `size` as `product` options list
them: price, list price, UPC, the site's own stock status and message
(such as "In Stock", "Out of Stock" or "Custom Only"), notify-me and
the order quantity limits. YETI shows no unit counts. An item sold to
signed-in members only carries no price. `suggestions` gives the
search box's related searches, the result count it shows and its top
products (no prices). `reviews` (by `pid` or link) gives the site's
own totals (total ratings, listed reviews, average, distribution,
recommendation counts) and the NEWEST 8 reviews only; older reviews
are not available, each review names the item it was written for, and
reviewer names and locations are never returned. `stores` lists YETI's
own stores or, with `store_id`, gives one store's address, published
phone, weekly hours as written, parking note and coordinates; dealer
stock is not available. Scavio computes no saving. Namespace `yeti`, 7
endpoints: `search`, `category`, `product`, `variant`, `suggestions`,
`reviews`, `stores`. Credits: 1 per call on every endpoint and market.
`search` and `category` usually take 2 to 25 seconds, up to about 95;
`reviews` usually takes 20 to 75 seconds, up to about 180. The request
timeout is raised to at least 180s on `search`, `category` and
`reviews`; `product`, `variant`, `suggestions` and `stores` keep the
client's own timeout. See the [YETI API
page](https://scavio.dev/yeti-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
and the
[docs](https://scavio.dev/docs/yeti-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

```python
from scavio import ScavioClient

client = ScavioClient()
yeti = client.yeti
found = yeti.search("tumbler", sort="price_asc", filters={"productType": "Gift Sets"})["data"]
print(found["total"], found["has_more"], [f["id"] for f in found["facets"]][:5])
for item in found["items"][:3]:
    print(item["pid"], item["name"], item["subline"], item["price"], item["list_price"])
packs = yeti.category("/bags/backpacks")["data"]
print(packs["total"], [(i["name"], i["price"], i["list_price"]) for i in packs["items"][:3]])
tumbler = yeti.product("21071503813")["data"]
print(tumbler["name"], tumbler["upc"], tumbler["price"], tumbler["list_price"], tumbler["badges"])
print([(o["attribute"], len(o["values"])) for o in tumbler["options"]], tumbler["combination_count"])
black = yeti.variant(master_id="rambler", color="black", size="30-oz")["data"]
print(black["variant_id"], black["upc"], black["price"], black["availability_messages"], black["notify_me"])
# Canada in French: the same method with country="ca", language="fr" (CAD).
bottle = yeti.product("70000005735", country="ca", language="fr")["data"]
print(bottle["currency"], bottle["name"], bottle["price"], bottle["upc"])
hints = yeti.suggestions("rambler")["data"]
print(hints["terms"], hints["result_count"], [p["name"] for p in hints["products"]])
reviews = yeti.reviews("21071503813")["data"]
print(reviews["total_reviews"], reviews["listed_reviews"], reviews["average_rating"], reviews["rating_distribution"])
print([(r["rating"], r["submitted_at"], r["product_reviewed"]) for r in reviews["reviews"][:3]])
stores = yeti.stores()["data"]
print(stores["count"], [(s["store_id"], s["name"], s["group"]) for s in stores["stores"][:2]])
houston = yeti.stores("houston-store")["data"]
print(houston["name"], houston["address"]["city"], houston["phone"], houston["hours"][:2])
```

Captured in December 2026: "tumbler" on yeti.com, filtered to the
site's "Gift Sets" product type and sorted by price, held 2 items with
9 filter boxes: the Rambler 2-Pack 16 oz Stackable Cups at $65 and the
20 oz pair at $75. The /bags/backpacks category listed 23 items, led by
the Crossroads 27L Carry On Backpack at $184 with a $230 list price.
The Rambler 30 oz Tumbler (21071503813, UPC 888830371053) read $30
with a $40 list price and the site's "25% Off" badge, in 14 colors
and 3 sizes (29 combinations). Its black 30 oz variant (21071503808,
UPC 888830371008) read "Out of Stock" with notify-me on and an order
limit of 99. On yeti.ca in French, the Rambler Bouteille D'Eau 769 ML
(70000005735) read 50 CAD with no UPC. The search box suggested 2
related searches and 4 products for "rambler", out of 920 results.
The tumbler's reviews read 15,781 total ratings, 8,597 listed reviews
and an average of 4.73, 13,729 of them five stars. YETI listed 28
stores (27 in the US and Calgary), and YETI Houston gave its
Westheimer Road address, phone and weekly hours. Failed calls and
refused inputs are not charged; a not-found is charged.

## Error Handling

```python
from scavio import (
    ScavioClient,
    InvalidAPIKeyError,
    RateLimitError,
    InsufficientCreditsError,
    NotFoundError,
    BadRequestError,
    ScavioConnectionError,
    ScavioTimeoutError,
    ScavioAPIError,
    ScavioError,
)

client = ScavioClient(api_key="sk_...")

try:
    results = client.search("query")
except InvalidAPIKeyError:
    print("Check your API key")
except RateLimitError:
    print("Too many requests - upgrade your plan")
except InsufficientCreditsError:
    print("Out of credits - purchase more at dashboard.scavio.dev")
except ScavioAPIError as e:
    # Any other non-2xx response; inspect the details:
    print(e.status_code, e.response_body)
```

All exceptions inherit from `ScavioError`. HTTP errors (`BadRequestError` 400,
`InvalidAPIKeyError` 401, `InsufficientCreditsError` 402, `NotFoundError` 404,
`RateLimitError` 429, `ScavioAPIError` for anything else) carry `.status_code`
and `.response_body`. Network failures raise `ScavioConnectionError` /
`ScavioTimeoutError` after retries are exhausted.

## Configuration

```python
client = ScavioClient(
    api_key="sk_...",
    base_url="https://api.scavio.dev",  # custom base URL
    timeout=30.0,                        # request timeout in seconds
    max_requests_per_second=1,           # client-side rate limit (1-50)
    max_retries=2,                       # retries on 429/5xx/network (0 disables)
)
```

### Async client

The async client mirrors the sync one method-for-method. It keeps a single
pooled `httpx.AsyncClient` alive for its lifetime; close it with
`await client.aclose()` or use the async context manager.

```python
import asyncio
from scavio import AsyncScavioClient

async def main():
    async with AsyncScavioClient(api_key="sk_...") as client:
        return await client.google.search("openai", gl="us")

asyncio.run(main())
```

## Integrations

Scavio works with popular AI/LLM frameworks:

- [LangChain](https://github.com/scavio-ai/langchain-scavio) -- `pip install langchain-scavio`
- [MCP Server](https://www.npmjs.com/package/@scavio/mcp-server) -- for Claude, Cursor, and other MCP clients
- [n8n](https://www.npmjs.com/package/n8n-nodes-scavio) -- no-code workflow automation

## API Reference

| Service | Endpoints | Credits |
|---------|-----------|---------|
| Google | `search`, `custom_search`, `ai_mode`, `maps_search`, `maps_place`, `maps_reviews`, `shopping`, `shopping_product`, `shopping_stores`, `flights`, `hotels`, `hotels_detail`, `news`, `trends`, `trending` | 1 each |
| Amazon | `search`, `product`, `offers`, `options` | 1 each (`options` free) |
| Walmart | `search`, `product`, `stores`, `reviews`, `category`, `offers`, `seller`, `seller_products` | 1, except `search`/`category` on `domain="com.mx"` and store-targeted `search`/`product` (`delivery_zip` + `store_id`), which cost 2 |
| YouTube | `search`, `shorts`, `suggestions`, `video`, `metadata` (deprecated alias of `video`), `comments`, `comment_replies`, `transcript`, `related`, `channel_search`, `channel`, `channel_videos`, `channel_shorts`, `channel_community`, `channel_resolve`, `streams`, `community_post`, `community_post_comments` | `search`/`shorts` 2, `transcript` 5, `streams` 3, rest 1 each |
| Reddit | `search`, `search_suggestions`, `post`, `post_comments`, `comment_replies`, `subreddit`, `subreddit_posts`, `user`, `user_posts`, `user_comments`, `popular`, `trending`, `search_comments`, `search_subreddits` | 1 each |
| X | `search`, `tweet`, `tweet_comments`, `tweet_retweeters`, `user`, `user_tweets`, `user_replies`, `user_media`, `user_followers`, `user_followings`, `trending`, `search_communities`, `community`, `community_tweets` | 1 each |
| TikTok | `profile`, `user_posts`, `video`, `video_transcript`, `video_comments`, `comment_replies`, `search_videos`, `search_users`, `hashtag`, `hashtag_videos`, `user_followers`, `user_followings`, `trending_searches`, `trending_videos`, `search_suggestions`, `music`, `music_videos`, `search_music`, `music_chart`, `user_similar`, `user_playlists`, `playlist_videos`, `user_live`, `user_region` | 1 each |
| TikTok Shop | `search`, `search_suggestions`, `product`, `product_reviews`, `categories`, `category_products`, `shop_products`, `resolve` | 1 each |
| Instagram | `profile`, `user_posts`, `user_reels`, `user_tagged`, `user_stories`, `post`, `post_comments`, `comment_replies`, `search_users`, `search_hashtags`, `user_followers`, `user_followings`, `user_highlights`, `highlight_stories`, `search_reels`, `search_music`, `music_posts`, `search_locations`, `user_similar`, `post_likers` | Typically `profile`/`user_reels`/`user_tagged`/`music_posts` 1 (`user_reels`/`user_tagged` 2 the first time a username is looked up), every other method 2; `search_users`/`search_hashtags` with a `cursor` 8. Any call can cost up to 10 when it needs extra work; `credits_used` is the exact charge |
| LinkedIn | `person`, `person_about`, `person_posts`, `person_contact`, `company`, `company_posts`, `company_people`, `company_jobs`, `search_people`, `search_jobs`, `search_posts`, `job`, `post`, `post_comments` | `job` 30, `person_posts`/`company_posts`/`search_jobs`/`post_comments` 10 each, `person`/`person_about`/`company`/`post` 1 each; the five retired endpoints (`person_contact`, `company_people`, `company_jobs`, `search_people`, `search_posts`) return 410 and are never billed |
| Threads | `profile`, `user_posts`, `user_replies`, `post`, `post_comments`, `search_users` | 2, but `profile`/`user_posts`/`user_replies` cost 4 when addressed by `username` instead of `user_id` |
| Kuaishou | `profile`, `user_posts`, `user_live`, `user_resolve`, `video`, `video_comments`, `comment_replies`, `videos_batch`, `search`, `search_videos`, `search_users`, `search_live`, `tag_feed`, `trending` | priced per endpoint: `videos_batch` 40, `profile` and the four `search*` 10 each, `video` 2, the rest 1 |
| eBay | `search` (live or sold listings), `product`, `seller` | 1 each |
| Target | `search`, `category`, `product`, `reviews`, `availability` | 1 each |
| Home Depot | `search`, `product`, `reviews`, `stores`, `availability` (`country="ca"` for Home Depot Canada), `shipping` (US only); Canada only: `category`, `categories`, `stock`, `store`, `suggestions` | 2 each in the US, `shipping` 4; 1 each for Canada |
| Zillow | `search`, `property`, `agent_reviews` | 1 each |
| Redfin | `search`, `property`, `market` | 1 each |
| Realtor.com | `search`, `property`, `locations`, `market`, `agents`, `agent` | 1 each |
| Rightmove | `locations` (start here), `search`, `property`, `sold`, `sold_property`, `agents`, `agent` | 1 each |
| Rent.com (`rentcom`) | `search`, `listing`, `building`, `rent_trends`, `suggestions`, `cities`; US; `site` rent (default) or apartmentguide; `search` takes `city` and `state` or `zip` | 1 each |
| Trulia (`trulia`) | `neighborhood`, `search`, `property`, `school`, `suggestions`; US; `language` en or es (rental search, buildings, neighborhoods); `property` takes `zpid`, `building_id` or `url` | 1 each |
| StreetEasy (`streeteasy`) | `search`, `listing`, `building`, `buildings`, `market`; NYC and North NJ; `mode` sale, rent or sold; `listing` by `url`, or `id` with `listing_type`; `market` NYC only | 1 each |
| RentCafe (`rentcafe`) | `search`, `property`, `floorplan_units`, `reviews`, `suggestions`, `rent_trends`; `market` us or ca, `language` en or fr; one of beds, rent specials, short-term, furnished, utilities included or an amenity per search | 1 each |
| Movoto (`movoto`) | `search`, `property`, `market_trends`, `suggestions`, `school`; US; `search` by `city` and `state`, `zip`, `county`, `neighborhood` or `school_id`; `status` for_sale, sold or rentals; `property` and `school` by `url` or `path` | 1 each |
| HotPads (`hotpads`) | `search`, `listing`, `price_history`, `fees`, `suggestions`; US; `search` takes an `area` (a `suggestions` id or a place such as Austin, TX); `price_history` and `fees` take the listing's `listing_alias` | 1 each |
| Apartment List (`apartmentlist`) | `suggestions`, `search`, `listing`, `rent_report`, `market_summary`, `review_summaries`; US; `search` and `market_summary` take `location`, `city` and `state` or `zip`; `rent_report` and `review_summaries` a city | 1 each |
| Compass (`compass`) | `search`, `listing`, `suggestions`; US; `search` takes an `area` slug and `mode` for_sale, for_rent or sold; `listing` by `url` or `id` | 2 each |
| AffordableHousing.com (`affordablehousing`) | `search`, `listing`, `suggestions`, `waiting_lists`, `housing_authority`, `housing_authorities`; US; `search` and `housing_authorities` take a `state`; `housing_authority` by `url`, or `id` with `state` | `search` and `suggestions` 2; the rest 1 |
| Lennar (`lennar`) | `search`, `community`, `plan`, `home`, `master_planned`, `markets`, `market`, `suggestions`, `resolve`, `promotions`, `payment`; US; `search` by `market`, `state`, `city`, `text`, a point or `bounds`; `payment` takes a homesite and its community, a down payment and an interest rate | 1 each |
| Extra Space Storage (`extraspace`) | `search`, `facility`, `reviews`, `city_prices`, `locations`; US; `search` by `term` (ZIP, city or place) or a point; `facility` and `reviews` by `store_id` or `url` | 1 each |
| Public Storage (`publicstorage`) | `search`, `facility`, `reviews`; `market` us or ca, `language` en or fr; `search` by `location` or `slug`; `reviews` US facilities | 1 each |
| U-Haul (`uhaul`) | `truck_quote`, `locations`, `location`, `storage_search`, `storage_facility`, `reviews`, `suggestions`, `supplies`; US and Canada, `language` en, es or fr; `truck_quote` takes `pickup`, `date` and an optional `dropoff` (never a reservation); `location`, `storage_facility` and `reviews` by id or `url`; `supplies` by `category` or `url`, `country` us or ca | 1 each |
| Booking.com (`booking`) | `search`, `hotel`, `reviews`; optional `market` on all three, the visitor country Booking prices for (two-letter code, default us, 44 countries); rates and tax display can differ by visitor country | 1 each |
| Tripadvisor | `locations` (start here), `search`, `location`, `reviews` | 2 each |
| Airbnb | `search`, `listing`, `reviews` | 1 each |
| Vrbo (`vrbo`) | `search`, `property`, `suggestions`; 20 market-languages (`market`); `search` needs dates, the first 50 results; `property` without dates | `search` 2 per attempt (2 to 8); the rest 2 |
| Expedia (`expedia`) | `search`, `property`, `price_calendar`, `suggestions`; 51 market-languages (`market`); `search` needs dates, the top results of the first page; `property` without dates; hotel pages held in en-gb, pt-br, zh-hk, en-hk, zh-hans-hk, en-my, en-ph | 2 each, billed on actual cost (1 on some pages) |
| Yelp | `search`, `business`, `reviews` | 2 each |
| Indeed | `search`, `job`, `company`, `company_reviews` | 2 each |
| Glassdoor | `companies` (start here), `company`, `reviews`, `salaries` | 1 each |
| Apple App Store | `search`, `app`, `reviews` | 1 each |
| Google Play | `search`, `app`, `reviews` | 2 each |
| SEC EDGAR | `lookup` (start here), `company`, `filings`, `concept`, `facts`, `search` | 1 each |
| Companies House | `search` (start here), `company`, `officers`, `filing_history` | 1 each |
| G2 | `search`, `product`, `reviews` | 5 each |
| Capterra | `search`, `product`, `reviews` | 2 each |
| Google Ads Transparency | `advertisers` (start here), `search`, `creative` | 1 each |
| Meta Ad Library | `search`, `advertiser`, `ad` | 1 each |
| Costco | `search`, `category`, `categories`, `product`, `prices`, `availability`, `reviews`, `warehouses`, `gas`, `coupons`, `deals`, `clearance`, `autocomplete` | 1 each, except `prices` (2 at 10 warehouses), `availability` (1 per 5 warehouses), `warehouses` (2 with `country="ca"`) and `gas` (2 by location on ca; by `warehouse_ids`, 1 per 5 on us and 2 per warehouse on ca) |
| BJ's Wholesale Club (`bjs`) | `product`, `search`, `category`, `categories`, `reviews`, `coupons`, `clubs`; US; `search` and `category` list 40 results, priced for the club BJ's assigns; `product` and `reviews` by `product_id` or `url`; `clubs` by `state` | 1 each |
| Lowe's | `stores` (start here), `search`, `product`, `reviews` | `reviews` 1, the rest 2 each |
| Sam's Club | `clubs`, `search`, `product`, `savings`, `category`, `reviews` | `clubs` 1, the rest 2 each |
| Canadian Tire | `stores` (start here), `search`, `product`, `availability`, `clearance`, `deals` | 1 each |
| SportChek (`sportchek`) | `search`, `list`, `product`, `reviews`, `suggestions`, `store`, `brands`, `categories`; Canada, English only; `product` and `reviews` take `code` or `url`, `list` takes `path` or `url` | 1 each |
| Mark's (`marks`) | `search`, `list`, `product`, `questions`, `suggestions`, `store`, `brands`, `categories`; Canada; `language` en or fr (L'Equipeur) on `search`, `list`, `product`, `brands`, `categories` | 1 each |
| RONA (`rona`) | `search`, `product`, `prices`, `category`, `categories`, `stores`, `store`, `stock`, `deals`; Canada; `language` en or fr on every method; `prices` takes up to 60 `skus` and a `store_id` (required) | `prices`, `categories`, `stores`, `store` 1; `search` and `deals` 2 (3 with `store_id`); `product` and `stock` 3; `category` 1-3 |
| PC Express (`pcexpress`) | `search`, `category`, `collection`, `product`, `stores`, `store`, `suggestions`; Canada; `banner` (10, default superstore) and `language` en or fr (fr on provigo and maxi); prices are each banner's default store's | `product` and `store` 5 (`product` 1 when it answers from the search listing); the rest 1 each |
| Dollar General | `stores` (start here), `search`, `product`, `deals`, `coupons` | 1 each |
| Sephora | `search`, `category`, `product` (`country="ca"` for Sephora Canada); Canada only: `brand`, `brands`, `suggestions`, `offers`, `stores`, `store` | 1 each; `product` and `offers` 2 (the same in both countries) |
| Ulta Beauty | `search`, `category`, `product`, `stores` | 1 each |
| ALDI | `stores` (start here), `search`, `product` | 1 each |
| Micro Center | `stores` (start here), `search`, `product` | `stores` 1, the rest 2 each |
| Walgreens | `stores` (start here), `search`, `product`, `stock` | `stock` 4, the rest 2 each |
| CVS | `search`, `product`, `stock` | 1 each |
| Whole Foods Market | `stores` (start here), `store`, `search`, `category`, `deals`, `product`, `sales_flyer` | 1 each |
| Harbor Freight | `search`, `clearance`, `product`, `prices`, `stores`, `availability`, `reviews` | 1 each |
| PetSmart | `search`, `product`, `stores`, `store_stock`, `availability`, `deals` | 1 each |
| Petco | `search`, `category`, `product`, `stores`, `store_inventory` | 1 each |
| iHerb | `search`, `product`, `prices`, `reviews` | 2 each |
| Chewy | `search`, `product` | 10 each |
| Menards | `search`, `stores`, `product` | `search` 2; `stores` and `product` 1 each, `product` with `store_id` 2 |
| Nordstrom | `search`, `category`, `brand`, `product`, `reviews`, `availability`, `stores`, `suggestions` | `availability` and `reviews` 10, the rest 5 each |
| Nordstrom Rack (`nordstrom_rack`) | `search`, `category`, `brand`, `product`, `reviews`, `availability`, `stores`, `suggestions` | `availability` and `reviews` 10, the rest 5 each |
| Best Buy (`best_buy`) | `search`, `product`, `reviews`, `category`, `deals`, `stores`, `availability`, `suggestions`, `prices` (`country="ca"` for Best Buy Canada); Canada only: `questions` | US: `stores` and `suggestions` 1; `deals` 3; `category` 2, 3 on a `pcmcat` page; the rest 2 each (`prices` per call, up to 15 SKUs; `availability` flat, up to 8 stores). 1 each for Canada |
| Newegg (`newegg`) | `search`, `category`, `categories`, `product`, `offers`, `reviews`, `deals`, `seller`, `seller_products`, `suggestions`; `country` us, ca or a Newegg Global storefront (uk, au, nz, jp, ph, sg, kr, th, mx); `offers` us and ca; `reviews` takes the product's `group_id` and `subcategory_id` | 2 each |
| Sweetwater (`sweetwater`) | `search`, `category`, `product`, `serial_units`, `reviews`, `deals`; US; free-text `search` shows 42 results (a keyword that opens a category takes `sort` and `page`); `product`, `serial_units` and `reviews` by `item_id` or `url` | 1 each |
| TCGplayer | `search`, `product`, `listings`, `price_history`, `sales`, `games`, `sets`, `price_guide`, `suggestions`, `trending`, `seller`, `seller_feedback`, `seller_products` | 1 each |
| Vinted | `search`, `product`, `seller`, `seller_products`, `seller_feedback`, `brands`, `suggestions`, `filters`, `categories` | 1 each |
| Macy's (`macys`) | `search`, `product`, `reviews`, `category`, `brand`, `deals`, `stores`, `store_availability`, `suggestions` | 1 each |
| Gap Inc. (`gap`) | `search`, `category`, `categories`, `product`, `prices`, `stores`, `store`, `store_stock`, `suggestions`, `trending`, `deals`; `brand` gap, old_navy, banana_republic, athleta, gap_factory or banana_republic_factory; `country` us or ca, `language` en or fr; `store_stock` takes 1 to 10 `store_ids` and `sku_ids` or a `style_id` | 1 each |
| Abercrombie & Fitch (`abercrombie`) | `search`, `product`, `store_stock`, `stores`, `store`, `category`, `categories`, `promotions`, `reviews`, `suggestions`; `brand` anf or hol; `storefront` us, us_es, ca, ca_fr, uk, eu, eu_de, eu_fr, eu_es, eu_it, eu_nl, am, am_zh, am_ja, wd or wd_es (`country` picks the ship-to country on eu and wd); `store_stock` takes 1-10 `skus` and a `zip` or a point | 1 each, `reviews` 2 without a `url` |
| Bath & Body Works (`bathandbodyworks`) | `search`, `category`, `categories`, `product`, `promotions`, `offers`, `store_availability`, `store`, `stores`, `reviews_summary`; `country` us or ca; `search` and `category` show 48 results (no page 2); `product`, `promotions`, `store_availability` and `reviews_summary` by `product_id` or `url` | 1 each |
| Williams-Sonoma (`williamssonoma`) | `product`, `configurator`, `delivery_estimate`, `stock`, `store_pickup`, `stores`, `floor_samples`, `categories`, `category`, `search`, `popular_searches`, `reviews`; `brand` williams_sonoma, pottery_barn, pottery_barn_kids, pottery_barn_teen, west_elm, rejuvenation or mark_and_graham; `market` us (ca on `product`); `product`, `stock` and `reviews` by `product` or `url`; `store_pickup` takes up to 20 `skus` and 10 `stores` | 1 each, `search` and `category` 5 |
| Bed Bath & Beyond (`bedbathbeyond`) | `search`, `category`, `categories`, `product`, `delivery_estimate`, `reviews`, `questions`, `stores`, `deals`; US; `search` by `query` or a `facet_url`; `category` by `slug` + `category_id` or `url`; `product`, `reviews` and `questions` by `product_id` or `url`; `delivery_estimate` takes an `option_id` and a `zip`; `deals` is the deals page or a deal list (`type`) | 1 each, `search`, `category` and deal lists 2 |
| QVC + HSN (`qvc`) | `search`, `product`, `products`, `todays_special`, `on_air`, `program_guide`, `recently_aired`, `category`, `suggestions`, `reviews`; `site` qvc or hsn; QVC `market` us, uk, de, it or jp (each endpoint lists the markets it serves), HSN us; `product` and `reviews` by `item_number` or `url`; `products` takes up to 20 `item_numbers`; `recently_aired` hsn only; `reviews` is the first page | 1 each |
| Saks Fifth Avenue (`saks`) | `search`, `product`, `category`, `brand`, `deals`, `stores`, `store_availability`, `suggestions`, `designers` | 2 each |
| Kohl's (`kohls`) | `search`, `product`, `category`, `brand`, `deals`, `stores`, `store_availability`, `suggestions`, `coupons` | `stores` 1, the rest 2 each |
| Belk (`belk`) | `search`, `category`, `deals`, `categories`, `product`, `variant`, `store_availability`, `stores`, `store`, `reviews`; US; `search`, `category` and `deals` 60 items a page, filtered by brand, color, size, sales promotion, coupon code, discount band, price and pickup store; `product` and `reviews` by `product_id` or `url`; `store_availability` takes 1-10 `store_ids` and a `variant_id` (with its `orin`, from `variant`) or up to 5 `items`; `reviews` is the 8 newest | 2 each; `product` and `variant` up to 4, `store_availability` 1 plus 2 per looked-up variant |
| Rakuten (`rakuten`) | `stores`, `store`, `store_coupons`, `rates`, `search`, `suggestions`, `category`, `deals`, `in_store`; `country` us, gb or ca (`language` en or fr on ca); `rates` checks up to 100 `store_ids`; `store` and `store_coupons` by store slug or id | 1 each |
| JCPenney (`jcpenney`) | `search`, `product`, `category`, `brand`, `deals`, `stores`, `store_availability`, `suggestions`, `coupons`, `reviews`, `questions` | 1 each |
| Dick's Sporting Goods (`dicks`) | `search`, `product`, `products`, `reviews`, `category`, `brand`, `deals`, `store_availability`, `suggestions` | `product` and `reviews` 2, the rest 1 each |
| Academy Sports + Outdoors (`academy`) | `search`, `product`, `store_availability`, `stores`, `store`, `category`, `categories`, `deals`, `suggestions`; US; `search` by `query`; `product` by `url` or `slug`; `store_availability` takes a `part_number`, a `store_id` and its `state`; `stores` by `zip` or a point | 1 each |
| REI (`rei`) | `search`, `category`, `deals`, `product`, `reviews`, `store_stock`, `stores`, `store`, `suggestions`; US; `category` by `slug` or `url`; `product` and `reviews` by `product_id` or `url`; `store_stock` takes a `sku` and a `zip`, a `city` and `state` or a point | 2 each |
| L.L.Bean (`llbean`) | `search`, `category`, `categories`, `product`, `store_stock`, `stores`, `reviews`, `review_summary`, `delivery_estimate`, `suggestions`, `deals`; `market` us, ca or intl (with a `country`) on `search`, `category`, `product` and `deals`; the rest US; `store_stock` takes an `item_id` and `store_ids` or `all_stores`; `stores` by `zip`, a point, `city` + `state`, `store_ids` or `all_stores` | 1 each |
| Foot Locker (`footlocker`) | `search`, `product`, `category`, `brand`, `deals`, `releases`, `stores`, `store_availability`, `reviews`, `questions` | 1 each |
| Zappos (`zappos`) | `search`, `product`, `reviews`, `questions`, `lowest_prices`, `categories`, `suggestions`; `site` zappos or 6pm; `product` by exactly one of `product_id`, `style_id`, `stock_id` or `asin`; `reviews`, `questions` and `lowest_prices` zappos only | 1 each |
| Fanatics (`fanatics`) | `search`, `product`, `browse`, `deals`, `reviews` | 1 each |
| Argos (`argos`) | `search`, `product`, `store_stock`, `stores`, `reviews`, `questions`, `categories`, `category`, `deals`, `suggestions`; one UK store (argos.co.uk, GBP), no `country` | 2 each |
| Media Expert (`mediaexpert`) | `search`, `product`, `store_stock`, `stores`, `reviews`, `category`, `categories`, `brands`, `brand`, `promotions`, `outlet`, `seller`, `suggestions`; one Polish store (mediaexpert.pl, PLN), no `country` | actual cost, 1 to 3: `store_stock` and `categories` 2; `search` 3 (1 when it redirects to a full category page); `category`, `brand`, `outlet`, `seller` and promotion-list products 1 unsorted, 3 sorted or lazily loaded; the rest 1 |
| Action (`action`) | `search`, `product`, `products`, `category`, `categories`, `brand`, `brands`, `new_arrivals`, `weekly_deals`, `collection`, `suggestions`, `stores`, `store`, `reviews`, `webshop_search`, `webshop_product`; 19 storefronts (`country`, plus `language` for be and ch); `reviews` nl, de, fr, pl; webshop nl, be | 1 each |
| HEMA (`hema`) | `search`, `product`, `category`, `categories`, `new_arrivals`, `sale`, `offers`, `campaign`, `suggestions`, `store_stock`, `stores`, `store`, `reviews`; webshops nl, be (`language` nl or fr), fr, de; `store_stock` and `stores` also lu and at; `sale` nl, be, de; `offers` nl, be | 1 each |
| AutoZone (`autozone`) | `search`, `product`, `category`, `brand`, `vehicles`, `reviews`, `stores`, `store`, `categories`, `clearance`, `rebates`, `store_stock`; us (default); br on `search`, `product`, `vehicles`, `stores`, `store`, `categories`, `store_stock` (Brazil only); mx on `vehicles`, `stores`, `store`, `categories` | 1 each; `search` and `product` with `country="br"` and `store_stock` 2 |
| O'Reilly Auto Parts (`oreilly`) | `search`, `cross_reference`, `product`, `vehicles`, `compatibility`, `category`, `categories`, `brand`, `store_stock`, `stores`, `store`, `suggestions`, `rebates`, `deals`; us (default) on every method; mx on `stores` and `store` only (the Mexican store directory, in Spanish) | 2 each; `product` by `line_code` + `part_number` 4; `cross_reference` 2 / 4 / 6 by inputs; `brand` index 4; `store_stock` and `stores` by `zip` 4; `deals` 4 |
| RockAuto (`rockauto`) | `vehicles`, `categories`, `parts`, `search`, `brand`, `brands`, `part`, `suggestions`, `resolve`, `tools`, `promotions`; start with `vehicles` (make, year, model, engine, `carcode`); `currency` (15) and `language` en, es, fr, de | 1 each |
| Cars.com (`carscom`) | `search`, `listing`, `dealer`, `dealer_inventory`, `dealer_reviews`, `model_reviews`, `dealers`, `research`; US; `search` and `dealers` take a `zip` | 1 each |
| Autotrader (`autotrader`) | `search`, `listing`, `dealers`, `dealer`, `makes`; US; `search` and `dealers` take a `zip` | 2 each |
| CarGurus (`cargurus`) | `search`, `dealer`, `dealers`, `price_trends`, `research`, `expert_reviews`, `makes`, `models`; `market` us (default), us-es, ca, ca-fr, uk; no listing detail | 1 each |
| CarMax (`carmax`) | `search`, `listing`, `photos`, `stores`, `store`, `store_inventory`, `reviews`, `review_summary`, `suggestions`, `makes`, `models`, `car_value`; US; `search` takes a `zip`; `stores` one of `zip`, `state`, `city` | 1 each |
| Carvana (`carvana`) | `search`, `vehicle`, `model_guide`, `trims`, `make`, `makes`; US; by make and model, `city` (Carvana's city pages), no ZIP | 1 each |
| TrueCar (`truecar`) | `search`, `listing`, `model`, `reviews`, `dealer`, `dealer_inventory`, `suggestions`, `makes`, `models`; US; `search` takes a `zip`; `listing` by VIN (input only) or link | 1 each |
| Edmunds (`edmunds`) | `search`, `listing`, `reviews`, `dealer`, `model`, `price`, `appraisal`, `makes`; US; `search` takes `city` and `state`; `listing` by VIN (input only) with make, model and year, or link | 2 each |
| Kelley Blue Book (`kbb`) | `car_value`, `model`, `search`, `listing`, `reviews`, `dealers`, `dealer`, `makes_models`; US; `car_value` by make, model, year and trim, optionally at a `zip` (not for buy_new) | 1 each; `car_value` at a `zip` 2 (up to 6); deeper `reviews` up to 5 |
| Ace Hardware (`acehardware`) | `search`, `product`, `store_stock`, `store`, `stores`, `category`, `categories`, `brand`, `deals`, `weekly_ad`, `paint_colors`; us only (no `country`); store methods take a 5-digit Ace store number | 1 each; `search` 2 (3 on a category redirect); `product` 2; `store_stock` 1 per 5 stores (`nearby` 6); `stores` with `details` 1 lookup per store (25 stores 6) |
| Tractor Supply (`tractorsupply`) | `search`, `product`, `store_prices`, `store_stock`, `fulfillment`, `stores`, `store`, `category`, `categories`, `brand`, `deals`, `promotions`; us only (no `country`); `search`, `product`, `category`, `brand` and `deals` need `store` or `zip` | 1 each; `product` 2 on the first call for a store not yet looked up; `store_prices` 1 per 5 lookups (25 new stores 11) |
| Michaels (`michaels`) | `search`, `product`, `store_stock`, `store_inventory`, `stores`, `store`, `category`, `categories`, `brand`, `deals`, `suggestions`; us (default) on every method; ca (English or French) on every method except `stores`, `categories` and `suggestions` | 2 each; `category` and `deals` 4 with a `/shop/` category |
| Nike (`nike`) | `search`, `product`, `category`, `brand`, `deals`, `releases`, `release`, `reviews`; 62 storefronts in 42 countries (`country` + `language`); `releases` and `release` not on vn, cn or jp in English; `reviews` not on cn | 1 each |
| Staples (`staples`) | `search`, `product`, `category`, `categories`, `deals`, `coupons`, `store_stock`, `stores`, `store`, `reviews`, `questions`, `trending`; us (default) on every method; ca (English or French) on `search` and `product` only | 1 each |
| Dollar Tree (`dollartree`) | `search`, `product`, `category`, `categories`, `brand`, `deals`, `store_stock`, `stores`, `store`, `reviews`; us only (no `country`) on every method except `store`, which also takes ca (Canada store pages); `store_stock` needs a store number | 1 each; `stores` 5 |
| Discount Tire (`discounttire`) | `search`, `vehicle`, `vehicle_tires`, `product`, `model`, `store_stock`, `stores`, `store`, `reviews`, `store_reviews`, `wheels`, `browse`, `categories`, `suggestions`, `appointments`; us only (no `country`); `search`, `vehicle_tires`, `product`, `model`, `wheels` and `browse` need `store` or `zip` | 1 each |
| Vevor (`vevor`) | `search`, `product`, `shipping`, `reviews`, `questions`, `suggestions`, `categories`, `category`, `collections`, `deals`, `prices`; 13 storefronts (`country` + `language`) on every method except `prices`, which takes `sku` only and asks every storefront; `shipping` needs `state` (us) or `province` (ca) | 1 each; `prices` 3 |
| Nellis Auction (`nellis`) | `search`, `item`, `locations`, `categories`; `location` (6 shopping locations, default `las-vegas`) on `search`, `locations` and `categories`; `item` takes `id` or `url`; search lists open auctions only | 1 each |
| Bring a Trailer (`bringatrailer`) | `results`, `price_history`, `listing`, `live`, `make`, `model`, `location`, `suggestions`; one site; amounts in each lot's own currency | 1 each |
| Dermstore (`dermstore`) | `search`, `list`, `product`, `suggestions`, `offers`, `brands`, `categories`; `country` (`us` default, or `ca` in Dermstore's own CAD prices) on every method; `list` takes `path` or `url`, `product` takes `sku` or `url` | 1 each |
| Space NK (`spacenk`) | `search`, `category`, `brand`, `brands`, `product`, `reviews`, `suggestions`, `stores`, `offers`; markets uk (default), ie, nl, au; `stores` UK only, by `product_id`; `offers` uk or ie | 1 each; a listing with `full=True` up to 5 |
| Lookfantastic (`lookfantastic`) | `search`, `list`, `product`, `suggestions`, `offers`, `brands`, `categories`; `market` (gb default, de, fr, es, it, nl, pl, at, ie, eu) and `currency` on every method; `list` takes `path` or `url`, `product` `sku` or `url` | 1 each |
| Cult Beauty (`cultbeauty`) | `search`, `list`, `product`, `suggestions`, `offers`, `brands`, `categories`; `market` gb (default) or intl and `currency` (12) on every method; no `offers` on intl | 1 each |
| YesStyle (`yesstyle`) | `search`, `category`, `brand`, `brands`, `deals`, `product`, `reviews`, `suggestions`, `markets`; `country` (39; 153 on `reviews` and `suggestions`) and `language`; `product` and `reviews` take `product_id` or `url` | listings and `product` 2 (`product` 3 with variants); the rest 1 |
| Notino (`notino`) | `search`, `product`, `reviews`, `category`, `brand`, `promo`, `brands`, `suggestions`, `stores`, `store`; `market` (27 storefronts, default de); `product` and `reviews` take `url` or `order_code` | 1 each (gb 2); a paged, sorted or filtered list 3 (gb 4) |
| Douglas (`douglas`) | `search`, `category`, `brand`, `deals`, `product`, `stores`, `store`, `review_summary`, `suggestions`, `brands`; `market` (15 storefronts, default de); `product` takes `code` or `url` | 1 each (2 on it) |
| Boots (`boots`) | `product`, `store_stock`, `stores`, `store`; `market` uk (default) or ie; no search: start from a product link | 1 each (2 on a second attempt) |
| Instacart (`instacart`) | `retailers` (start here), `search`, `cross_search`, `product`, `price_compare`, `categories`, `category`, `deals`, `stores`, `suggestions`, `reviews`; us (default) on every method; ca on every method except `cross_search` and `reviews`; `language="fr"` on ca (not `suggestions`) | 1 each; `search` 3 (2 when the page fits in the first answer); `cross_search` 3 up to 5 stores, 4 for 6 to 10 |
| Carrefour (`carrefour`) | `search`, `product`, `reviews`, `category`, `promotions`, `suggestions`, `stores`, `store_availability`, `store` | 1 each; `search` and `product` with `country="be"` 2 |
| Allegro (`allegro`) | `search`, `offer`, `product`, `product_offers`, `seller`, `seller_feedback`, `category` | 2 each |
| OLX (`olx`) | `search`, `offer`, `seller`, `seller_ads`, `filters`, `categories`, `locations`, `suggestions`, `similar` | 1 each |
| Trendyol (`trendyol`) | `search`, `product`, `category`, `brand`, `reviews`, `questions`, `seller`, `deals`, `coupons`, `rankings`, `suggestions`, `delivery`; 35 markets via `country` and `language` (`deals` and `coupons` tr only; `rankings` not on the English-language EU storefronts) | 1 each |
| Nintendo (`nintendo`) | `search`, `product`, `prices`, `deals`, `releases`, `dlc`; 46 countries via `country` and `language` (`prices` also kr, hk, tw and il) | 1 each |
| H&M (`hm`) | `search`, `product`, `stock`, `stores`, `category`, `deals`, `new_arrivals`, `suggestions`, `production`; 47 countries via `country` and `language` (`product` not on mo, tw or the shared EU store; `stores` not on mo) | `product` 2, the rest 1 each |
| Zara (`zara`) | `search`, `product`, `materials`, `stock`, `stores`, `store_stock`, `categories`, `category`, `deals`, `new_arrivals`, `prices`, `suggestions`; 102 storefronts via `country` and `language` (`stores` and `store_stock` not ao or iq, `new_arrivals` not dz, `suggestions` not on ad al am az ba dz mk mo uz xk) | billed what each call spent: 2 per call; `product` 2 to 6, `store_stock` 2 or 4, `deals` and `new_arrivals` 4, `prices` 2 per market that answered, `suggestions` 2 or 4; 1 per call on `cn` |
| ASOS (`asos`) | `search`, `product`, `stock`, `reviews`, `suggestions`, `category`, `categories`, `brands`, `deals`, `new_arrivals`, `markets`; 235 countries via `country` and `currency` (245 country-currency combinations; `suggestions` not on pl) | 1 each |
| Fashion Nova (`fashionnova`) | `search`, `product`, `collection`, `categories`, `suggestions`, `reviews`, `similar`; 104 countries via `country`, `language` en or es (es in 67; `categories`, `suggestions` and `reviews` global, `similar` US store) | 1 each |
| Mercari (`mercari`) | `search`, `item`, `category`, `categories`, `brands`, `brand`, `deals`, `trending`, `seller`, `seller_reviews`, `shop`; `country` us or jp (`deals` and `trending` us only; `seller`, `seller_reviews` and `shop` jp only) | 1 each |
| Depop (`depop`) | `search`, `product`, `category`, `brand`, `explore`, `suggestions`, `shop`, `shop_products`, `shop_sold`, `shop_reviews`, `shops_search`, `categories`, `brands`, `similar`; buyer markets us, gb, au, ie, ca, nz, de, fr, it via `country` (`similar` us only; shop data, `categories` and `brands` global) | `search`, `category`, `brand`, `explore` 1 (5 on nz); `product` 1 on us, 2 on gb au ie ca de fr it, 6 on nz; the rest 1 each |
| Poshmark (`poshmark`) | `search`, `sold`, `product`, `category`, `brand`, `closet`, `closet_listings`, `love_notes`, `closets_search`, `categories`, `brands`, `suggestions`, `parties`, `party_listings`, `similar`; `country` us or ca (`product`, closet endpoints and `categories` global) | 1 each |
| OfferUp (`offerup`) | `search`, `listing`, `category`, `categories`, `seller`; us only (no `country`); `search` and `category` take `zip` (required); `listing` takes `listing_id` or `url` | 1 each; `listing` 1, or 2 when it needs a second, costlier fetch |
| EstateSales.net (`estatesales`) | `sales`, `sale`, `companies`, `company`, `search`, `item`; US; `sales` by `zip`, or `city` with `state`; `companies` by `state` and metro; `sale`, `company` and `item` by id or `url` | 1 each |
| thredUP (`thredup`) | `search`, `sold`, `product`, `category`, `brand`, `deals`, `rescue_boxes`, `categories`, `brands`, `suggestions`, `trending`, `similar`; thredUP's US store (no `country`) | 1 each |
| bol.com (`bolcom`) | `search`, `product`, `offers`, `seller`, `seller_products`, `category`, `brand`, `deals`, `campaign`; storefronts nl-nl, be-nl, be-fr via `country` and `language` | 2 each; `product` by `ean` 4 |
| Kroger (`kroger`) | `search`, `product`, `prices`, `stores`, `category`, `deals`, `coupons`, `suggestions`; `banner` kroger, qfc, fred_meyer or jaycfoods | `search` and `product` 2, `prices` 3, the rest 1 each |
| Publix (`publix`) | `search`, `product`, `category`, `categories`, `weekly_ad`, `extra_savings`, `coupons`, `savings_search`, `order_ahead`, `stores`, `suggestions`; `store_id` from `stores` | 1 each |
| IKEA (`ikea`) | `search`, `product`, `reviews`, `category`, `categories`, `deals`, `suggestions`, `stores`, `stock`, `items`, `compare`, `as_is`; 55 markets via `country` | 1 each; `compare` 1 per market that answered |
| Wayfair (`wayfair`) | `search`, `product`, `category`, `deals`; markets us, ca (en / fr), gb, ie via `country`; `site` allmodern, birchlane, jossandmain or perigold | 1 each |
| Ashley Furniture (`ashley`) | `search`, `product`, `category`, `deals`, `stores`, `store`; `search` and `product` also on ca, mx, ph, sa, tr via `country` (`product` by `handle` there) | `search` and `product` 2 on us and mx, 1 on ca, ph, sa, tr; the rest (us only) 2 each |
| Maisons du Monde (`maisonsdumonde`) | `search`, `product`, `category`, `deals`, `reviews`, `stores`, `store`, `availability`, `seller`; markets fr, be (fr / nl), lu, nl, de, es, it, pt, ch (fr / de / it) via `country` and `language` | 1 each |
| Trustpilot | `search`, `business`, `reviews`, `categories`, `category`, `review` | 2 each |
| Reclame Aqui (`reclameaqui`) | `company_search`, `company`, `complaints`, `complaint`, `complaint_search`, `rankings`, `segments`, `segment_ranking`; Brazil; `company` by `shortname` or `url`; `complaints` by `company_id` or `shortname`, filtered by status, category, product, problem and words; `complaint` by `url` or `company` + `complaint_id`; `segment_ranking` by `main_segment` + `segment` or `url` | 1 each, `complaints` by `shortname` 2 |
| Goodreads (`goodreads`) | `search`, `book`, `reviews`, `suggestions`, `author`, `author_books`, `series`, `editions`, `list`, `book_lists`, `list_search`, `quotes`, `genre`, `new_releases`; one global English site; `reviews` reads up to 4 pages of one view per call; `book` by `book_id`, `url` or `isbn` | 1 each |
| Barnes & Noble (`barnesandnoble`) | `search`, `product`, `store_availability`, `stores`, `store`, `suggestions`, `bestsellers`, `category`, `categories`, `deals`; US; `search` and `category` show 24 results; `product` by `ean` or `isbn`; `store_availability` takes `near` (a ZIP, a city or a store) and `ean` or `isbn`; `stores` by `near` or a point | 1 each |
| ThriftBooks (`thriftbooks`) | `search`, `isbn`, `work`, `edition`, `copies`, `editions`, `reviews`, `suggestions`; US; `search` by `query` or a `list` (bestsellers, deals, new_releases); `isbn` takes an ISBN-10 or ISBN-13; `work`, `editions` and `reviews` by `work_id`; `edition` and `copies` by `edition_id` | 1 each |
| Mercado Libre | `search`, `product`, `reviews`, `questions`, `best_sellers` | `reviews` 1, the rest 2 each |
| KaBuM! (`kabum`) | `search`, `category`, `categories`, `product`, `shipping`, `reviews`, `offers`; Brazil; `search` and `category` up to 100 a page with 5 sorts and facet `filters`; `product`, `shipping` and `reviews` by `product_id` or `url`; `shipping` takes a `cep`; `offers` by `campaign` (blackfriday or ofertaskabum) | 1 each |
| Magazine Luiza (`magalu`) | `search`, `category`, `deals`, `product`, `reviews`, `suggestions`, `stores`, `store`; Brazil; `search`, `category` and `deals` 40 a page, filtered by brand, seller, price, rating, Black Friday, promotion and attributes; `product` and `reviews` by `product_id` or `url`; `stores` by `state` (and `city`); `store` by `store_id` or `url` | 2 each |
| Casas Bahia (`casasbahia`) | `search`, `category`, `product`, `categories`; `site` casasbahia, extra or pontofrio; `search` and `category` 20 a page (list items carry no prices); `product` by `sku` or `url` with every seller's price | 2 each |
| Buscape (`buscape`) | `search`, `category`, `categories`, `product`, `offers`, `price_history`, `lowest_price`, `deals`, `deal_landing`, `store`, `suggestions`, `shipping`; `site` buscape or zoom; `offers`, `price_history`, `lowest_price` and `shipping` by `product_id`; `price_history` 40 days or 3-12 months; `shipping` takes `cep`, `state` and `city`; `store` by `store_id` or `store` | 1 each |
| Drogasil and Droga Raia (`rdsaude`) | `search`, `category`, `categories`, `product`, `prices`, `store_availability`, `stores`, `stores_search`, `reviews`, `deals`, `suggestions`; `site` drogasil or drogaraia; `search`, `category` and `deals` 24, 36 or 48 a page; `prices` up to 48 `skus`; `store_availability` up to 5 product x store checks; `stores` by `cep`, `stores_search` by state, city and services | 1 each |
| Leroy Merlin (`leroymerlin`) | `search`, `category`, `product`, `store_stock`, `stores`, `store`, `reviews`, `shipping`, `cep`, `regions`, `categories`, `suggestions`, `offers`; `country` br, it, es, pt, pl, ro or fr (no `search` on fr); Brazil needs `region` on priced calls; `store_stock`, `shipping`, `cep`, `regions` and `categories` Brazil only; `suggestions` it, es, pt, pl; `offers` it | billed per market: 1 in br, it, ro (it product and category 2), 2 in es, pt, pl, 5 in fr |
| Natura (`natura`) | `search`, `category`, `categories`, `product`, `suggestions`, `stores`, `deals`; `country` br, ar, cl, co, mx or pe (default br); listings up to 100 a page; `product` by `product_id` or `url`; `stores` Brazil only, by `state`, `city`, `cep` prefix and `type` | 1 each |
| O Boticario and Eudora (`boticario`) | `search`, `category`, `categories`, `deals`, `promotions`, `product`, `prices`, `reviews`, `stores`, `pickup`, `suggestions`; `brand` boticario or eudora; listings 36 a page; `product` and `pickup` by `slug`, `url` or `sku`; `prices` up to 10 `skus`; `stores` and `pickup` take a `cep` | 1 each; listings, `promotions` and `product` 2 when the page needs a second route; `prices` 1 per 5 SKUs |
| Centauro (`centauro`) | `search`, `category`, `deals`, `product`, `freight`, `stores`, `suggestions`; Brazil; listings 36 a page; `product` by `product_id`, `model` + `color` or `url`; `freight` takes a size `sku` and a `cep`; `stores` by `cep` | 1 each |
| Enjoei (`enjoei`) | `search`, `category`, `categories`, `product`, `shop`, `shop_listings`, `shop_sold`, `shop_reviews`, `suggestions`; Brazil; `search`, `category` and `shop_listings` paged by `cursor`; `category` by `department`, `category` and `subcategory` slugs; `product` by `product_id` or `url`; `shop`, `shop_listings` and `shop_sold` by `handle`; `shop_sold` `page` 1-50; `shop_reviews` by `handle` or `shop_id` | 1 each |
| Atacadao (`atacadao`) | `search`, `category`, `product`, `stores_near`, `stores`, `store`, `flyers`, `facets`, `suggestions`, `categories`; Brazil; priced at `store_id` (default: the site's default store, Vila Maria, Sao Paulo); listings up to 100 a page; `category` by `category` path or `category_id`; `product` by `sku`, `ean`, `product_id`, `slug` or `url`; `stores_near` by `cep` or `latitude` + `longitude`; `stores` by `state` (and `city`); `store` and `flyers` by `store_id` | 1 each |
| Carrefour Brasil (`carrefourbr`) | `search`, `category`, `collection`, `product`, `delivery`, `stores`, `suggestions`, `coupons`, `categories`; `site` mercado or www; listings 15 a page; regional `mercado` prices with `cep` or `store`; `product` by `item_id` or `url`; `delivery` takes an `item_id` and a `cep`; `stores` by `state` and `city` | 1 each |
| Terabyteshop (`terabyte`) | `search`, `product`, `reviews`, `category`, `brand`, `deals`, `coupons`, `trending_searches`, `pc_builder`; Brazil; `search` up to 100 a page (Scavio sorts the returned page, the site ignores sorting); listings 30 a page; `product` and `reviews` by `product_id` or `url`; `category` and `brand` by `category` path, `brand` by `brand` or `brand_id`; `deals` by `deal` (black_friday, open_box, free_shipping); `coupons` by `code` or `category`; `pc_builder` by `platform_id` and `group_id` | 1 each |
| Cobasi (`cobasi`) | `search`, `category`, `brand`, `deals`, `product`, `reviews`, `questions`, `availability`, `suggestions`, `stores`, `store`; Brazil; listings 20 a page up to page 50; `search` narrowed by facet `filters`; `product`, `reviews` and `questions` by `product_id` or `url`; `availability` takes a `sku_id` and a `cep`; `stores` by `state` and `city`; `store` by `slug` or `url` | 1 each |
| Netshoes (`netshoes`) | `search`, `list`, `product`, `offers`, `inventory`, `shipping`, `reviews`, `questions`, `daily_deal`, `seller`, `popular_searches`; Brazil; `search` 100 a page, `list` 45 a page by `slug`, both filtered by `brand`, `gender`, `size`, `seller`, `filters` and a price range; `product`, `reviews` and `questions` by `product_id` or `url`; `offers`, `inventory` and `shipping` by size `sku` (`shipping` with a `cep`); `reviews` by `rating` and `with_photos`; `seller` by `seller_id` | 1 each |
| Estante Virtual (`estantevirtual`) | `search`, `isbn`, `book`, `copies`, `copy`, `shipping`, `seller`, `seller_books`, `seller_reviews`, `sellers`, `category`, `list`; Brazil; listings 44 a page (`list` 42); `isbn` takes an ISBN-10 or ISBN-13; `book` and `copies` by `book_id` or `url`; `copies` up to 50 a page, `sellers` adds each copy's seller; `copy` and `shipping` by `copy_id` or `url` (`shipping` with a `cep`); `seller`, `seller_books` and `seller_reviews` by `seller_id`; `sellers` by `state` and `city`; `category` by `category_slug` | 1 each; `copies` with `sellers` ceil((1 + copies) / 5) |
| C&A Brasil (`cea`) | `search`, `category`, `brand`, `deals`, `facets`, `suggestions`, `categories`, `product`, `shipping`, `stores`, `reviews`; Brazil; listings 24 a page up to page 50 in the site's 8 sorts; `category` by `category` path, `brand` by the Marcas `brand` value, `deals` by promotion `collection_id`; `facets` for a `query`, `category`, `brand` or `collection_id`; `product` by `product_id`, `sku`, `slug` or `url`; `shipping` takes a size `sku` and a `cep`; `stores` by `cep` (includes third-party pickup lockers); `reviews` by `product_id`, up to 100 a page, `sort`, `filter` or `rating` | 1 each |
| Lojas Renner (`renner`) | `search`, `category`, `deals`, `product`, `sku_price`, `stores`, `reviews`; Brazil; listings 48 a page, pages 1-200, filtered by refinement `filters`; `category` by navigation id or link, `deals` by `list` (default: every discounted product); `product` by `product_id` or `url` (optional `sku`); `sku_price` takes a `sku` with `product_id` or `url`; `stores` by `cep`; `reviews` by `product_id` or `url`, up to 100 a page, `sort`, `filter` or `rating` | 1 each |
| Pichau (`pichau`) | `search`, `category`, `brand`, `deals`, `product`, `product_live`, `reviews`, `installments`, `coupons`, `categories`, `suggestions`; Brazil; listings 36 a page filtered by facet `filters`; `category` by path, `brand` by slug, `deals` by `deal` (black_friday, open_box) or `campaign`; `product` and `product_live` by `url_key` or `url`; `reviews` by `product_id`, `rating` and `with_media`; `installments` by `product_id` with `price`, or by `url_key` / `url` | 1 each |
| Dafiti (`dafiti`) | `search`, `category`, `brand`, `deals`, `product`, `sizes`, `reviews`; Brazil; listings 48 a page plus sponsored slots in the site's 5 sorts; `category` by path or link, `brand` by its link name; `deals` is the outlet; `product` by `product_id`, `sku` or `url`; `sizes` by `sku` (units exact 0-10, more than 10 above); `reviews` by `sku`, `product_id` or `url`, up to 100 a page, `sort`, `filter` or `rating` | 1 each |
| Riachuelo (`riachuelo`) | `search`, `category`, `deals`, `product`; Brazil; listings 24 a page, pages 1-500, in the site's 6 sorts, filtered by the listing's own `filters`; `category` by path or link; `deals` by `department` (its Black Friday page, seasonal; default feminino) or another `campaign` path; `product` by `sku` or `url` | 1 each |
| Petz (`petz`) | `search`, `category`, `brand`, `deals`, `product`, `stores`, `store`; Brazil; listings 20 a page, pages 1-50, by relevance, price or newest (a search counts at most 1,000 products); `category` by path, `brand` by slug, `deals` by `collection` (default: the Promoções page); `product` by `product_id` or `url`; `stores` by `state` and `city`; `store` by `slug` or `url` | 1 each |
| Global Industrial (`globalindustrial`) | `search`, `category`, `brand`, `product`, `clearance`; `market` us (USD) or ca (CAD); listings up to 42 products with the full total, in the site's order; `search` by keyword, item or part number, optional `brand`; `category` by `path`, optional `brand` or `group`; `product` by `item` or `url`; `clearance` by `category` and / or `brand` | 1 each |
| MSC Industrial Supply (`msc`) | `search`, `category`, `product`, `clearance`, `locations`; US; listings 24 a page, up to page 400, in MSC's 6 sorts; `category` by `navid` or `url`; `product` by `msc_number` or `url`; `clearance` by `list` (clearance or web_specials); `locations` by `type`, `state` and `location_country` | 1 each |
| Zoro (`zoro`) | `search`, `category`, `brand`, `product`, `availability`, `reviews`; US; listings 36 a page, up to page 100, in Zoro's order; `category` by link, path or `slug` + `code`; `brand` by name or link; `product`, `availability` and `reviews` by `zoro_no` or `url` | 1 each |
| Alibaba.com (`alibaba`) | `search`, `product`, `suppliers`, `supplier`, `supplier_products`, `category`, `suggestions`; `language` (16 display languages) and `currency` (10) on `search` and `product`; `category` in USD only; listings 48 (`search`), 20 (`suppliers`), 16 (`supplier_products`) and 40 (`category`) a page, up to page 100 | 1 each |
| 1688.com (`alibaba1688`, path `/api/v1/1688/`) | `search`, `product`, `product_reviews`; `search` 60 offers a page, up to 2,000 per search, `language` zh / zh-tw (CNY) or 11 overseas views (USD); `product` and `product_reviews` by `offer_id` or `url`; a verification step answers 502, not charged | 1 each |
| Mercato (`mercato`) | `search`, `stores`, `store`, `store_products`, `deals`, `product`, `product_global`, `categories`, `store_reviews`, `store_info`, `delivery_slots`; US only, USD; `zip` on `search`, `stores`, `product_global` and `delivery_slots`; prices per store; no UPC or SKU | 1 each |
| Coles (`coles`) | `search`, `product`, `category`, `categories`, `specials`, `brand`, `store`, `stores`; Australia, AUD; prices, stock units and aisles per store (`store_id`, default 7674); listings 48 a page, up to page 200; `product` by `product_id` or `url` | 1 each |
| Woolworths Australia (`woolworths`) | `search`, `product`, `categories`, `category`, `specials`, `suggestions`, `stores`, `store`, `store_stock`, `reviews`; Australia, AUD; national online price; listings 36 a page; `store_stock` in stock yes or no at the 5 nearest stores, by `postcode` or `latitude` + `longitude` | 1; `category`, `specials` 2; `store_stock` 2 (point) or 3 (postcode) |
| Bunnings (`bunnings`) | `search`, `product`, `stock`, `category`, `categories`, `brand`, `specials`, `store`, `stores`, `reviews`, `suggestions`; `country` au (AUD) or nz (NZD); prices by the store's pricing region, exact units with aisle and bay; listings 36 a page; `stock` up to 10 `store_ids` | 1; `stock` 1 per store |
| Tesco (`tesco`) | `search`, `product`, `category`, `categories`, `offers`, `offer`, `stores`; `country` gb (GBP) or ie (EUR); national online price; Clubcard Prices with dates on `product`; `product` by `product_id` or `url`, `offer` by `promotion_id` or `url` | 2 in gb, 1 in ie |
| Sainsbury's (`sainsburys`) | `search`, `product`, `reviews`, `categories`, `category`, `offers`, `stores`, `store`, `trending`; UK, GBP; Nectar Prices with dates; `product` and `reviews` by `url`, `slug` or `product_uid`; `stores` by `lat` + `lng` | 1 each |
| Asda (`asda`) | `search`, `product`, `category`, `categories`, `offers`, `stores`, `store`, `fuel_prices`; GBP; national online price; `offers` multibuys or rollback; `fuel_prices` pence per litre near a postcode | 1 each |
| Marktplaats (`marktplaats`) | `search`, `browse`, `listing`, `seller`, `seller_listings`, `categories`, `suggestions`, `price_guide`; `site` marktplaats.nl, 2dehands.be or 2ememain.be, EUR; 30 ads a page, up to page 167; `price_guide` marktplaats.nl only, asking prices of live ads | 1; `seller_listings` page 2+ up to 2 |
| Cdiscount (`cdiscount`) | `search`, `product`, `offers`, `category`, `seller`; France, EUR; listings in the site's own order, about 50 a page, up to page 200, facet `filters`; `product` and `offers` by `product_id` or `url` | 2; `offers` 5 |
| OTTO (`otto`) | `search`, `filters`, `category`, `categories`, `deals`, `product`, `reviews`, `suggestions`, `seller`; Germany, EUR; OTTO's own sorts; listings by `page` (120 rows) or `offset`; UVP as shown by OTTO | 1; `product` 2 |
| MediaMarkt (`mediamarkt`) | `search`, `category`, `categories`, `product`, `deals`, `brand`, `stores`, `store`; `country` de, at, nl, be, ch, it (MediaWorld), es, pl, hu, tr, `language` for be / ch, `site` mediamarkt or saturn (Germany); 12 a page, up to page 30; no store stock | 1; Spain 2 |
| Fnac (`fnac`) | `search`, `category`, `categories`, `deals`, `product`, `offers`, `reviews`, `store_stock`, `stores`; `site` fr, be-fr, be-nl, pt, es, ch (CHF); 20 a page; `store_stock` and `stores` by `latitude` + `longitude` or `postcode` | 1; `reviews` 2 |
| Darty (`darty`) | `search`, `category`, `categories`, `deals`, `product`, `offers`, `reviews`, `store_stock`, `store`, `stores`, `suggestions`; France, EUR; 30 a page; `reviews` after purchase or long term; `store_stock` click and collect by `zip_code` | 1; `offers` 2 |
| Currys (`currys`) | `search`, `category`, `product`, `reviews`, `stores`, `suggestions`, `categories`; `country` gb (GBP) or ie (EUR); 20, 30 or 50 a page; `stores` by `lat` + `lng`; no delivery or store stock | 1; `search` 2 |
| PcComponentes (`pccomponentes`) | `search`, `product`, `reviews`, `categories`, `category`, `brand`, `deals`, `seller`; `country` es, pt, fr, it, de, be (`language` nl or fr), EUR; `product` by `product_id`, `slug` or `url`; `deals` es only | 1 each |
| Albert Heijn (`albertheijn`) | `search`, `product`, `bonus`, `bonus_group`, `categories`, `category`, `stores`, `store`; `country` nl or be, EUR; 36 a page; Bonus by `week` and `category`; `stores` by `city` | 1 each |
| Jumbo Supermarkten (`jumbo`) | `search`, `product`, `offers`, `offer`, `categories`, `category`, `stores`, `store`; the Netherlands, EUR; 24 a page; `product` by `sku` or `url`; `stores` by `city` | 1 each |
| JB Hi-Fi (`jbhifi`) | `search`, `product`, `store_stock`, `stores`, `category`, `brand`, `deals`, `categories`, `catalogues`, `suggestions`, `reviews`; `country` au (AUD) or nz (NZD); 36, 72 or 100 a page, up to page 8; `store_stock` by `store_id` (1-20) or `postcode`, flags only | 1; `store_stock` by `postcode` 2, `reviews` by `sku` alone 2 |
| El Corte Ingles (`elcorteingles`) | `search`, `product`, `store_stock`, `stores`, `categories`, `category`, `brand`, `deals`, `suggestions`, `reviews`; `country` es or pt, EUR; 12 a page, up to page 300; `store_stock` by `province` or `store_ids` (Spain), flags only; `reviews` es only | 1 each |
| Big W (`bigw`) | `search`, `suggestions`, `product`, `prices`, `category`, `categories`, `brand`, `deals`, `stores`, `store_stock`; Australia, AUD; `state` for state prices; 48 a page, up to page 42; `prices` up to 150 `codes`; `store_stock` up to 10 stores, flags only | 1; `product` 2; `store_stock` 2 or 3 |
| GOAT (`goat`) | `search`, `product`, `prices`, `sales`, `brands`, `categories`, `related`, `countries`; one global catalogue, English product text; `country` (GOAT's codes, UK for Britain) and `currency` (14); 12 a page, up to page 100; `product` by `product_id`, `slug` or `url`; `sales` in USD in every market, by `slug` with `cursor` | 1; `product` 2; `countries` 0 |
| StockX (`stockx`) | `search`, `product`, `market`, `category`, `brand`, `filters`; US market only, USD; 40 a page, up to page 25 (StockX caps a listing at 1,000); `product` and `market` by `url_key` or `url`, `market` also by `style_id` + `size_type`; `sizes` as StockX labels them | 2; `market` 4 by `url_key` or `url` alone, +2 for a second size page |
| SSENSE (`ssense`) | `search`, `product`, `designer`, `category`, `sale`, `designers`, `categories`; 36 countries (`country`, default us) in the currency SSENSE shows, `language` where a country has two; `gender` men, women or everything-else; 120 a page, up to page 500; `product` by `id` or `url`; `color` and `size` from the listing's own filter | 1 each |
| Vestiaire Collective (`vestiaire`) | `search`, `sold`, `product`, `seller`, `seller_listings`, `brands`, `brand`, `categories`, `category`, `suggestions`; one catalogue, buyer `country` (16), `currency` (12) and `language` (10) per call; up to 60 a page (default 48), results up to offset 1,000; `product` by `id` or `url`; `category` by ids or catalog `path`; `price_range` buckets only | 1; `category` by `path` 2 |
| eBid (`ebid`) | `search`, `completed`, `listing`, `categories`, `seller`, `seller_feedback`, `seller_listings`, `store`, `stores`, `home`; 23 country sites + `eu` hub (`country`, default uk); 59 listings a page, up to page 500; `search` and `completed` by `query` or `category`; `listing` by `id` or `url`; `completed` = ended listings, not sales | 1 each |
| Bonanza (`bonanza`) | `search`, `sold`, `filters`, `listing`, `categories`, `category`, `booth`, `seller_feedback`, `suggestions`, `deals`; one US marketplace in USD, optional display `currency` (Bonanza's conversion); 60 listings a page, up to page 167 (page 1 only with price, free-shipping or `traits` filters); `search`, `sold` and `filters` by `query` or `category_id`; `listing` by `listing_id` or `url`; `sold` has no sale dates | 1; `listing` with `include_description` and `booth` with `include_profile` 2 |
| Discogs (`discogs`) | `search`, `release`, `master`, `release_listings`, `listing`, `marketplace_search`, `artist`, `label`, `seller`, `seller_feedback`; one global site, visitor figures in USD, offers in the seller's currency; `search` 25 a page up to page 400, by `query` or a filter; ids or `url` on `release`, `master`, `release_listings`, `listing`, `artist`, `label`; first 40 versions, first 25 of a discography, first 25 marketplace search listings | 1 |
| Whatnot (`whatnot`) | `search`, `listing`, `shows`, `category_shows`, `show`, `categories`, `seller`, `seller_shop`, `seller_reviews`, `seller_search`; live-shopping marketplace, prices in the listing's own currency; `country` us (default), gb, ca, de, au, fr, nl or at on `search` and `listing`; first page of every list only (24 a page, a seller's shop 20); `listing` and `show` by `id` or `url`; `seller`, `seller_shop` and `seller_reviews` by `username` or `url` | 1; `search` and `listing` outside us 2 |
| Grailed (`grailed`) | `search`, `listing`, `similar`, `seller_sales`, `seller`, `seller_listings`, `designer`, `category`, `designers`, `categories`; one global storefront, prices in USD as shown by Grailed; `search` 40 a page up to page 25; `listing` and `similar` by `listing_id` or `url`; `seller` and `seller_listings` by `seller_id`, `listing_id` or `url`; `seller_sales` by `seller_id`, 25 rated sales a page; first 30 of a seller's listings, first 40 of a designer or category page | 1; `search` pages 6-25 2 to 5 by page band; `seller_listings` by `seller_id` 2 |
| Curtsy (`curtsy`) | `search`, `product`, `similar`, `brand`, `category`, `collection`, `closet`, `seller_reviews`, `brands`, `categories`, `suggestions`, `trending`; US listings in USD as shown by Curtsy, `price_with_fees` the price with Curtsy's buyer fee as shown by Curtsy; 24 listings a page up to page 100, no totals (`has_more`); `product` and `similar` by `id` or `url`; `collection` by `id` and `slug` or `url`; `closet` and `seller_reviews` by `seller_id`; sellers by id with public stats only; no sold listings | 1; `product` with `include_comments` 2 |
| Reverb (`reverb`) | `search`, `listing`, `product`, `product_listings`, `price_guide_search`, `price_guide`, `price_guide_transactions`, `price_guide_history`, `shop`, `shop_listings`, `seller_feedback`, `product_reviews`, `suggestions`, `brands`, `categories`; one global store priced for the buyer by `currency` (USD, GBP, EUR, JPY, AUD, CAD), `shipping_region` and `language`; `search` 60 a page up to page 166; `listing` by `id` or `url`; `product`, `product_listings`, `shop`, `shop_listings` and `seller_feedback` by `slug` or `url`; `product_reviews` by `product_id`, `slug` or `url`; Price Guide by `price_guide_id`, Reverb's estimated value as shown by Reverb; private shops by shop id and slug only | 1; `listing` 2 (1 sold or ended), `shop` and `seller_feedback` 2, `product_reviews` by `slug` or `url` 2 |
| Shopify stores (`shopify`) | `store`, `products`, `product`, `collections`, `collection_products`, `search`, `suggestions`, `recommendations`; any store built on Shopify by its bare `domain` (required first); `country` on every endpoint for one market, `market.currency` the currency the store answered in; `products` and `collections` up to 250 a page, `page` times `limit` at most 25,000; `product` by `handle` or `url`; `collection_products` in the store's order or one of 8 sorts; `search` up to page 100, no total; `suggestions` and `recommendations` up to 10; `recommendations` by `product_id` or `handle`; availability true or false only | 1 |
| Hot Topic + BoxLunch (`hottopic`) | `search`, `category`, `categories`, `product`, `suggestions`, `stores`, `store_stock`, `reviews`; `brand` hottopic (default) or boxlunch on every endpoint, ids per brand; US store, prices in USD as shown by Hot Topic / BoxLunch, promotions as the site's own text; `search` and `category` up to 120 a page with the site's six sorts and filters; `category` by `path`, `url` or `category_id`; `product`, `store_stock` and `reviews` by `pid` or `url`; `stores` and `store_stock` by `zip` or `latitude` and `longitude`; store availability without unit counts; the newest 8 reviews, never who wrote them | 1 |
| Spencer's + Spirit Halloween (`spencers`) | `search`, `category`, `categories`, `product`, `suggestions`, `stores`, `store_stock`, `reviews`; `brand` spencers (default) or spirithalloween on every endpoint, ids per brand; US store, prices in USD as shown by Spencer's / Spirit Halloween, promotions as the site's own text; `search` and `category` 24 or 48 a page with the site's six sorts, facet `filters` and `in_stock`; `category` by `path`, `url` or `category_id`; `product`, `store_stock` and `reviews` by `product_id` or `url`; `stores` by `zip`, `state` (with `city`) or `url`; `store_stock` by `zip` or `address`, exact units per variant at one store; Spirit Halloween stores are seasonal; reviews 6 a page up to page 10, never who wrote them | 1 |
| Party City (`partycity`) | `search`, `suggestions`, `product`, `collections`, `collection_products`, `pickup`, `stores`, `reviews`, `deals`; partycity.com, an online store (US only, USD) with pickup at franchise stores and Party City at Staples locations; prices and `compare_at_price` as shown by Party City, online availability without unit counts; `search` 24 a page, sorted by relevance or price, facet `filters` and `in_stock`; `product` and `reviews` by `handle` or `url`; `collection_products` by collection `handle`, default order up to 250 a page or one of 8 sorts (the site's own page, 36 when measured); `pickup` by `variant_id` or `handle` / `url` with `sku`, franchise stores with the site's own availability text, no unit counts or store prices; `stores` by `zip`, `state` (with `city`) or `url`; `reviews` first 5 only, never who wrote them; `deals` the site's current promotions as shown | 1 |
| Five Below (`fivebelow`) | `search`, `category`, `categories`, `product`, `store_stock`, `stores`, `store`, `suggestions`; fivebelow.com, US only, USD; prices as shown by Five Below and national (no store price), no was or compare-at price, `on_clearance` and `sticker` the site's own; `search` 24 a page in the site's order (no sort), total and facets; `category` by `path` or `url`, sorted `featured`, `best_seller`, `new_arrivals`, `price_asc` or `price_desc`; `categories` the category map; `product` by `slug` or `url`, every variant, Five Below's own average units sold over the past 7 / 14 days as given; `store_stock` by `slug` or `url` with `store_id`, `latitude` and `longitude` from `store`, exact units per SKU at that store and at the online ship center; `stores` by `state` (its cities), `state` and `city` or a directory `url`; `store` by `url` or `state`, `city` and `store_id`; `suggestions` up to 5 plus up to 5 searches the empty box shows | 1 |
| Family Dollar (`familydollar`) | `search`, `category`, `categories`, `product`, `online_stock`, `store_stock`, `stores`, `store`, `reviews`, `coupons`, `weekly_ad`; familydollar.com, US only, USD; prices as shown by Family Dollar, online prices from one national list, most items out of stock online while store stock differs; `search` 48 a page with five sorts and filters (`query` optional with `deals`); `category` by `dimension_id`, id or link; `product`, `online_stock` and `reviews` by `item_id` or `url`; `store_stock` by `item_id` or `url` with `store_id` (from `stores` or `store`), exact units on hand at that store, the store's list and promo price as given and ship-to-store lines; `stores` by `zip` (12 nearest); `store` by `url` or `slug`; `reviews` the 8 newest, never who wrote them; `coupons` as listed to a visitor who is not signed in; `weekly_ad` by `store_number` and `store_id`, regional prices | 1 |
| Office Depot (`officedepot`) | `search`, `category`, `product`, `reviews`, `suggestions`, `store`; officedepot.com (officemax.com is the same site), US only, USD; online prices as shown by Office Depot to a visitor who is not signed in, `regular_price` and the site's own savings figures as shown, business account contract prices not covered; `online_quantity` is online, not a store's stock; `search` 24 a page up to page 100, five sorts and up to 3 `filters` tokens from `facets`; `category` by id, path or `url` (brand pages and deals are refinements); `product` and `reviews` by `sku` or `url`; `reviews` the 4 newest plus the photo reviews, no paging, never who wrote them; `suggestions` 20 plus categories; `store` by store number; no store stock, store prices or store search | 1 |
| Quill (`quill`) | `search`, `category`, `deals`, `product`, `reviews`, `suggestions`; quill.com, US only, USD, online only (no stores); online prices, `was_price` and `percent_off_text` as shown by Quill to a visitor who is not signed in, Rewards+ member and business account prices not covered; `search` 24 a page up to page 100, five sorts and up to 5 `filters` tokens from `facets` (sent as is); `category` by path or `url` (`cbc`, `cbk`, `cbl`, `cbd` listings or a `cbu` department page); `deals` the first page of Hot Deals (up to 48), the deal price as shown on that page; `product` and `reviews` by `sku` or `url`; `reviews` 10 a page with four sorts, never who wrote them; `suggestions` keywords and top products | 1 |
| T.J. Maxx (`tjmaxx`) | `search`, `category`, `categories`, `product`, `reveal_brand`, `stores`, `store`; tjmaxx.tjx.com, US only, USD, online assortment only (no store prices, store stock or pickup); online prices, `original_price` and the Compare At price as shown by T.J. Maxx; `search` up to 180 a page up to page 200, six sorts and up to 8 `filters` ids from `facets` (sent as a list); `category` by path, N- id or `url` (clearance and new arrivals included); `categories` the main menu; `product` by `style_id` or `url` (optional `color_id`) with the exact units shown as available online per SKU; `reveal_brand` the brand behind a hidden-brand tile; `stores` the directory (US incl. Puerto Rico) by `state`, `city`, `zip` start and `features`, no distance search; `store` by `store_id` or `url` | 1 |
| Albertsons Companies banners (`albertsons`) | `product`, `department`, `categories`, `stores`, `weekly_ad`, `suggestions`; `banner` safeway (default), vons, pavilions, albertsons, jewelosco, acmemarkets, shaws, starmarket, tomthumb, randalls, carrsqc or haggen; US only, USD; prices as shown by the banner's site to a visitor who is not signed in, the promotion with its own label (Club Card, Member or Sale Price), text and end date; `product` by `product_id` or `url`, priced at the banner's default store (`store_id` in the answer); `department` by `department` or `url` with `store_id`, that store's carousels and aisles; `categories` the departments (with `store_id`, their ids); `stores` by `zip`, nearest first; `weekly_ad` the banner's default store's ad only (no `store_id`); `suggestions` by `query`; no keyword search, deals listings or coupons | 1 |
| Skate Warehouse (`skatewarehouse`) | `search`, `category`, `product`, `reviews`, `brands`, `categories`; skatewarehouse.com, US only, USD, online only (no store prices or store stock); online prices and the struck-through MSRP as shown by Skate Warehouse; `search` 20, 50 or 100 a page up to page 200, five sorts and up to 8 `filters` as `{facet, value}` objects from `facets` (sent unchanged); `category` by code, category page or `url` (optional `product_type`); `product` by `code` or `url` (optional `color`) with every SKU's price, GTIN-13 and the stock text as shown (`in_stock_units` only for a plain number); `reviews` by `code` or `url`, every review in one answer, no reviewer names; `brands` the brands page; `categories` the menu | 1 |
| Books-A-Million (`booksamillion`) | `search`, `deals`, `product`, `store_stock`, `stores`, `lists`, `reviews`; booksamillion.com, US only, USD; prices as shown by Books-A-Million (online, in-store, Millionaire's Club and retail, with the site's own savings; online and in-store prices can differ); `search` 20 a page up to page 500, five sorts, up to 6 `filters` as `{facet, value}` objects from `facets` (sent unchanged) and `in_stores_only`, the site's total capped at 10,000 (`total_capped`); `deals` the Bargains product type; `product` by `id`, `isbn` or `url`; `store_stock` exact `units_on_hand` per store within 50 miles of a `zip` (the locator lists at most 5 stores); `stores` near a `zip`; `lists` by `list` or `url`; `reviews` 10 a page, no reviewer names | 1 |
| Disney Store (`disneystore`) | `search`, `listing`, `product`, `availability`, `suggestions`, `reviews`, `categories`; disneystore.com, US only, USD (`country` `us`); prices and was prices as shown by Disney Store; `search` and `listing` (by `path` or `url`) up to 48 a page, four sorts, `on_sale`, `min_price` / `max_price` and up to 6 `filters` as a dict of name to value or list of values from `facets` (sent unchanged), `redirected_to` when the site sends a keyword or path to another listing; `product` by `pid` or `url` with every size and color; `availability` by `pid` or `url` (`options` for a master id): price, was price, sale end date and stock flags (no unit counts); `suggestions` by `query`; `reviews` the newest up to 8, no reviewer names; `categories` the menu | 1 |
| Build-A-Bear (`buildabear`) | `search`, `listing`, `product`, `stores`, `store_availability`, `suggestions`, `categories`; buildabear.com, the US store, USD (`country` `us`); prices and was prices as shown by Build-A-Bear; `search` and `listing` (by `path` or `url`) up to 48 a page, six sorts, `min_price` / `max_price` and up to 8 `filters` as a dict of the site's refinement ids to a value or list of values from `facets` (sent unchanged), `redirected_to` when the site sends a keyword to a listing; `product` by `pid` (keep the leading zeros) or `url` with pickup flags, promotions and the parts of a gift set; `stores` near a `zip` or `latitude` / `longitude` (15, 30 or 50 miles; Canadian workshops listed with their country); `store_availability` yes or no per nearby workshop (no unit counts); `suggestions` by `query`; `categories` the menu; reviews are not available | 1 |
| Hallmark (`hallmark`) | `search`, `listing`, `product`, `stores`, `store_availability`, `reviews`, `suggestions`, `categories`; hallmark.com, the US store, USD (`country` `us`); prices, was prices and the site's own discount percent as shown by Hallmark; `search` and `listing` (by `path` or `url`) up to 99 a page, eight sorts, `min_price` / `max_price` and up to 8 `filters` as a dict of the site's refinement ids to a plain-text value or list of values from `facets` (sent unchanged), `redirected_to` when the site sends a keyword to a listing; `units_available_online` is the site's own online unit count; `product` by `pid` (item number) or `url`; `stores` near a `zip` or `latitude` / `longitude`, 8 a page, the site's own 120-mile radius; `store_availability` each nearby store's status as shown (no unit counts); `reviews` 4 a page, four sorts, no reviewer names; `suggestions` by `query`; `categories` the menu; no member prices | 1 |
| Entertainment Earth (`entertainmentearth`) | `search`, `listing`, `product`, `categories`, `deals`, `drop_zone`, `suggestions`; entertainmentearth.com, the US store, USD (`country` `us`); prices and was prices as shown by Entertainment Earth; `search` and `listing` (by `path` or `url`) 60, 99 or 198 a page, seven sorts, `availability` (`in_stock` / `pre_order`) and up to 8 `filters` as a dict of facet names to a plain-text value or list of values from `facets` (sent unchanged; `applied_filters` is the site's own echo), `landing_page` when the site sends a keyword to a landing page; `arrival_month` is the pre-order month and year as shown (never a day); `product` by `sku` (item number) or `url` with UPC, studio, age, country of origin and package size, no reviews; `categories` the A-Z pages by `kind` and `letter` with counts; `deals` the deals page or `section` `not_mint`; `drop_zone` the launch calendar (date and time as shown, no year); `suggestions` by `query` | 1 |
| Journeys (`journeys`) | `search`, `category`, `brand`, `product`, `store_stock`, `stores`, `store`, `suggestions`, `reviews`; journeys.com with Journeys Kidz (`kidz`), the US store, USD (`country` `us`); prices and list prices as shown by Journeys with the site's own `on_sale` flag; `quantity` and `times_bought` are the site's own figures as given; `search`, `category` (by `path` or `url`) and `brand` (by `brand` slug or `url`) 48 a page, five sorts and up to 8 `filters` as a dict of facet names to a plain-text value or list of values from `facets` (sent unchanged; no commas inside a value; `applied_filters` is the site's own echo); `product` by `handle` or `url` with every size's SKU, UPC and the site's own unit figures; `store_stock` by `handle` or `url`, `size` and `zip`: exact units per nearby store (Puerto Rico, Hawaii and Alaska stores left out by the site); `stores` by `state`; `store` by `slug` or `url`; `suggestions` by `query`; `reviews` the rollup and the 5 newest only, no reviewer names | 1 |
| PacSun (`pacsun`) | `search`, `category`, `brand`, `sale`, `product`, `store_stock`, `stores`, `store`, `suggestions`; pacsun.com, the US store, USD (`country` `us`); prices, list prices, promotion lines and badges as shown by PacSun with the site's own `on_sale` flag and `likes` count; `search`, `category` (by `path` or `url`), `brand` (by `brand` slug, optional `department`) and `sale` (optional `department`) up to 48 a page, five sorts and up to 6 `filters` as a dict of refinement ids to a plain-text value or list of values from `facets` (sent unchanged; no `\|` inside a value; `applied_filters` is the site's echo); `product` by `pid` or `url` with every size's variant id and stock words; `store_stock` by `zip` with `sku`, or `pid` / `url` and `size`: the site's pickup status per nearby store, never a count; `stores` by `zip` or `latitude` / `longitude` with `radius`; `store` by `slug` or `url`; `suggestions` by `query`; no reviews | 1 |
| Rack Room Shoes (`rackroomshoes`) | `search`, `category`, `sale`, `brand`, `product`, `stores`, `store_stock`, `reviews`; rackroomshoes.com with Off Broadway Shoe Warehouse, one US store, USD (`country` `us`); prices and compare prices as shown by Rack Room Shoes (null with `price_visible` false when the site shows "See Price in Cart"); `search`, `category` (by `code` or `url`), `sale` and `brand` (by `brand` code) 30 or 90 a page, seven sorts and `filters` as a dict of facet names to a plain-text value or list of values from `facets` (sent unchanged; `applied_filters` is what the site applied), up to 1,000 items a grid; `product` by `code` or `url` with every size's 12-digit `variant_code` and UPC; `stores` by `zip` or `latitude` / `longitude` with each store's banner; `store_stock` by `variant` with one `store` or a `zip` and `max_stores`: the site's own stock level and status per store; `reviews` the rollup and the 10 newest only, no reviewer names | 1; `store_stock` by `zip` ceil((N + 1) / 5) for N stores |
| Scheels (`scheels`) | `search`, `category`, `brand`, `product`, `store_stock`, `stores`, `reviews`, `suggestions`; scheels.com, one US store, USD (`country` `us`); prices and regular prices as shown by Scheels; `search`, `category` (by `slug` or `url`, optional `brand`) and `brand` (by `brand`, optional `category`) the first 24 items of a grid only, four sorts and `on_sale` (no other filters); `product` by `product_id`, `sku` or `url` with every variant's SKU, UPC and the site's exact `online_units`; `store_stock` the site's exact units of each variant per Scheels store, by `sku`, `store`, `state` or nearest a `zip`; `stores` every store, by `state` or nearest a `zip`; `reviews` the rollup and up to 63 reviews, no reviewer names; `suggestions` the search box's terms and products | 1 each |
| Blain's Farm & Fleet (`farmandfleet`) | `search`, `category`, `deals`, `product`, `store_stock`, `stores`; farmandfleet.com, one US store, USD (`country` `us`); prices as shown by Blain's Farm & Fleet with the site's own `price_label` (a price the site hides on the page is never returned: `price_hidden`, `map_safe_price`); `search`, `category` (by `slug` or `url`) and `deals` (by `offer`: `clearance`, `on_sale`, `rewards_offer`, `special_offer`, `free_shipping`) 60 a page, six sorts and `filters` as a dict of `facets[].param` to a plain-text value or list of values from `facets` (sent unchanged); `product` by `blain_number` or `url` with Blain's exact online units, variants, up to the 10 newest reviews and the site's own popularity figures as shown; `store_stock` by `store` with `blain_number`, `url` or `query`: Blain's exact units on hand, pickup units and the aisle at that store; `stores` every store, by `state` or nearest a `zip` | 2 each |
| TackleDirect (`tackledirect`) | `search`, `product`, `product_group`, `reviews`, `suggestions`; tackledirect.com, one US online store, USD (`country` `us`); prices, MSRP and Was prices as shown by TackleDirect with the site's own `price_label` and "% Off" text (Scavio computes no saving); `search` 50 a page (page 1 shows 49), seven sorts and `filters` as a dict of `facets[].param` to a plain-text value, a list of values or a range (`"low-high"` or `{low, high}`) from `facets`, `query` optional with `filters`; sale items are a filter, no category endpoint; `product` by `url` or `sku` with UPC, MPN, GTIN, stock flags and the site's stock words, no unit counts; `product_group` by `url`: each model's SKU, price and availability; `reviews` by `url`: the rollup and the first 10 reviews only, no reviewer names; `suggestions` the search box's terms; members-only items and member prices never returned | 1 each |
| adidas (`adidas`) | `search`, `category`, `deals`, `product`, `availability`, `reviews`, `stores`, `store_stock`; adidas.com, the US store, USD (`country` `us`); prices as shown by adidas (standard price, sale price and the site's own sale percentage; Scavio computes no saving; member and app-only prices never returned as a price); `search`, `category` (by `path` or `url`) and `deals` (the Sale page) 48 a page, the site's sorts and `filters` as a dict of `facets[].options[].param` to a value or list of values from `facets`; `product` by `article` or `url` with every size's SKU and GTIN and the site's launch flags; `availability` adidas' own online units per size, exact below 15, `online_units_text` "15+" with `online_units_capped` at the site's cap; `reviews` by `model`, 1 to 10 a call with `offset` paging, no reviewer names; `stores` up to 20 nearest a `zip` or a point; `store_stock` by `store_id` and `sku`: adidas' exact units of one size at one store | 2 each |
| Coach (`coach`) | `search`, `category`, `categories`, `product`, `inventory`, `store_stock`, `stores`, `reviews`, `suggestions`; `brand` `coach` (coach.com, the default) or `katespadeoutlet` (katespadeoutlet.com, US); Coach US on every endpoint, Canada (`ca`, `en` or `fr`, CAD) and Australia (`au`, AUD) on `search`, `product` and `inventory` only; prices as shown by the brand's site (`list_price` the comparable price it shows, `discount_percent` its own percentage; Scavio computes no saving; member and early-access prices never returned as a price); `search` 16 a page and `category` (by `path` or `url`) up to 48 a page, the site's sorts and `filters` as a dict of `facets[].id` to a value or list of values from `facets`; `categories` the store's navigation; `product` by `id` or `url` with every color and every variant's UPC; `inventory` the site's exact online units per color and size; `store_stock` the site's exact units of one variant at the stores near a US `zip`, 5 a page; `stores` within `radius` miles of a `zip`; `reviews` by `upc`, up to 100 a call with `offset` paging, no reviewer names; `suggestions` the search box's products and categories | 1 each with `brand` `coach`, 2 each with `katespadeoutlet` |
| Crocs (`crocs`) | `search`, `category`, `product`; crocs.com (`country` `us`, the default) and the stores `ca` (`en` or `fr`), `gb`, `de`, `fr`, `nl`, `fi`, `eu`, `jp`, `kr`, `au` and `sg`, each in its own currency and language, on `search` and `product`; `category` US only; prices as shown by Crocs (Scavio computes no saving); `search` and `category` (by `path` or `url`) 24 a page, up to 42 pages, the site's sorts, `filters` as a dict of `facets[].id` to a value or list of values from `facets`, and `price_min` / `price_max`; `product` by `id` or `url` (optional `color`) with every color and size, each variant's UPC and Crocs' own exact online units (none for Jibbitz charms) | 1 each |
| On (`onrunning`) | `search`, `category`, `product`, `stores`; on.com, the On running brand's own store; `product` in `us` (the default), `de`, `jp`, `gb`, `ca` (French), `kr` and `au`, each in its own currency and language (color and style names stay in English); `search`, `category` and `stores` US only; prices as shown by On (Scavio computes no saving; members-only items keep only the shown price, early-access and app-only items return none); `search` is the site's search box: top 6 products, its total count and up to 8 suggested searches, no paging, sort or filters; `category` (by `path` or `url`, or neither for the whole shop) 55 a page, up to 18 pages, the site's four sorts and `filters` as a dict of `facets[].id` to one value from `facets` (no facet counts); `product` by `path` or `url` with every color and every size's EAN and On's own exact online units; `stores` On's own stores worldwide by `region`, `city` or `query`, no phone numbers; timeout raised to at least 180s on `search` and `category` | 1 each |
| Under Armour (`underarmour`) | `search`, `product`, `reviews`, `stores`, `store`; underarmour.com, the brand's own store; `search` and `product` in `us` (the default) and `de` (Germany, EUR, in German); `reviews`, `stores` and `store` US only; prices as shown by Under Armour (Scavio computes no saving; members-only items and colors and exclusive SKUs carry no price); `search` 24 a page, up to 100 pages, the site's facets with counts, on the US store the sorts `now_trending` and `price_low_high` and `filters` as a dict of `facets[].id` to one value, up to 3 (the German store: its default order only, no sorts or filters); no category pages; `product` by `path` or `url` with every SKU's UPC and Under Armour's own exact online units; `reviews` the first 10 reviews with the site's totals; `stores` the directory or one `region`; `store` by `store_id` or `url` with the store's published phone and hours; no store stock; timeout raised to at least 180s on `search` | 1 each |
| YETI (`yeti`) | `search`, `category`, `product`, `variant`, `suggestions`, `reviews`, `stores`; yeti.com and yeti.ca, the brand's own store; `search`, `category`, `product`, `variant` and `suggestions` in `us` (the default, USD, `language` `en` or `es`) and `ca` (CAD, `language` `en` or `fr`); `reviews` and `stores` US only; prices as shown by YETI (Scavio computes no saving; members-only items carry no price); `search` and `category` 32 a page, up to 60 pages, the site's 5 sorts and its facets with counts, `filters` as a dict of `facets[].id` to a value or a list, up to 6, plus `min_price` / `max_price`; `product` by `pid` or `url` with every color and size; `variant` by `variant_id` or `master_id` with `color` / `size`: UPC and the site's own stock status, no unit counts; `suggestions` related searches and top products; `reviews` the newest 8 with the site's totals; `stores` YETI's own stores or one `store_id` with its published phone and hours; timeout raised to at least 180s on `search`, `category` and `reviews` | 1 each |
| ChatGPT | `prompt` | 5 per answered prompt |
| Gemini | `prompt` | 5 per answered prompt |
| Company (`company`) | `enrich` | 10 from a `url`, 20 from a `place_id` (1 when the listing has no readable website); unreachable site free |
| Extract (core, callable) | `client.extract(url)`, `extract.map`, `extract.crawl`, `extract.crawl_status`, `extract.cancel_crawl`, `extract.batch`, `extract.batch_status`, `extract.cancel_batch` | `extract`: 1 for `mode="normal"` or `"advanced"`, 2 for `"ultra"`, only on success. `map`: 1 on normal. `crawl` / `batch`: that same price per successful page. Status and cancel: free |

Every method's full parameter list is available inline in your editor (typed
keyword arguments with docstrings). See the [API docs](https://scavio.dev/docs?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
for field-level details.

### Changed in 0.122.0

- **New namespace** (sync and async), 8 endpoints: `goat` (GOAT, the sneaker
  and apparel marketplace: search, product, prices, sales, brands,
  categories, related, countries; 1 credit, `product` 2, `countries` 0). Size
  prices per size, shoe condition and box condition as shown by GOAT in the
  market currency chosen by `country` and `currency`; recent sales in US
  dollars in every market. The request timeout is raised to at least 120s on
  every new endpoint. No other method changed.
- **New namespace** (sync and async), 6 endpoints: `stockx` (StockX, US
  market: search, product, market, category, brand, filters; 2 credits,
  `market` 4 by `url_key` or `url` alone). Lowest ask, highest bid, last sale,
  asks per shipping speed and the annual, 90-day and 72-hour figures per size
  as shown by StockX. The request timeout is raised to at least 180s on every
  `stockx` endpoint. No other method changed.
- **New namespace** (sync and async), 7 endpoints: `ssense` (SSENSE, 36
  storefront countries: search, product, designer, category, sale, designers,
  categories; 1 credit each). Price, regular price, sale price,
  `price_source` and `final_sale` as shown by SSENSE in the market currency,
  stock per size and garment measurements. The request timeout is raised to
  at least 180s on every `ssense` endpoint. No other method changed.
- **New namespace** (sync and async), 10 endpoints: `vestiaire`
  (Vestiaire Collective, the pre-owned luxury fashion marketplace: search,
  sold, product, seller, seller_listings, brands, brand, categories,
  category, suggestions; 1 credit, `category` by `path` 2). Prices as shown
  by Vestiaire Collective for the buyer country, currency and language
  chosen per call; `original_price` is the seller's own earlier price. The
  request timeout is raised to at least 120s on every `vestiaire` endpoint.
  No other method changed.
- **New namespace** (sync and async), 10 endpoints: `ebid` (eBid, the online
  auction and fixed-price marketplace on 23 country sites and the eu hub:
  search, completed, listing, categories, seller, seller_feedback,
  seller_listings, store, stores, home; 1 credit each). Prices as shown by
  eBid in the seller's currency with eBid's own estimate in the site
  currency; `completed` returns ended listings, which are not necessarily
  sold. The request timeout is raised to at least 180s on every `ebid`
  endpoint. No other method changed.
- **New namespace** (sync and async), 10 endpoints: `bonanza` (Bonanza, the
  US fixed-price marketplace: search, sold, filters, listing, categories,
  category, booth, seller_feedback, suggestions, deals; 1 credit, `listing`
  with `include_description` and `booth` with `include_profile` 2). Prices
  in USD as shown by Bonanza, with Bonanza's own conversion when another
  `currency` is asked; `sold` returns listings sold within the last year
  with no sale dates. The request timeout is raised to at least 180s on
  every `bonanza` endpoint. No other method changed.
- **New namespace** (sync and async), 10 endpoints: `discogs` (Discogs, the
  music database and record marketplace: search, release, master,
  release_listings, listing, marketplace_search, artist, label, seller,
  seller_feedback; 1 credit each). Values as shown by Discogs: a release's
  Statistics box (last sold date, lowest / median / highest sold), offers
  in the seller's currency with Discogs' USD figure; the first 40 versions
  of a master, the first 25 of a discography and the first 25 marketplace
  search listings. The request timeout is raised to at least 180s on every
  `discogs` endpoint. No other method changed.
- **New namespace** (sync and async), 10 endpoints: `whatnot` (Whatnot, the
  live-shopping marketplace: search, listing, shows, category_shows, show,
  categories, seller, seller_shop, seller_reviews, seller_search; 1 credit
  each, search and listing with a `country` other than us 2). Prices in the
  listing's own currency as shown by Whatnot; the first page of every list
  only (Whatnot has no page parameter); display name and bio for business
  sellers only; seller reviews without reviewer names. The request timeout
  is raised to at least 180s on every `whatnot` endpoint. No other method
  changed.
- **New namespace** (sync and async), 10 endpoints: `grailed` (Grailed, the
  menswear and womenswear resale marketplace: search, listing, similar,
  seller_sales, seller, seller_listings, designer, category, designers,
  categories; 1 credit, search pages 6-25 2 to 5 by page band,
  seller_listings by seller_id 2). Prices in US dollars as shown by
  Grailed; sold prices on a listing and on a seller's rated sales as shown
  by Grailed, never who left a rating; the first 30 of a seller's listings
  and the first 40 of a designer or category page. The request timeout is
  raised to at least 180s on every `grailed` endpoint. No other method
  changed.
- **New namespace** (sync and async), 12 endpoints: `curtsy` (Curtsy, the
  US women's clothing resale app: search, product, similar, brand,
  category, collection, closet, seller_reviews, brands, categories,
  suggestions, trending; 1 credit, product with include_comments 2).
  Prices in US dollars as shown by Curtsy; `price_with_fees` is the price
  with Curtsy's buyer fee as shown by Curtsy. Listings for sale only, no
  totals (`has_more`); sellers by id with their public closet stats only,
  never who wrote a review or a comment. The request timeout is raised to
  at least 180s on every `curtsy` endpoint. No other method changed.
- **New namespace** (sync and async), 15 endpoints: `reverb` (Reverb, the
  music gear marketplace: search, listing, product, product_listings,
  price_guide_search, price_guide, price_guide_transactions,
  price_guide_history, shop, shop_listings, seller_feedback,
  product_reviews, suggestions, brands, categories; 1 credit, `listing` 2
  (1 sold or ended), `shop` and `seller_feedback` 2, `product_reviews` by
  `slug` or `url` 2). Prices, shipping and totals as shown by Reverb for
  the `currency`, `shipping_region` and `language` sent; Price Guide
  values are Reverb's estimated value as shown by Reverb; private shops by
  shop id and storefront slug only, never who left feedback or a review.
  The request timeout is raised to at least 180s on every `reverb`
  endpoint. No other method changed.
- **New namespace** (sync and async), 8 endpoints: `shopify` (any store
  built on Shopify, by its `domain`: store, products, product,
  collections, collection_products, search, suggestions,
  recommendations; 1 credit each). Prices and compare-at prices as shown
  by the store, in the currency the store answered in for `country`;
  availability true or false only. Not affiliated with Shopify. The
  request timeout is raised to at least 180s on every `shopify`
  endpoint. No other method changed.
- **New namespace** (sync and async), 8 endpoints: `hottopic` (Hot Topic
  and BoxLunch, `brand` hottopic or boxlunch: search, category,
  categories, product, suggestions, stores, store_stock, reviews; 1
  credit each). US store, prices in USD as shown by Hot Topic / BoxLunch,
  promotions as the site's own text; store availability without unit
  counts; reviews never name who wrote them. The request timeout is
  raised to at least 180s on every `hottopic` endpoint. No other method
  changed.
- **New namespace** (sync and async), 8 endpoints: `spencers`
  (Spencer's and Spirit Halloween, `brand` spencers or spirithalloween:
  search, category, categories, product, suggestions, stores,
  store_stock, reviews; 1 credit each). US store, prices in USD as shown
  by Spencer's / Spirit Halloween, promotions as the site's own text;
  store pickup with exact units per variant at one store; Spirit
  Halloween stores are seasonal; reviews never name who wrote them. The
  request timeout is raised to at least 180s on every `spencers`
  endpoint. No other method changed.
- **New namespace** (sync and async), 9 endpoints: `partycity` (Party
  City: search, suggestions, product, collections, collection_products,
  pickup, stores, reviews, deals; 1 credit each). partycity.com, an
  online store (US only, USD) with pickup at franchise stores and Party
  City at Staples locations; prices and `compare_at_price` as shown by
  Party City; store pickup without unit counts or store prices; reviews
  never name who wrote them. The request timeout is raised to at least
  180s on every `partycity` endpoint. No other method changed.
- **New namespace** (sync and async), 8 endpoints: `fivebelow` (Five
  Below: search, category, categories, product, store_stock, stores,
  store, suggestions; 1 credit each). fivebelow.com, US only, USD;
  prices as shown by Five Below and national; exact units per SKU at
  one store and at the online ship center via `stores` -> `store` ->
  `store_stock` (the store's `store_id`, `latitude` and `longitude`);
  `avg_units_sold_past_7_days` / `avg_units_sold_past_14_days` are Five
  Below's own published figures, as given by the site.
  The request timeout is raised to at least 180s on every `fivebelow`
  endpoint. No other method changed.
- **New namespace** (sync and async), 11 endpoints: `familydollar`
  (Family Dollar: search, category, categories, product, online_stock,
  store_stock, stores, store, reviews, coupons, weekly_ad; 1 credit
  each). familydollar.com, US only, USD; prices as shown by Family
  Dollar (online prices from one national list); exact units on hand at
  one store via `stores` -> `store_stock` (the store's `store_id`); the
  weekly ad needs `store_number` and `store_id` together and its prices
  are regional. The request timeout is raised to at least 180s on every
  `familydollar` endpoint. No other method changed.
- **New namespace** (sync and async), 6 endpoints: `officedepot` (Office
  Depot: search, category, product, reviews, suggestions, store; 1
  credit each). officedepot.com, where Office Depot and OfficeMax share
  one online store; US only, USD; online prices as shown by Office Depot
  to a visitor who is not signed in; one store by store number (no store
  stock, store prices or store search). The request timeout is raised
  to at least 180s on every `officedepot` endpoint. No other method
  changed.
- **New namespace** (sync and async), 6 endpoints: `quill` (Quill:
  search, category, deals, product, reviews, suggestions; 1 credit
  each). quill.com, US only, USD, online only; online prices as shown
  by Quill to a visitor who is not signed in; `deals` is the first page
  of Hot Deals; reviews 10 a page. The request timeout is raised to at
  least 180s on every `quill` endpoint. No other method changed.
- **New namespace** (sync and async), 7 endpoints: `tjmaxx` (T.J. Maxx:
  search, category, categories, product, reveal_brand, stores, store;
  1 credit each). tjmaxx.tjx.com, US only, USD, online assortment only;
  online prices, original prices and the Compare At price as shown by
  T.J. Maxx; the exact units shown as available online per SKU; the
  store directory (US incl. Puerto Rico) without distance search. The
  request timeout is raised to at least 180s on every `tjmaxx`
  endpoint. No other method changed.
- **New namespace** (sync and async), 6 endpoints: `albertsons`
  (Albertsons Companies banners: product, department, categories,
  stores, weekly_ad, suggestions; 1 credit each). `banner` picks one of
  12 banners (safeway default, vons, pavilions, albertsons, jewelosco,
  acmemarkets, shaws, starmarket, tomthumb, randalls, carrsqc,
  haggen). US only, USD; prices as each banner's site shows them, with
  the promotion's own label, text and end date; `product` and
  `weekly_ad` answer for the banner's default store; `department`
  takes a `store_id`. No keyword search, deals listings or coupons.
  The request timeout is raised to at least 180s on every `albertsons`
  endpoint. No other method changed.
- **New namespace** (sync and async), 6 endpoints: `skatewarehouse`
  (Skate Warehouse: search, category, product, reviews, brands,
  categories; 1 credit each). skatewarehouse.com, US only, USD, online
  only; prices and the struck-through MSRP as shown by Skate Warehouse;
  `filters` are `{facet, value}` objects sent unchanged; per-SKU price,
  GTIN-13 and stock text exactly as shown ("Yes", a number or "6+");
  reviews never name who wrote them. The request timeout is raised to
  at least 180s on every `skatewarehouse` endpoint. No other method
  changed.
- **New namespace** (sync and async), 7 endpoints: `booksamillion`
  (Books-A-Million: search, deals, product, store_stock, stores, lists,
  reviews; 1 credit each). booksamillion.com, US only, USD; prices and
  the site's own savings as shown by Books-A-Million (online, in-store,
  Millionaire's Club and retail); `filters` are `{facet, value}` objects
  sent unchanged; `store_stock` gives the exact copies on hand per store
  near a ZIP; reviews never name who wrote them. The request timeout is
  raised to at least 180s on every `booksamillion` endpoint. No other
  method changed.
- **New namespace** (sync and async), 7 endpoints: `disneystore`
  (Disney Store: search, listing, product, availability, suggestions,
  reviews, categories; 1 credit each). disneystore.com, US only, USD;
  prices and was prices as shown by Disney Store; `filters` is a dict of
  filter name to a value or a list of values, sent unchanged (a value
  with a comma stays one value); `availability` gives stock flags only
  (no unit counts); `reviews` gives the newest reviews, up to 8, and
  never names who wrote them. The request timeout is raised to at least
  180s on every `disneystore` endpoint. No other method changed.
- **New namespace** (sync and async), 7 endpoints: `buildabear`
  (Build-A-Bear: search, listing, product, stores, store_availability,
  suggestions, categories; 1 credit each). buildabear.com, the US store,
  USD; prices and was prices as shown by Build-A-Bear; `filters` is a
  dict of the site's refinement ids (from `facets`) to a value or a list
  of values, sent unchanged (a value with a comma stays one value);
  `store_availability` gives yes or no per nearby workshop (no unit
  counts); reviews are not available. The request timeout is raised to
  at least 180s on every `buildabear` endpoint. No other method changed.
- **New namespace** (sync and async), 8 endpoints: `hallmark`
  (Hallmark: search, listing, product, stores, store_availability,
  reviews, suggestions, categories; 1 credit each). hallmark.com, the
  US store, USD; prices, was prices and the site's own discount percent
  as shown by Hallmark; `filters` is a dict of the site's refinement ids
  (from `facets`) to a plain-text value or a list of values, sent
  unchanged (a value with a comma stays one value);
  `units_available_online` is the site's own online figure;
  `store_availability` gives each nearby store's status as shown (no
  unit counts); `reviews` never names who wrote them. The request
  timeout is raised to at least 180s on every `hallmark` endpoint. No
  other method changed.
- **New namespace** (sync and async), 7 endpoints: `entertainmentearth`
  (Entertainment Earth: search, listing, product, categories, deals,
  drop_zone, suggestions; 1 credit each). entertainmentearth.com, the
  US store, USD; prices and was prices as shown by Entertainment Earth;
  `filters` is a dict of facet names (from `facets`) to a plain-text
  value or a list of values, sent unchanged (a value with a comma stays
  one value); `arrival_month` is the pre-order month and year as shown;
  `deals` covers the deals page and the Not Mint listing; `drop_zone`
  is the site's launch calendar. The request timeout is raised to at
  least 180s on every `entertainmentearth` endpoint. No other method
  changed.
- **New namespace** (sync and async), 9 endpoints: `journeys`
  (Journeys and Journeys Kidz: search, category, brand, product,
  store_stock, stores, store, suggestions, reviews; 1 credit each).
  journeys.com, the US store, USD; prices and list prices as shown by
  Journeys; `quantity` and `times_bought` are the site's own figures as
  given; `filters` is a dict of facet names (from `facets`) to a
  plain-text value or a list of values, sent unchanged (a value may not
  contain a comma: send a list); `store_stock` gives the exact units of
  one size at the stores near a US ZIP code; `reviews` returns the
  rollup and the 5 newest reviews only. The request timeout is raised
  to at least 180s on `search`, `category`, `brand`, `store_stock`,
  `suggestions` and `reviews`. No other method changed.
- **New namespace** (sync and async), 9 endpoints: `pacsun` (PacSun:
  search, category, brand, sale, product, store_stock, stores, store,
  suggestions; 1 credit each). pacsun.com, the US store, USD; prices,
  list prices, promotion lines and badges as shown by PacSun; `filters`
  is a dict of refinement ids (from `facets`) to a plain-text value or a
  list of values, sent unchanged; `store_stock` gives the site's own
  pickup status of one size at the stores near a US ZIP code (a status,
  never a count). The request timeout is raised to at least 180s on
  `category`, `brand`, `product` and `store_stock`. No other method
  changed.
- **New namespace** (sync and async), 8 endpoints: `rackroomshoes`
  (Rack Room Shoes and Off Broadway Shoe Warehouse: search, category,
  sale, brand, product, stores, store_stock, reviews; 1 credit each,
  `store_stock` by `zip` ceil((N + 1) / 5) for N stores checked).
  rackroomshoes.com, one US store, USD; prices and compare prices as
  shown by Rack Room Shoes; `filters` is a dict of facet names (from
  `facets`) to a plain-text value or a list of values, sent unchanged;
  `store_stock` gives the site's own stock level and status of one size
  at one store or at the stores nearest a US ZIP code; `reviews`
  returns the rollup and the 10 newest reviews only. The request
  timeout is raised to at least 180s on `search`, `category`, `sale`,
  `brand`, `store_stock` and `reviews`. No other method changed.
- **New namespace** (sync and async), 8 endpoints: `scheels` (Scheels:
  search, category, brand, product, store_stock, stores, reviews,
  suggestions; 1 credit each). scheels.com, one US store, USD; prices
  and regular prices as shown by Scheels; `search`, `category` and
  `brand` return the first 24 items of a grid only, with four sorts and
  `on_sale` (no `page`, no other filters); `product` gives every
  variant with the site's exact online units; `store_stock` gives the
  site's exact units of each variant at each Scheels store; `reviews`
  returns the rollup and up to 63 reviews, with no paging. The request
  timeout is raised to at least 180s on `search`, `category`, `brand`,
  `reviews` and `suggestions`. No other method changed.
- **New namespace** (sync and async), 6 endpoints: `farmandfleet`
  (Blain's Farm & Fleet: search, category, deals, product,
  store_stock, stores; 2 credits each). farmandfleet.com, one US
  store, USD; prices as shown by Blain's Farm & Fleet; `search`,
  `category` and `deals` return 60 items a page with six sorts and
  the site's own `filters`; `product` gives Blain's exact online
  units, variants and up to the 10 newest reviews; `store_stock` gives
  Blain's exact units on hand and the aisle at one store, for one item
  or a search's items. Every method keeps the client's own timeout. No
  other method changed.
- **New namespace** (sync and async), 5 endpoints: `tackledirect`
  (TackleDirect: search, product, product_group, reviews, suggestions;
  1 credit each). tackledirect.com, one US online store, USD; prices as
  shown by TackleDirect; `search` returns 50 items a page with seven
  sorts and the site's own `filters` (values, lists or ranges; the
  items on sale are a filter); `product` by link or SKU gives the
  site's own price label, Was price and stock flags (no unit counts);
  `product_group` lists each model of a group page; `reviews` returns
  the rollup and the first 10 reviews only. The request timeout is
  raised to at least 180s on `product_group`; every other method keeps
  the client's own timeout. No other method changed.
- **New namespace** (sync and async), 8 endpoints: `adidas` (adidas:
  search, category, deals, product, availability, reviews, stores,
  store_stock; 2 credits each). adidas.com, the US store, USD; prices
  as shown by adidas; `search`, `category` and `deals` (the Sale page)
  return 48 items a page with the site's sorts and its own `filters`;
  `product` gives every size's SKU and GTIN; `availability` gives
  adidas' own online units per size (exact below 15, "15+" with
  `online_units_capped` at the site's cap); `reviews` pages a model's
  reviews 10 at a time; `stores` lists the nearest adidas stores;
  `store_stock` gives adidas' exact units of one size at one store.
  Every method keeps the client's own timeout. No other method changed.
- **New namespace** (sync and async), 9 endpoints: `coach` (Coach and
  Kate Spade Outlet: search, category, categories, product, inventory,
  store_stock, stores, reviews, suggestions; 1 credit per call with
  `brand` `coach`, the default, 2 with `brand` `katespadeoutlet`).
  coach.com in the US, plus Canada (English or French) and Australia
  on `search`, `product` and `inventory`; katespadeoutlet.com in the
  US. Prices as shown by the brand's site; `search` and `category`
  return the site's sorts and its own `filters`; `inventory` gives the
  site's exact online units per color and size; `store_stock` gives
  its exact units of one variant at the stores near a US ZIP code;
  `reviews` pages a style's reviews up to 100 at a time. Every method
  keeps the client's own timeout. No other method changed.
- **New namespace** (sync and async), 3 endpoints: `crocs` (Crocs:
  search, category, product; 1 credit each). crocs.com plus the stores in
  Canada (English or French), the UK, Germany, France, the Netherlands,
  Finland, the pan-European store, Japan, Korea, Australia and Singapore
  on `search` and `product`, each in its own currency and language;
  `category` on crocs.com. Prices as shown by Crocs; `search` and
  `category` return the site's sorts, its own `filters` and a price
  range; `product` gives every color and size with Crocs' own exact
  online units. Every method keeps the client's own timeout. No other
  method changed.
- **New namespace** (sync and async), 4 endpoints: `onrunning` (On:
  search, category, product, stores; 1 credit each). on.com, the On
  running brand's own store: `product` in the US, Germany, Japan, the
  UK, Canada (French), Korea and Australia, each in its own currency
  and language; `search`, `category` and `stores` on the US store.
  Prices as shown by On; `search` is the site's search box (top 6
  products and suggested searches); `category` returns the site's
  sorts and its own `filters`; `product` gives every size's EAN and
  On's own exact online units; `stores` lists On's own stores
  worldwide. The request timeout is raised to at least 180s on
  `search` and `category`. No other method changed.
- **New namespace** (sync and async), 5 endpoints: `underarmour` (Under
  Armour: search, product, reviews, stores, store; 1 credit each).
  underarmour.com, the brand's own store: `search` and `product` in the
  US and Germany, each in its own currency and language; `reviews`,
  `stores` and `store` on the US store. Prices as shown by Under Armour;
  `search` returns the site's refinements with counts, and on the US
  store its sorts and its own `filters`; `product` gives every SKU's
  UPC and Under Armour's own exact online units; `reviews` gives the
  first 10 reviews with the site's totals; `stores` and `store` give
  Under Armour's own store directory and store pages. The request
  timeout is raised to at least 180s on `search`. No other method
  changed.
- **New namespace** (sync and async), 7 endpoints: `yeti` (YETI: search,
  category, product, variant, suggestions, reviews, stores; 1 credit
  each). yeti.com and yeti.ca, the brand's own store: `search`,
  `category`, `product`, `variant` and `suggestions` in the US (English
  or Spanish, USD) and Canada (English or French, CAD); `reviews` and
  `stores` on the US store. Prices as shown by YETI; `search` and
  `category` return the site's sorts and its own `filters` with counts;
  `product` gives every color and size; `variant` gives one color and
  size with its UPC and the site's own stock status (no unit counts);
  `reviews` gives the newest 8 reviews with the site's totals; `stores`
  gives YETI's own stores. The request timeout is raised to at least
  180s on `search`, `category` and `reviews`. No other method changed.

### Changed in 0.121.0

- **12 new namespaces** (sync and async), 104 endpoints: `cdiscount`
  (Cdiscount, France: search, product, offers, category, seller; 5, 2 credits,
  `offers` 5), `otto` (OTTO, Germany: search, filters, category, categories,
  deals, product, reviews, suggestions, seller; 9, 1 credit, `product` 2),
  `mediamarkt` (MediaMarkt, Saturn and MediaWorld in 10 countries: search,
  category, categories, product, deals, brand, stores, store; 8, 1 credit,
  Spain 2), `fnac` (Fnac, 6 storefronts: search, category, categories, deals,
  product, offers, reviews, store_stock, stores; 9, 1 credit, `reviews` 2),
  `darty` (Darty, France: search, category, categories, deals, product,
  offers, reviews, store_stock, store, stores, suggestions; 11, 1 credit,
  `offers` 2), `currys` (Currys, UK and Ireland: search, category, product,
  reviews, stores, suggestions, categories; 7, 1 credit, `search` 2),
  `pccomponentes` (PcComponentes, 6 storefronts: search, product, reviews,
  categories, category, brand, deals, seller; 8, 1 credit each),
  `albertheijn` (Albert Heijn, the Netherlands and Belgium: search, product,
  bonus, bonus_group, categories, category, stores, store; 8, 1 credit each),
  `jumbo` (Jumbo Supermarkten, the Netherlands: search, product, offers,
  offer, categories, category, stores, store; 8, 1 credit each), `jbhifi`
  (JB Hi-Fi, Australia and New Zealand: search, product, store_stock, stores,
  category, brand, deals, categories, catalogues, suggestions, reviews; 11, 1
  credit, `store_stock` by postcode and `reviews` by sku 2), `elcorteingles`
  (El Corte Ingles, Spain and Portugal: search, product, store_stock, stores,
  categories, category, brand, deals, suggestions, reviews; 10, 1 credit each)
  and `bigw` (Big W, Australia: search, suggestions, product, prices,
  category, categories, brand, deals, stores, store_stock; 10, 1 credit,
  `product` 2, `store_stock` 2 or 3). The request timeout is raised to at
  least 120s on every new endpoint, 180s on the slow ones. No other method
  changed.

### Changed in 0.120.0

- **7 new namespaces** (sync and async), 61 endpoints: `coles` (Coles,
  Australia: search, product, category, categories, specials, brand, store,
  stores; prices, stock units and aisles per store; 8, 1 credit each),
  `woolworths` (Woolworths Australia: search, product, categories, category,
  specials, suggestions, stores, store, store_stock, reviews; 10, 1 credit,
  `category` and `specials` 2, `store_stock` 2 or 3), `bunnings` (Bunnings,
  Australia and New Zealand: search, product, stock, category, categories,
  brand, specials, store, stores, reviews, suggestions; 11, 1 credit, `stock`
  1 per store), `tesco` (Tesco, tesco.com and tesco.ie: search, product,
  category, categories, offers, offer, stores; 7, 2 credits in gb, 1 in ie),
  `sainsburys` (Sainsbury's: search, product, reviews, categories, category,
  offers, stores, store, trending; 9, 1 credit each), `asda` (Asda: search,
  product, category, categories, offers, stores, store, fuel_prices; 8, 1
  credit each) and `marktplaats` (Marktplaats with 2dehands and 2ememain:
  search, browse, listing, seller, seller_listings, categories, suggestions,
  price_guide; 8, 1 credit, `seller_listings` page 2+ up to 2). The request
  timeout is raised to at least 120s on every new endpoint, 180s on the slow
  ones. No other method changed.

### Changed in 0.117.0

- **3 new namespaces** (sync and async), 21 endpoints, 1 credit each:
  `alibaba` (Alibaba.com, the global B2B marketplace: product search, product
  with quantity price tiers, MOQ, lead times and variants, supplier search,
  supplier profile and products, category, suggestions; 7), `alibaba1688`
  (1688.com, Alibaba's China domestic wholesale marketplace: search, product
  with price breaks and SKU stock, product reviews; 3; the API path stays
  `/api/v1/1688/`) and `mercato` (Mercato, the US marketplace for independent
  grocers and specialty food shops: store prices by ZIP, deals, reviews,
  delivery and pickup windows; 11). The request timeout is raised to at least
  180s on `alibaba` and `alibaba1688`, 120s on `mercato` (180s on
  `product_global`). No other method changed.

### Changed in 0.111.0

- **`kroger`: Jay C Food Stores banner.** `banner` accepts `jaycfoods`
  (Jay C Food Stores, jaycfoods.com: southern Indiana) on all 8 methods, at
  the same credits. Jay C store ids start with 024, a prefix Kroger stores in
  the same division share; the store's own record decides, so a Jay C
  `store_id` works without `banner`. Without a store, Jay C uses its store
  nearest ZIP 47274 (Seymour, IN). No other method changed.

### Changed in 0.107.0

- **3 new namespaces** (sync and async), 16 endpoints, US industrial and MRO
  supply: `globalindustrial` (Global Industrial, US and Canada, 5), `msc` (MSC
  Industrial Supply, 5) and `zoro` (Zoro, 6). Credits: 1 per call. The request
  timeout is raised to at least 180s (300s on `msc.search`, `msc.category` and
  `msc.product`; 240s on `zoro.availability` and `zoro.reviews`). No existing
  method changed.

### Changed in 0.106.0

- **3 new methods** (sync and async): `renner.reviews`, `cea.reviews` and
  `dafiti.reviews`, a product's customer reviews as the store's product page
  shows them, up to 100 a page, `sort` newest or most_helpful, `filter`
  positive, negative or with_photos, or `rating` for one star rating. `cea` and
  `dafiti` add the star histogram and positive, negative and with-photo counts;
  `cea` adds the size and colour bought. Reviewer names are never returned;
  reviews can lag the page by up to 4 hours. Credits: 1 per call. The request
  timeout is raised to at least 240s (300s on `renner`). No existing method
  changed.

### Changed in 0.105.0

- **4 new namespaces** (sync and async), 33 endpoints, Brazil: `cea` (C&A Brasil, 10),
  `renner` (Lojas Renner, 6), `pichau` (Pichau, 11) and `dafiti` (Dafiti, 6). Credits: 1
  per call. The request timeout is raised to at least 240s (300s on `renner`).
- **2 more new namespaces** (sync and async), 11 endpoints, Brazil: `riachuelo`
  (Riachuelo, 4) and `petz` (Petz, 7). Credits: 1 per call. The request timeout is
  raised to at least 300s on `petz` and `riachuelo.search`, 180s on the other `riachuelo`
  methods.

### Changed in 0.104.0

- **4 new namespaces** (sync and async), 43 endpoints, Brazil: `terabyte` (Terabyteshop,
  9), `cobasi` (Cobasi, 11), `netshoes` (Netshoes, 11) and `estantevirtual` (Estante
  Virtual, 12). Credits: 1 per call; `estantevirtual.copies` with `sellers` costs
  ceil((1 + copies) / 5). The request timeout is raised to at least 240s.

### Changed in 0.103.0

- **3 new namespaces** (sync and async), 28 endpoints, Brazil: `enjoei` (Enjoei, 9),
  `atacadao` (Atacadao, 10) and `carrefourbr` (Carrefour Brasil, Mercado grocery and
  the www marketplace, 9; separate from `carrefour`, Carrefour France). Credits: 1 per
  call. The request timeout is raised to at least 240s.

### Changed in 0.102.0

- **7 new namespaces** (sync and async), 63 endpoints, Brazil: `kabum` (KaBuM!, 7),
  `magalu` (Magazine Luiza, 8), `casasbahia` (Casas Bahia, Extra and Ponto, 4),
  `buscape` (Buscape and Zoom, 12), `rdsaude` (Drogasil and Droga Raia, 11),
  `reclameaqui` (Reclame Aqui, 8) and `leroymerlin` (Leroy Merlin in Brazil, Italy,
  Spain, Portugal, Poland, Romania and France, 13). Credits: 1 per call except
  `magalu` and `casasbahia` (2), `reclameaqui.complaints` by `shortname` (2) and
  `leroymerlin`, billed per market (1 in Brazil, Italy and Romania, 2 in Spain,
  Portugal and Poland, 5 in France). The request timeout is raised to at least 240s.
- **3 more namespaces** (sync and async), 25 endpoints: `natura` (Natura in Brazil,
  Argentina, Chile, Colombia, Mexico and Peru, 7), `boticario` (O Boticario and Eudora,
  Brazil, 11) and `centauro` (Centauro, Brazil, 7). Credits: 1 per call; `boticario`
  listings, `promotions` and `product` 2 when the page needs a second route,
  `boticario.prices` 1 per 5 SKUs. The request timeout is raised to at least 240s.

### Changed in 0.101.0

- **5 new namespaces** (sync and async), 46 endpoints: `belk` (Belk, 10),
  `abercrombie` (Abercrombie & Fitch, abercrombie kids, Hollister and Gilly Hicks, 10),
  `llbean` (L.L.Bean, 11), `sweetwater` (Sweetwater, 6) and `bedbathbeyond` (Bed Bath
  & Beyond, 9). Credits: 1 per call except `belk` (2; `product` and `variant` up to 4,
  `store_availability` 1 plus 2 per looked-up variant), `abercrombie.reviews` without
  a `url` (2) and `bedbathbeyond` search, category and deal lists (2). The request
  timeout is raised to at least 240s.

### Changed in 0.100.0

- **5 new namespaces** (sync and async), 48 endpoints: `qvc` (QVC and HSN, 10),
  `barnesandnoble` (Barnes & Noble, 10), `thriftbooks` (ThriftBooks, 8), `uhaul`
  (U-Haul, 8) and `williamssonoma` (Williams Sonoma, Pottery Barn, West Elm and the
  other Williams-Sonoma, Inc. brands, 12). Credits: 1 per call except
  `williamssonoma.search` and `williamssonoma.category` (5). The request timeout is
  raised to at least 240s.

### Changed in 0.99.0

- **8 new namespaces** (sync and async), 72 endpoints, US retailers: `academy` (Academy
  Sports + Outdoors, 9), `bathandbodyworks` (Bath & Body Works, 10), `gap` (Gap Inc.:
  Gap, Old Navy, Banana Republic, Athleta and the factory stores, 11), `rakuten` (9),
  `bjs` (BJ's Wholesale Club, 7), `zappos` (Zappos and 6pm, 7), `newegg` (10) and `rei`
  (REI, 9). Credits: 1 per call except `newegg` and `rei` (2). The request timeout is
  raised to at least 240s.

### Changed in 0.98.0

- **11 new namespaces** (sync and async), 68 endpoints. Real estate: `movoto` (5),
  `hotpads` (HotPads, 5), `apartmentlist` (Apartment List, 6), `compass` (3),
  `affordablehousing` (AffordableHousing.com, 6), `lennar` (11). Self storage:
  `extraspace` (Extra Space Storage, 5), `publicstorage` (Public Storage, 3). Estate
  sales: `estatesales` (EstateSales.net, 6). Books: `goodreads` (14). Travel: `expedia`
  (4). Credits: 1 per call except `compass` (2), AffordableHousing.com `search` and
  `suggestions` (2) and `expedia` (billed on actual cost: 2, 1 on some pages). The
  request timeout is raised to at least 240s (`expedia` 250s).

### Changed in 0.97.0

- **8 new namespaces** (sync and async), 50 endpoints. Real estate: `rentcom` (Rent.com
  and Apartment Guide, 6), `trulia` (5), `streeteasy` (StreetEasy, 5), `rentcafe`
  (RentCafe, 6). Travel: `vrbo` (3). Cars: `truecar` (TrueCar, 9), `edmunds` (8), `kbb`
  (Kelley Blue Book, 8). Credits: 1 per call except `edmunds` (2), `vrbo` (billed on
  actual cost: 2 per attempt, a search 2 to 8) and Kelley Blue Book `car_value` at a
  `zip` (2, up to 6) and deeper `reviews` pages (up to 5). The request timeout is raised
  to at least 240s (`vrbo`, `edmunds` and `kbb` 250s).

### Changed in 0.96.0

- **14 new namespaces** (sync and async), 114 endpoints. Beauty: `spacenk` (Space NK, 9),
  `lookfantastic` (7), `cultbeauty` (Cult Beauty, 7), `yesstyle` (YesStyle, 9), `notino`
  (10), `douglas` (10), `boots` (4). Cars and parts: `rockauto` (RockAuto, 11), `carscom`
  (Cars.com, 8), `autotrader` (5), `cargurus` (CarGurus, 8), `carmax` (CarMax, 12),
  `carvana` (6), `bringatrailer` (Bring a Trailer, 8). Credits: 1 per call except
  `autotrader` (2), YesStyle listings and product (2; 3 with variants), Notino gb and
  paged lists, Douglas Italy and a Space NK `full=True` listing (up to 5). The request
  timeout is raised to at least 240s (Douglas and Notino `reviews` 250s).

### Changed in 0.95.0

- **New `pcexpress` namespace** (sync and async) for PC Express (Loblaw's
  online grocery for Real Canadian Superstore, No Frills, Loblaws, Zehrs,
  Fortinos, Valu-mart, Your Independent Grocer, Wholesale Club, Provigo and
  Maxi), 7 endpoints: `search`, `category`, `collection`, `product`,
  `stores`, `store`, `suggestions`. Prices in CAD at each banner's default
  store, deals with their end date and PC Optimum offer as shown, product
  GTIN and nutrition, pickup stores and store hours; `banner` (10) and
  `language` en or fr. Credits: `product` and `store` 5 (`product` 1 when it
  answers from the search listing), the rest 1. The request timeout is
  raised to at least 240s.

### Changed in 0.94.0

- **New `rona` namespace** (sync and async) for RONA (rona.ca, the Canadian
  home improvement retailer: RONA+ and RONA stores), 9 endpoints: `search`,
  `product`, `prices`, `category`, `categories`, `stores`, `store`, `stock`,
  `deals`. Store prices in CAD for up to 60 articles at one store with exact
  units, search, category and weekly deals priced at the store you choose, a
  product's sale end as RONA shows it, the 403 stores on RONA's store locator
  and which stores near a store have an article; `language` en or fr.
  Credits: `prices`, `categories`, `stores`, `store` 1; `search` and `deals`
  2 (3 with `store_id`); `product` and `stock` 3; `category` 1-3. The
  request timeout is raised to at least 240s.

### Changed in 0.93.0

- **Sephora Canada on `sephora`** (sync and async): `search`, `category` and
  `product` take `country="ca"` for Sephora Canada (sephora.com/ca, CAD), plus
  `language` (en or fr); `search` and `category` take `filters` and
  `include_facets`, and `category` takes `sort` for Canada. New Canada-only
  methods `brand`, `brands`, `suggestions`, `offers`, `stores` and `store`.
  Credits: 1 each, `product` and `offers` 2. US calls are unchanged: `country`
  is not sent unless you pass it, and US credits stay as they were. Every
  `sephora` call now raises the request timeout to at least 120 s (it never
  lowers a longer one), since Sephora Canada pages can take up to about 50 s.

### Changed in 0.92.0

- **Best Buy Canada on `best_buy`** (sync and async): all nine methods take
  `country="ca"` for Best Buy Canada (bestbuy.ca, CAD), plus `language` (en or
  fr) and `province` (the environmental handling fee); listings take
  `page_size`, `deals` takes `collection`, `stores` takes `postal_code`, `city`
  or `latitude` / `longitude`, and `availability` takes `postal_code` and
  `skus` (exact units per store). New Canada-only method `questions`. 1 credit
  per Canada call. US calls are unchanged: `country` is not sent unless you pass
  it, and US credits stay as they were. `stores`' `zip` is now optional
  (positional as before) because Canada searches by postal code, city or
  coordinates; one of them is required.

### Changed in 0.91.0

- **Home Depot Canada on `home_depot`** (sync and async): `search`, `product`
  and `reviews` take `country="ca"` for Home Depot Canada (homedepot.ca, CAD),
  plus `language` (en or fr), and `search` takes `store_id`, `category_id`,
  `page_size`, `filters`, `deals` and `include_facets`; `product` takes
  `store_id` for that store's price next to the online price. New methods
  `stores`, `availability` (both US and `country="ca"`) and `shipping` (US
  only; 2, 2 and 4 credits in the US, 1 for Canada). New Canada-only
  methods `category`, `categories`, `stock` (exact units at every store near a
  postal code or city), `store` and `suggestions`. 1 credit per Canada call.
  US calls are unchanged: `country` is not sent unless you pass it, and the US
  stays at 2 credits. `search`'s `query` is now optional (positional as
  before) because Canada also searches by `category_id` or `deals` alone; one
  of the three is required.

### Changed in 0.90.0

- **New `sportchek` and `marks` namespaces** (sync and async) for SportChek
  (sportchek.ca, Canada's sporting goods retailer) and Mark's (marks.com, the
  Canadian workwear, casual clothing and footwear retailer; L'Equipeur in
  French), both Canadian Tire Corporation banners, 8 endpoints each: `search`,
  `list`, `product`, `suggestions`, `store`, `brands`, `categories`, plus
  `reviews` (SportChek) and `questions` (Mark's). Prices in CAD with the was
  price, sale label and sale end date the site shows, variants with units at
  the assigned store and online, filters from the site's facets; Mark's
  `language="fr"` reads L'Equipeur. 1 credit per call. Answers take about
  10-90 seconds: the request timeout is raised to at least 240s.

### Changed in 0.89.0

- **New `offerup` namespace** (sync and async) for OfferUp (offerup.com,
  the US local marketplace for buying and selling used items, cars and
  trucks), 5 endpoints: `search`, `listing`, `category`, `categories`,
  `seller`. Asking prices around any US ZIP with the area OfferUp resolved,
  cars and trucks by dealer or private seller, make, model year and mileage,
  a listing's condition, posted date and vehicle details (no VIN), the
  category tree and a seller's public profile numbers. 1 credit per call;
  `listing` 1, or 2 when it needs a second, costlier fetch. The request
  timeout is raised to at least 240s.

### Changed in 0.88.0

- **New `dermstore` namespace** (sync and async) for Dermstore
  (dermstore.com, the US skincare and beauty retailer, shipping to the US and
  Canada), 7 endpoints: `search`, `list`, `product`, `suggestions`, `offers`,
  `brands`, `categories`. Price, RRP as Dermstore gives it and Dermstore's
  offer text per product and brand, variants with their own price and stock,
  UPC, auto-replenish plans, the 10 latest reviews, the current offers with
  their end times, and `country` `us` or `ca` (Dermstore's own CAD prices). 1
  credit per call. The request timeout is raised to at least 240s.

### Changed in 0.87.0

- **New `nellis` namespace** (sync and async) for Nellis Auction
  (nellisauction.com, the liquidation auction marketplace with pickup
  warehouses in Las Vegas, Phoenix, Houston, Philadelphia, Denver and Dallas),
  4 endpoints: `search`, `item`, `locations`, `categories`. Open auctions by
  shopping location (`location`) with the current bid, bid count and Nellis's
  own Estimated Retail Price, one lot by id (open, closed or sold) with a sold
  lot's final price and the bid history without bidder names, the 13 pickup
  warehouses with hours, and live category, brand and auction-event counts. 1
  credit per call. The request timeout is raised to at least 240s.

### Changed in 0.86.0

- **New `vevor` namespace** (sync and async) for VEVOR (vevor.com, the tools
  and equipment seller with storefronts in 13 countries), 11 endpoints:
  `search`, `product`, `shipping`, `reviews`, `questions`, `suggestions`,
  `categories`, `category`, `collections`, `deals`, `prices`. VEVOR's price
  on each storefront in its own currency (`country` + `language`), the was
  price only during a VEVOR deal with its start and end, variants with their
  own price and stock, the shipping fee and delivery date by US state or
  Canadian province, and the same SKU on all 13 storefronts in one call
  (`prices`, 3 credits). 1 credit per call otherwise. The request timeout is
  raised to at least 240s.

### Changed in 0.85.0

- **New `discounttire` namespace** (sync and async) for Discount Tire
  (discounttire.com, the US tire and wheel retailer, America's Tire in parts
  of CA, PA, NJ and NY), 15 endpoints: `search`, `vehicle`, `vehicle_tires`,
  `product`, `model`, `store_stock`, `stores`, `store`, `reviews`,
  `store_reviews`, `wheels`, `browse`, `categories`, `suggestions`,
  `appointments`. The price of a tire at a named store (`store` or `zip`),
  the vehicle fitment chain with original-equipment tires and staggered
  front / rear sets, exact units at the stores near a ZIP, tire and store
  reviews with full paging, and the read-only appointment calendar. 1 credit
  per call. The request timeout is raised to at least 240s.

### Changed in 0.84.1

- **`dollartree` docs follow the new response shape**: `split_case` is
  `{available, multiple}` (`fee` and `store_brand` removed), `product` adds
  `split_case_fee` and `banner_code`, and `store_stock` replaces
  `ship_to_home.units` with `max_order_units` and adds `dc_number`.

### Changed in 0.84.0

- **New `dollartree` namespace** (sync and async) for Dollar Tree
  (dollartree.com, the US and Canada discount variety store chain), 10
  endpoints: `search`, `product`, `category`, `categories`, `brand`, `deals`,
  `store_stock`, `stores`, `store`, `reviews`. Dollar Tree's online unit
  price next to its case price, case pack, minimum quantity and split-case
  rules, units of one item at a store plus its nearby stores, stores with
  hours and services, and the newest reviews with syndication flags. Canada
  store pages (`country="ca"`) on `store` only. 1 credit per call, `stores`
  5. The request timeout is raised to at least 240s, and to 300s on
  `store_stock`, `stores` and `reviews`.

### Changed in 0.83.0

- **New `staples` namespace** (sync and async) for Staples (staples.com, the
  US office supply retailer; Staples Canada at staples.ca), 12 endpoints:
  `search`, `product`, `category`, `categories`, `deals`, `coupons`,
  `store_stock`, `stores`, `store`, `reviews`, `questions`, `trending`.
  Staples' own price per unit and cost per page, page yield, promotions with
  their expiry, units of one item at the stores near a ZIP, reviews with full
  paging and customer Q&A. Canada (`country="ca"`, English or French) on
  `search` and `product`. 1 credit per call. The request timeout is raised to
  at least 240s on every endpoint.

### Changed in 0.82.0

- **New `nike` namespace** (sync and async) for Nike (nike.com, including
  Jordan Brand), 8 endpoints: `search`, `product`, `category`, `brand`,
  `deals`, `releases`, `release`, `reviews`. Nike's price next to its own full
  price and discount percent, every size with its GTIN, the launch calendar
  with a per-size level for launch items, and the same style code on 62
  storefronts in 42 countries (`country` + `language`). Lists are Nike's first
  page only. 1 credit per call. The request timeout is raised to at least 240s
  on every endpoint.

### Changed in 0.81.0

- **New `michaels` namespace** (sync and async) for Michaels (michaels.com),
  the US and Canada arts and crafts retailer, 11 endpoints: `search`,
  `product`, `store_stock`, `store_inventory`, `stores`, `store`, `category`,
  `categories`, `brand`, `deals`, `suggestions`. Units of one SKU at the stores
  near a ZIP or Canadian postal code as Michaels reports them, units of up to
  30 SKUs at one store, a product with every variant's price and UPC, Michaels'
  own Reg. label and offer dates, online stock, the category tree, brands and
  deals. `country` us or ca, `language` en or fr (ca). 2 credits per call
  (`category` and `deals` 4 with a `/shop/` category). The request timeout is
  raised to at least 240s on every endpoint.

### Changed in 0.80.0

- **New `tractorsupply` namespace** (sync and async) for Tractor Supply
  (tractorsupply.com), the US rural lifestyle retailer, 12 endpoints:
  `search`, `product`, `store_prices`, `store_stock`, `fulfillment`, `stores`,
  `store`, `category`, `categories`, `brand`, `deals`, `promotions`. An item's
  price at the store you pick (`store` or `zip`, named in `priced_for` with the
  store's price zone), one item's price at up to 25 stores in one call, exact
  units per store with in-transit stock and its pickup date, pickup and
  delivery options for a ZIP, stores near a ZIP, the category tree, brands,
  deals and an item's promotions with dates. US only; no method takes
  `country`. The request timeout is raised to at least 240s on every endpoint.

### Changed in 0.79.0

- **New `acehardware` namespace** (sync and async) for Ace Hardware
  (acehardware.com), the US hardware cooperative, 11 endpoints: `search`,
  `product`, `store_stock`, `store`, `stores`, `category`, `categories`,
  `brand`, `deals`, `weekly_ad`, `paint_colors`. An item's price for the Ace
  store you pick (`product` with `store`, named in `priced_for`), exact units
  on hand at up to 25 stores or at one store and its 25 nearest, store details
  and the 25 nearest stores, each store's weekly ad with valid dates, deals
  with promo codes, the category tree, brands and Ace's paint colours. US only;
  no method takes `country`. The request timeout is raised to at least 240s on
  every endpoint.

### Changed in 0.78.0

- **New `oreilly` namespace** (sync and async) for O'Reilly Auto Parts
  (oreillyauto.com), the US auto parts retailer, 14 endpoints: `search`,
  `cross_reference`, `product`, `vehicles`, `compatibility`, `category`,
  `categories`, `brand`, `store_stock`, `stores`, `store`, `suggestions`,
  `rebates`, `deals`. Part-number cross-reference (another brand's or an OE
  number to O'Reilly's parts), parts that fit a vehicle (`base_vehicle_id`),
  VIN decode, price, sale price, core charge and rebates for the store O'Reilly
  prices the request for (`priced_for`), store stock near a ZIP (availability
  states), stores near a ZIP and the store directory (us and mx), rebates and
  deals. 2 credits per call (4 or 6 where the request needs more lookups).
  240s timeout floor.

### Changed in 0.77.0

- **New `instacart` namespace** (sync and async) for Instacart
  (instacart.com), the US and Canada grocery delivery and pickup marketplace,
  11 endpoints: `retailers`, `search`, `cross_search`, `product`,
  `price_compare`, `categories`, `category`, `deals`, `stores`,
  `suggestions`, `reviews`. Instacart prices by store at a ZIP: every store
  serving a ZIP with its pricing label, one product priced at every store,
  one query across up to 10 stores, delivery, pickup or in-store prices
  (`service_type`), each answer naming the store, ZIP and service type in
  `priced_for`. us and ca (CAD; `language="fr"` for French). 1 credit per
  call, `search` 3 (2 when the page fits in the first answer),
  `cross_search` 3-4. 240s timeout floor.

### Changed in 0.76.0

- **New `autozone` namespace** (sync and async) for AutoZone (autozone.com),
  the US auto parts retailer, 12 endpoints: `search`, `product`, `category`,
  `brand`, `vehicles`, `reviews`, `stores`, `store`, `categories`,
  `clearance`, `rebates`, `store_stock`. Parts that fit a year / make / model,
  part-number cross-reference, price, was price, deal price, core charge and
  warranty for the store AutoZone prices the request for (`priced_for`),
  reviews, the store directory, clearance and mail-in rebates; Brazil search,
  product and store stock at a chosen store; Mexico vehicles, stores and
  categories. 1 credit per call, 2 on br search / product and store_stock.
  240s timeout floor.

### Changed in 0.75.0

- **New `hema` namespace** (sync and async) for HEMA (hema.com), the Dutch
  variety store, 13 endpoints: `search`, `product`, `category`, `categories`,
  `new_arrivals`, `sale`, `offers`, `campaign`, `suggestions`, `store_stock`,
  `stores`, `store`, `reviews`. Webshops nl, be (nl or fr), fr and de; stores
  also in lu and at. HEMA store stock (sellable units and stock level per
  store for up to 12 articles near a city or postcode), each article's dated
  price schedule with upcoming promotions, weekly offers, Christmas and
  Sinterklaas campaigns and HEMA's own reviews. 1 credit per call. 240s
  timeout floor.

### Changed in 0.74.0

- **New `action` namespace** (sync and async) for Action (action.com), the
  European non-food discount store, 16 endpoints: `search`, `product`,
  `products`, `category`, `categories`, `brand`, `brands`, `new_arrivals`,
  `weekly_deals`, `collection`, `suggestions`, `stores`, `store`, `reviews`,
  `webshop_search`, `webshop_product`. 19 storefronts in 16 countries
  (`country` + `language`); this week's deals with Action's week id and
  validity dates; up to 60 article numbers priced on one market per call; the
  20 stores nearest a city or postcode with opening hours (Action does not
  publish store stock). 1 credit per call. 240s timeout floor.

### Changed in 0.73.0

- **New `mediaexpert` namespace** (sync and async) for Media Expert
  (mediaexpert.pl, Poland, PLN), 13 endpoints: `search`, `product`,
  `store_stock`, `stores`, `reviews`, `category`, `categories`, `brands`,
  `brand`, `promotions`, `outlet`, `seller`, `suggestions`. Price, old
  price, the Omnibus 30-day low Media Expert shows and the code price with
  its code and dates; Media Expert's stock indicator (not unit counts) at the
  40 stores nearest a Polish city or postcode; reviews up to 100 per page.
  Billed on actual cost, 1 to 3 credits per call. 240s timeout floor.
- **`argos`** docstrings: review `stats` no longer lists `brand`; Trusted
  Seller items' delivery fields are `None` (the seller sets delivery).

### Changed in 0.72.1

- **`argos`** docstrings: delivery `later` is Argos's "Delivery within N
  days" with the new `days` field; `total_capped` on search, category and
  deals (Argos stops counting at 10,000); store types defined (a collection
  point is collect-only, `inside_sainsburys` an Argos counter in a
  Sainsbury's store); product `rating` is `None` without reviews; one badge
  entry per code; phones as `+44...`; a postcode that does not exist ends in
  an unbilled 502 after about 50 seconds. Trusted Seller items: `free_delivery`
  and `delivery_cost` (lists) and `delivery_price` / `free_delivery`
  (product) are `None` (the seller sets delivery; Argos shows no charge).

### Changed in 0.72.0

- **New `argos` namespace** (sync and async) for Argos (argos.co.uk, UK,
  GBP), 10 endpoints: `search`, `product`, `store_stock`, `stores`,
  `reviews`, `questions`, `categories`, `category`, `deals`, `suggestions`.
  Store stock near a UK postcode as collection and delivery states (no unit
  counts), price, was price, offers and badges, reviews up to 100 per page.
  2 credits each. 240s timeout floor.

### Changed in 0.71.1

- **`fashionnova`**: `collection` pages 1 to 166 (a collection lists up to
  about 10,000 products); new `code_lowers_price` field on items and
  products (`price_with_code` is 40% off the compare-at price and can be at or
  above `price`); docstrings note per-style reviews, approximate
  `total_pages`, page repeats and the vendor `brand` field.

### Changed in 0.71.0

- **New `fashionnova` namespace** (sync and async) for Fashion Nova, 7
  endpoints: `search`, `product`, `collection`, `categories`, `suggestions`,
  `reviews`, `similar`. 104 countries via `country` (local currency) and
  `language` (`en`, or `es` in 67 countries): price, compare-at price, percent
  off, final sale and per-size stock. 1 credit each. 240s timeout floor.

### Changed in 0.70.0

- **New `thredup` namespace** (sync and async) for thredUP, 12 endpoints:
  `search`, `sold`, `product`, `category`, `brand`, `deals`,
  `rescue_boxes`, `categories`, `brands`, `suggestions`, `trending`,
  `similar`. thredUP's US store (USD), no `country` param. Sold listings
  by brand or category with no sold date. 1 credit each. 240s timeout floor.

### Changed in 0.69.0

- **New `poshmark` namespace** (sync and async) for Poshmark, 15 endpoints:
  `search`, `sold`, `product`, `category`, `brand`, `closet`,
  `closet_listings`, `love_notes`, `closets_search`, `categories`,
  `brands`, `suggestions`, `parties`, `party_listings`, `similar`.
  Markets us (default, USD) and ca (CAD) via `country`; listing ids and
  closets are global. Sold search up to 480 per query and filter
  combination. 1 credit each. 240s timeout floor.

### Changed in 0.68.1

- `depop` docstrings: list items carry `buyer_market_price` and no seller country (`product` has `seller.country`); `shop_sold` status `sold` or `marked_as_sold`; price wording (`total` is Scavio's sum, `headline_price` Depop's own headline).

### Changed in 0.68.0

- **New `depop` namespace** (sync and async) for Depop, 14 endpoints:
  `search`, `product`, `category`, `brand`, `explore`, `suggestions`,
  `shop`, `shop_products`, `shop_sold`, `shop_reviews`, `shops_search`,
  `categories`, `brands`, `similar`. Buyer markets us (default), gb, au,
  ie, ca, nz, de, fr, it via `country`; shop data, `categories` and
  `brands` are global, `similar` us only. `search`, `category`, `brand`,
  `explore` 1 credit (5 on nz); `product` 1 on us, 2 on gb au ie ca de fr
  it, 6 on nz; the rest 1. 240s timeout floor.

### Changed in 0.66.0

- **New `bolcom` namespace** (sync and async) for bol.com (the Netherlands
  and Belgium), 9 endpoints: `search`, `product`, `offers`, `seller`,
  `seller_products`, `category`, `brand`, `deals`, `campaign`. Storefronts
  nl-nl (default), be-nl and be-fr via `country` and `language`;
  `product_id` is a string. 2 credits each, `product` by `ean` 4. 240s
  timeout floor. `offers` returns the 10 lowest-priced offers with counts by
  condition for all (`has_more`, no paging); listing pages run 1 to 500.

### Changed in 0.65.0

- **New `mercari` namespace** (sync and async) for Mercari US and Mercari
  Japan, 11 endpoints: `search`, `item`, `category`, `categories`,
  `brands`, `brand`, `deals`, `trending`, `seller`, `seller_reviews`,
  `shop`. `country` us (default) or jp; `search` with `status="sold"`
  returns sold listings with their prices. 1 credit each. 240s timeout
  floor.

### Changed in 0.64.0

- **New `asos` namespace** (sync and async) for ASOS, 11 endpoints:
  `search`, `product`, `stock`, `reviews`, `suggestions`, `category`,
  `categories`, `brands`, `deals`, `new_arrivals`, `markets`. 235
  countries via `country` and `currency` (245 combinations); `stock` takes
  up to 100 product ids per call. 1 credit each. 120s timeout floor.

### Changed in 0.63.0

- **New `zara` namespace** (sync and async) for Zara, 12 endpoints:
  `search`, `product`, `materials`, `stock`, `stores`, `store_stock`,
  `categories`, `category`, `deals`, `new_arrivals`, `prices`,
  `suggestions`. 102 storefronts via `country` and `language`; `prices`
  compares one reference across up to 10 markets per call. Billed what each
  call spent (`credits_used`). 120s timeout floor.

### Changed in 0.62.0

- **New `hm` namespace** (sync and async) for H&M, 9 endpoints: `search`,
  `product` (2 credits), `stock`, `stores`, `category`, `deals`,
  `new_arrivals`, `suggestions`, `production` (1 credit each). 47 countries
  via `country` and `language`; `product` not on mo, tw or the shared EU
  store, `stores` not on mo. Article codes are the same in every market.
  120s timeout floor.

### Changed in 0.61.0

- **New `nintendo` namespace** (sync and async) for the Nintendo eShop, 6
  endpoints at 1 credit each: `search`, `product`, `prices`, `deals`,
  `releases`, `dlc`. 46 countries via `country` and `language` (`prices` also
  kr, hk, tw and il). Item ids are per eShop region; `prices` takes 1 to 50
  ids. 120s timeout floor.

### Changed in 0.60.1

- `trendyol` docstrings: international storefronts are sold by Trendyol itself
  or by other sellers (check `buy_box` and `other_sellers`); the earlier
  "mostly sold by Trendyol" wording is removed. No code change.

### Changed in 0.60.0

- **New `trendyol` namespace** (sync and async) for Trendyol, 12 endpoints at
  1 credit each: `search`, `product`, `category`, `brand`, `reviews`,
  `questions`, `seller`, `deals`, `coupons`, `rankings`, `suggestions`,
  `delivery`. 35 markets via `country` and `language`; `deals` and `coupons`
  tr only; `rankings` not on the 15 English-language EU storefronts.
  `product` returns the buy box and every other seller's offer. 120s timeout
  floor.

### Changed in 0.59.0

- **New `maisonsdumonde` namespace** (sync and async) for Maisons du Monde, 9
  endpoints at 1 credit each: `search`, `product`, `category`, `deals`,
  `reviews`, `stores`, `store`, `availability`, `seller`. Markets fr, be (fr /
  nl), lu, nl, de, es, it, pt (EUR) and ch (fr / de / it, CHF) via `country`
  and `language`; stores and store stock on fr, be, de, es, it, pt and ch;
  marketplace sellers on fr, de, es and it. 120s timeout floor.

### Changed in 0.58.0

- **New `ashley` namespace** (sync and async) for Ashley Furniture, 6
  endpoints: `search`, `product`, `category`, `deals`, `stores`, `store`.
  `search` and `product` also serve Ashley's licensed storefronts (ca, mx, ph,
  sa, tr; `product` by `handle` there) and cost 2 credits on us and mx, 1 on
  the rest; the other four are us only at 2 credits. Every us answer carries
  `priced_for` (the ZIP and price zone it was priced for). 120s timeout floor.

### Changed in 0.57.0

- **New `wayfair` namespace** (sync and async) for Wayfair (us, ca en / fr,
  gb, ie; AllModern, Birch Lane, Joss & Main and Perigold via `site`), 4
  endpoints at 1 credit each: `search`, `product`, `category`, `deals`.
  `product` takes `option_id` for one option's price and stock and `zip` for
  a delivery estimate (us, ca). 120s timeout floor.

### Changed in 0.56.0

- **New `ikea` namespace** (sync and async) for IKEA across 55 markets, 12
  endpoints at 1 credit each: `search`, `product`, `reviews`, `category`,
  `categories`, `deals`, `suggestions`, `stores`, `stock`, `items`,
  `compare` (1 credit per market that answered), `as_is`. `country` picks the
  market, `language` one of its languages. 180s timeout floor on `product`
  and `reviews`, 120s elsewhere.

### Changed in 0.55.0

- **New `publix` namespace** (sync and async) for Publix (publix.com, US),
  11 endpoints at 1 credit each: `search`, `product`, `category`,
  `categories`, `weekly_ad`, `extra_savings`, `coupons`, `savings_search`,
  `order_ahead`, `stores`, `suggestions`. Store-scoped: `store_id` (a Publix
  store number from `stores()`) on every price endpoint. 120s timeout floor.

### Changed in 0.54.0

- **`kroger` namespace: QFC and Fred Meyer, 6 new endpoints.** Every method
  takes `banner` (`kroger` default, `qfc`, `fred_meyer`). New: `prices`
  (up to 25 UPCs at one store you choose, 3 credits), `stores`, `category`,
  `deals` (weekly digital deals), `coupons` (listed, not clipped) and
  `suggestions`, 1 credit each. `search` and `product` now also return
  `banner` and the `store` that priced them; `search` serves page 1 only
  (`page` above 1 is an unbilled 400). 120s timeout floor.

### Changed in 0.53.0

- **New `olx` namespace** (sync and async) for OLX Europe, 9 endpoints at
  1 credit each: `search`, `offer`, `seller`, `seller_ads`, `filters`,
  `categories`, `locations`, `suggestions`, `similar`. `country` pl
  (default), ro, pt, bg, ua, kz or uz (`filters` and `similar`: pl, ro, pt,
  bg, ua); `language` (kk on kz, uz on uz, ru on both) on `search`,
  `seller_ads` and `offer`. 120s timeout floor.

### Changed in 0.52.0

- **New `company` namespace** (sync and async) with `enrich(url=None,
  place_id=None)`: a business's published emails, phones, socials, contact
  page and owner from its website or a Google Maps place_id. One of `url` or
  `place_id` is required. 10 credits from a url, 20 from a place_id. 180s
  timeout floor.

### Changed in 0.51.0

- **New `allegro` namespace** (sync and async) for Allegro, 7 endpoints at
  2 credits each: `search`, `offer`, `product`, `product_offers`, `seller`,
  `seller_feedback`, `category`. Every endpoint takes `country` pl
  (default), cz, sk or hu; `buying_format` and `deals` are pl only. 120s
  timeout floor.

### Changed in 0.50.0

- **New `carrefour` namespace** (sync and async) for Carrefour, 9 endpoints
  at 1 credit each: `search`, `product`, `reviews`, `category`,
  `promotions`, `suggestions`, `stores`, `store_availability`, `store`.
  carrefour.fr serves every endpoint; `search` and `product` also take
  `country` ar, ro or be (`language` fr or nl; 2 credits on be). `store`
  scopes prices and assortment to one store. 120s timeout floor.

### Changed in 0.49.1

- `fanatics` docstrings: price sorts order by the current `price`, not the
  with-code price; department and filter ids are per store; the players
  facet appears only on some pages; `price_label` `coupon` means
  coupon-eligible; product `on_sale` covers clearance markdowns.

### Changed in 0.49.0

- **New `fanatics` namespace** (sync and async) for Fanatics merchandise,
  5 endpoints at 1 credit each: `search`, `product`, `browse`, `deals`,
  `reviews`. `country` picks one of 8 storefronts (us default, gb, de, fr,
  es, it, jp, ca), `language` the ca language and `site` a US league store
  (nflshop, mlbshop, nhlshop, mlsstore); `reviews` is US only. 120s timeout
  floor, 300s for `reviews`.

### Changed in 0.48.0

- **New `footlocker` namespace** (sync and async) for Foot Locker, 10
  endpoints at 1 credit each: `search`, `product`, `category`, `brand`,
  `deals`, `releases`, `stores`, `store_availability`, `reviews`,
  `questions`. `country` picks one of 13 storefronts (us default, ca, gb,
  de, fr, it, es, nl, be, at, ie, au, nz) and `language` the ca / be
  language; `releases` covers us, ca and gb and takes `date_from` /
  `date_to`; `stores`, `store_availability`, `reviews` and `questions` are
  US only. 120s timeout floor, 240s for `reviews` and `questions`.

### Changed in 0.47.0

- **New `dicks` namespace** (sync and async) for dickssportinggoods.com
  (Dick's Sporting Goods, US, USD), 9 endpoints: `search`, `product`,
  `products`, `reviews`, `category`, `brand`, `deals`,
  `store_availability`, `suggestions`, 1 credit each except `product` and
  `reviews` (2). The grid endpoints take `brand`, `page_size` (up to 144),
  a `sort`, `min_price` / `max_price` and any facet via `filters` (a dict);
  `product` returns per-SKU prices and online units; `products` takes up to
  5 `product_ids`; `store_availability` takes a list of `skus` and an
  optional `chain` (Golf Galaxy, Public Lands). 120s timeout floor, 240s
  for `product` and `reviews`.

### Changed in 0.46.0

- **`jcpenney.reviews` and `jcpenney.questions`** (sync and async), 1 credit
  each, taking `product_id` or `url`. `reviews` returns review text (up to
  98, `sort`, one-star `rating` filter, `max_reviews`) with `total_reviews`,
  `displayed_reviews` and `matching_reviews`; `questions` returns questions
  and every answer with `author_type` and `ai_label` (up to 50,
  `max_questions`). Both raise the request timeout to at least 240s: they
  usually take 15-90s, up to about 3 minutes.

### Changed in 0.45.0

- **New `jcpenney` namespace** (sync and async) for jcpenney.com (US incl.
  Puerto Rico stores, USD), 9 endpoints at 1 credit each: `search`,
  `product`, `category`, `brand`, `deals`, `stores`, `store_availability`,
  `suggestions`, `coupons`. The grid endpoints take `brand`, `color`,
  `size`, `price_range`, `deal` (one value or a list), a `sort` and any
  facet via `filters` (a dict); `product` takes up to 20 `product_ids`;
  `store_availability` takes a required `sku` and returns unit counts at the
  5 nearest stores. 120s timeout floor on every method.

### Changed in 0.44.0

- **New `kohls` namespace** (sync and async) for kohls.com (US, USD), 9
  endpoints: `search`, `product`, `category`, `brand`, `deals`, `stores`,
  `store_availability`, `suggestions`, `coupons`. 2 credits each, `stores`
  1. The grid endpoints take `brand`, `color`, `size`, `on_sale`,
  `clearance`, a `sort` (incl. `percent_off`, `highest_rated`) and facet
  value ids via `filters` (one or a list); `store_availability` takes a
  required `sku` and `zip`. 120s timeout floor on every method.

### Changed in 0.43.0

- **New `saks` namespace** (sync and async) for saksfifthavenue.com (US,
  USD), 9 endpoints at 2 credits each: `search`, `product`, `category`,
  `brand`, `deals`, `stores`, `store_availability`, `suggestions`,
  `designers`. The grid endpoints take `brand`, `color`, `size`, a price
  range, `on_sale`, `new_arrivals`, any facet via `filters` (a dict) and
  `start` / `page` paging; `store_availability` takes a required variant
  `sku`. 120s timeout floor on every method.

### Changed in 0.42.0

- **New `macys` namespace** (sync and async) for macys.com (US, USD), 9
  endpoints at 1 credit each: `search`, `product`, `reviews`, `category`,
  `brand`, `deals`, `stores`, `store_availability`, `suggestions`. The grid
  endpoints take `brand`, `color`, `special_offer`, a price range,
  `pickup_store_id`, any facet via `filters` (a dict) and
  `include_sponsored`; `product` takes up to 10 `product_ids` in one call.
  120s timeout floor on every method.

### Changed in 0.41.1

- **`vinted`:** the `country` docs now say what Vinted actually does: every
  site, `uk`, `us` and `au` included, can show listings from sellers in other
  countries, priced in the site's currency, and `product` returns the seller's
  own price and currency. `filters(category_id=...)` now narrows the options
  to that category (a server-side fix; no SDK signature change).

### Changed in 0.41.0

- **New `vinted` namespace** (sync and async) for Vinted on 27 country sites
  (`country`, `fr` default), 9 endpoints at 1 credit each: `search`,
  `product`, `seller`, `seller_products`, `seller_feedback`, `brands`,
  `suggestions`, `filters`, `categories`. `search` and `seller_products`
  return the price, the Vinted fee (`service_fee`) and `total_price`; the id
  filters (`brand_ids`, `status_ids`, `size_ids`, `color_ids`,
  `material_ids`) take a list or a comma-separated string. 120s timeout floor
  on every method.

### Changed in 0.40.0

- **New `tcgplayer` namespace** (sync and async) for tcgplayer.com (US, USD),
  13 endpoints at 1 credit each: `search`, `product`, `listings`,
  `price_history`, `sales`, `games`, `sets`, `price_guide`, `suggestions`,
  `trending`, `seller`, `seller_feedback`, `seller_products`. `product`
  returns the market price per SKU (condition x printing x language) with the
  recent sale range; `price_history` returns up to a year of sold volume per
  SKU. 120s timeout floor on every method.

### Changed in 0.39.0

- **New `best_buy` namespace** (sync and async) for bestbuy.com (US):
  `search`, `product`, `reviews`, `category`, `deals`, `stores`,
  `availability`, `suggestions`, `prices`. `product` returns open-box offers
  by condition (fair, good, excellent) with savings against new and regular;
  `availability` returns per-store pickup status at up to 8 stores; `prices`
  takes up to 15 SKUs per call. 120s timeout floor on every method.

### Changed in 0.38.0

- **New `nordstrom_rack` namespace** (sync and async) for nordstromrack.com
  (US): `search`, `category`, `brand`, `product`, `reviews`, `availability`,
  `stores`, `suggestions`, with the same parameters, credits (5 each,
  `availability` and `reviews` 10) and timeout floors (120s, `reviews` 150s)
  as `nordstrom`. `category` takes `/shop` and `/clearance` paths, including
  Clear the Rack and flash events (`/shop/flash/event-N`); `brand` takes
  `/brands/<slug>`. Product and listing rows carry `clearance_price_range`,
  `promotion_price_range` and `promotion_percent_off`.

### Changed in 0.37.0

- `nordstrom.reviews(*, url, style_id, sort, stars, verified_only, with_photos,
  search, max_reviews)` (sync and async), 10 credits: a product's full review
  history, up to 200 per call (default 60), sorted `most_helpful` (default),
  `most_recent`, `highest_rated` or `lowest_rated`, filtered by star ratings,
  verified purchases, photos or a text search (`search` cannot be combined
  with `sort`). Returns the review summary (average, histogram, size and width
  rating, praised and criticized features with a quote, rating-only count),
  the AI review summary, `total_results`, `returned` and `has_more`. Calls take
  20-60s (up to about 100s at 200 reviews), so this method's timeout floor is
  150s.

### Changed in 0.36.0

- `nordstrom` gains five methods (sync and async), all with the 120s timeout floor:
  - `category(category, *, page, sort)`, 5 credits: a /browse category path or
    URL (departments, `sale/women`, `/browse/new`), 24 products a page plus the
    category's breadcrumbs, subcategories and the filter sidebar with counts.
  - `brand(brand, *, page, sort)`, 5 credits: a /brands path or URL (a product's
    `brand_url` works), same rows and filters.
  - `stores(*, zip, latitude, longitude, store_numbers, distance_miles)`, 5
    credits: pass exactly one of `zip`, `latitude` + `longitude`, or
    `store_numbers` (list or comma-separated string); radius 1-100 miles,
    default 100.
  - `availability(*, url, style_id, sku_id)`, 10 credits: per sku ship
    quantity, pickup quantity (chain-wide) and the stores that can do pickup.
  - `suggestions(query, *, limit)`, 5 credits: search-box autocomplete, 1-20,
    default 8.

### Changed in 0.35.0

- **New `nordstrom` namespace** (sync and async), 5 credits per call.
  - `search(query, *, page, sort)`: nordstrom.com (US), 24 products a page.
    `sort`: relevance, rating, price_high, price_low, newest, percent_off.
  - `product(*, url, style_id)`: pass one. Every color and size as a sku with
    sku id, UPC, price, original price, percent off, price type, in_stock and
    quantity available to ship; star histogram, size-fit distribution and the
    reviews shown on the product page.
  - Both raise the request timeout to 120s.

### Changed in 0.34.0

- `menards.search(query, store_id, ...)` (sync and async), 2 credits: menards.com
  search at one store, 40 products a page, with price, sale price, the mail-in
  rebate, final price and that store's stock count. `sort` (relevance,
  price_asc, price_desc, brand_asc, brand_desc; price sorts use the everyday
  price), `in_stock_today`, `min_price`, `max_price`, `page`. An unknown store
  number is a 400.

### Changed in 0.33.0

- **Seven new US retail namespaces, 33 methods** (sync and async).
  - `whole_foods`: `search`, `category`, `deals`, `product`, `stores`, `store`,
    `sales_flyer` (1 credit each). Prices are one store's (5-digit `store_id`,
    default 10145): regular, sale and Prime member price. `product` returns the
    in-store and online price as separate blocks. Search sorts by relevance or
    price only.
  - `harbor_freight`: `search`, `clearance`, `product`, `prices` (up to 50
    item numbers), `stores`, `availability`, `reviews` (1 each). National
    prices with sale end date, coupon, Inside Track Club member price and
    compare-at. Store stock is a status plus aisle from a daily snapshot.
  - `petsmart`: `search`, `product`, `stores`, `store_stock`, `availability`,
    `deals` (1 each). Autoship first-order and recurring prices; stock is a unit
    count per store. `availability` takes `pairs` of `{"store_id", "sku"}`.
  - `petco`: `search`, `category`, `product`, `stores`, `store_inventory` (1
    each). `store_inventory` takes `cat_entry_ids`, not part numbers.
    `category` and `product` can take 10-30 seconds, so their request timeout
    is raised to 120s.
  - `iherb`: `search`, `product`, `prices` (up to 50 ids), `reviews` (2 each).
    Online only, US/USD; `reviews` is the rating summary and histogram with the
    top positive and top critical review.
  - `chewy`: `search`, `product` (10 each). One-time, Autoship and
    first-Autoship prices and MAP fields; `search` reports a category redirect.
  - `menards`: `product`, `stores` (1 each; `product` with `store_id` 2, adds
    stock quantity and aisle). No search. `product` timeout raised to 120s.

### Changed in 0.32.1

- `cvs.search`: `same_day_delivery` is now always `None`, as on `cvs.stock`. CVS
  reports one same-day count per SKU whichever store is sent, so it was not the
  store's number.

### Changed in 0.32.0

- **Six new US retail namespaces, 20 methods** (sync and async).
  - `sephora`: `search`, `category`, `product` (1 credit each). `product` takes
    `url` or `product_id` and returns a review summary with pro/con sentiment
    counts (no review text).
  - `ulta`: `search`, `category`, `product`, `stores` (1 each). `stores` is in
    stock / out of stock for one shade at the 10 stores nearest a ZIP.
  - `aldi`: `search`, `product`, `stores` (1 each). Pass `store_id` or `zip`;
    `service_type` picks the in-store (default), pickup or delivery price.
  - `micro_center`: `search`, `product` (2 each), `stores` (1). Stock is per
    3-digit `store_id` (web store 029 when omitted), capped at 25+.
  - `walgreens`: `search`, `product`, `stores` (2 each), `stock` (4, up to 20
    stores). Prices are national.
  - `cvs`: `search`, `product`, `stock` (1 each, `stock` up to 20 SKUs). No
    store locator; `search` defaults to store 7019. `product` can take 10-30+
    seconds, so its request timeout is raised to 120s.

### Changed in 0.31.0

- **Four new store-level retail namespaces, 21 methods** (sync and async). Every
  method answers for one store or club you choose.
  - `lowes`: `search`, `product`, `stores` (2 credits each), `reviews` (1).
    `store_id` and the store's `zip` are required on `search` and `product`;
    `search(on_sale=True)` returns that store's deals.
  - `sams_club`: `search`, `product`, `clubs`, `savings`, `category`, `reviews`
    (1 each). `product(club_id=...)` prices and stocks one club; clearance is
    `category("1150109")`.
  - `canadian_tire`: `search`, `product`, `stores`, `availability` (up to 50
    SKUs), `clearance`, `deals` (1 each). `store_id` is required except on
    `stores`.
  - `dollar_general`: `search`, `product`, `stores` (pass `upc` for per-store
    unit counts at up to 25 stores), `deals` (`on_sale` or `clearance`),
    `coupons` (1 each).

### Changed in 0.27.0

- **New `target.availability(tcin, zip, radius=None, store_id=None)`.** In-store
  stock for one product at every Target store near a 5-digit US ZIP: units,
  in-store, pickup, curbside and ship-to-store status, distance, address and
  hours, up to 20 stores. `store_id` narrows the result to one store. 1 credit.

  ```python
  stock = client.target.availability("85978609", "79407")
  for s in stock["data"]["stores"]:
      print(s["store_id"], s["name"], s["quantity"], s["in_store"], s["pickup"])
  ```
- `store_id` on `target.search`, `category`, `product` and `reviews` sets the
  store for prices only; its docstring no longer mentions availability. No
  behaviour change.

### Changed in 0.26.2

- `chatgpt.prompt` now costs 2 credits per answered prompt. Gemini stays at 5.

### Changed in 0.26.1

- `chatgpt.prompt` now costs 1 credit per answered prompt (was 5). Gemini stays at 5.

### Changed in 0.26.0

- New `chatgpt.prompt` and `gemini.prompt` (sync and async): send a prompt, get the assistant's
  answer with cited sources, web searches (ChatGPT) and recommended products
  (`POST /api/v1/chatgpt/prompt`, `POST /api/v1/gemini/prompt`). 5 credits per answered prompt at launch.
- Endpoints can now declare a minimum request timeout; these two raise it to 120s when the
  client's `timeout` is shorter. A longer client timeout is always kept.

### Changed in 0.25.0

- New `google.custom_search` (sync and async): Google search in the Custom Search JSON API
  format (`POST /api/v1/google/customsearch`). Snake_case arguments map to the CSE wire names
  (`site_search` -> `siteSearch`, `date_restrict` -> `dateRestrict`, ...). 1 credit.

### Changed in 0.24.1

- Docstring wording only: parameter notes describe what each endpoint returns. No price, parameter or behavior changed.

### Changed in 0.24.0

- **Instagram is cheaper.** Typical costs are now 1-2 credits instead of 8-10:
  `profile`, `user_reels`, `user_tagged` and `music_posts` 1 (`user_reels` /
  `user_tagged` 2 the first time a username is looked up), everything else 2.
  `search_users` / `search_hashtags` with a `cursor` cost 8. Any call can cost
  up to 10 when it needs extra work; `credits_used` is always the exact charge.
- **8 new Instagram methods**, sync and async:
  `user_highlights(*, username=None, user_id=None)`,
  `highlight_stories(highlight_id)`,
  `user_similar(*, username=None, user_id=None)`,
  `post_likers(*, shortcode=None, url=None)`,
  `search_reels(keyword, *, cursor=None)`, `search_music(keyword)`,
  `music_posts(music_id, *, cursor=None)` and `search_locations(keyword)`.
- `user_posts` still returns its existing shape: items under `data.data.items`,
  next page via `data.pagination_token`.

```python
hl = client.instagram.user_highlights(username="natgeo")
stories = client.instagram.highlight_stories("highlight:18149897764550869")
track_reels = client.instagram.music_posts("1747512212697470")
```

### Changed in 0.23.0

- **`client.extract` is now a callable namespace.** `client.extract(url,
  format=..., mode=...)` works exactly as before (same signature, same request
  on the wire, sync and async), and the same object adds the website map,
  crawl and batch operations: `extract.map`, `extract.crawl`,
  `extract.crawl_status`, `extract.cancel_crawl`, `extract.batch`,
  `extract.batch_status`, `extract.cancel_batch`. `crawl` and `batch` take
  `wait=True` to poll until done and return every result. See example 17b.
- **`scavio.verify_webhook(secret, header, body)`** verifies the signed
  completion webhooks crawl and batch jobs send.
- New `ScavioJobTimeoutError` (a `ScavioTimeoutError`) when `wait_timeout`
  elapses; it carries `job_id`.
- **`tiktok.video_transcript(video_id=None, *, url=None, language=None)`**:
  the spoken-word transcript of a TikTok video as timestamped segments and full
  text, 1 credit. Returns `available: false` for videos with no spoken captions.
- 2xx responses other than 200 (a job's 202) are now treated as success.

```python
site = client.extract.map("https://scavio.dev", limit=50)
crawl = client.extract.crawl("https://scavio.dev/docs", max_pages=2, wait=True)
words = client.tiktok.video_transcript("7609177768793787679")
```

### Changed in 0.22.0

- **19 new methods across TikTok, YouTube, Reddit and X, 1 credit each.**
  - `tiktok`: `trending_searches()`, `trending_videos()` (about 6 videos per
    call whatever `count` says), `search_suggestions(keyword)`,
    `music(music_id)`, `music_videos(music_id)` (`count` is ignored by the source site,
    about 14 per page), `search_music(keyword)`, `music_chart()` (Top 50 or
    Viral 50, one global chart), `user_similar(sec_user_id)`,
    `user_playlists(sec_user_id)`, `playlist_videos(playlist_id)`,
    `user_live(username)` (an unknown username is a billed 404) and
    `user_region(username)` (an unknown username is an unbilled 404; also
    returns `sec_user_id`). These return TikTok's raw payload: large numeric
    ids can lose precision as JSON numbers, so use `id_str` / `sec_uid`.
  - `youtube`: `community_post(post_id)`, `community_post_comments(post_id)`.
  - `reddit`: `search_comments(query)` (sort `RELEVANCE`, `HOT`, `TOP` or
    `NEW`), `search_subreddits(query)`.
  - `x`: `search_communities(keyword)`, `community(community_id)`,
    `community_tweets(community_id)` (ranking `Relevance` or `Recency`).
- `youtube.transcript` now costs 5 credits (was 8); the docstring says so.

```python
chart = client.tiktok.music_chart(chart="viral", count=10)
region = client.tiktok.user_region("mrbeast")
similar = client.tiktok.user_similar(region["data"]["sec_user_id"])
threads = client.reddit.search_comments("web scraping api", sort="NEW")
posts = client.x.community_tweets("1508567430188126209", ranking="Recency")
```

### Changed in 0.21.1

- README: Mercado Libre docs and landing page links; wording cleanup. No
  behavior changes.

### Changed in 0.21.0

- **New `mercadolibre` namespace, 5 methods.** `search` (keyword or seller in
  Mexico, Brazil, Argentina or Colombia; condition, price, discount, free
  shipping, Full fulfillment, official store and interest-free installment
  filters; relevance or price sort; 2 credits), `product` (buy-box seller,
  variations, star distribution, specs; 2), `reviews` (15 per page with a star
  filter; 1), `questions` (buyer questions with seller answers; 2) and
  `best_sellers` (top 20 in a category, not Brazil; 2). `country` is required
  on `search` and `best_sellers` and is keyword-only. See example 23 above.
- `realtor.search(keywords=...)` docstring: a listing must contain ALL the
  keywords, so each extra keyword narrows the results.

### Changed in 0.20.1

- README: Realtor.com and Rightmove docs links; Rightmove sold prices cover
  England and Wales only, and search pages return 24-25 rows (the
  `rightmove.search(page=...)` docstring now says so). No behavior changes.

### Changed in 0.20.0

- **New `realtor` namespace, 6 methods, 1 credit each.** `search` (for sale,
  pending, for rent or sold by location, radius or agent; price, beds, baths,
  sqft, lot, garage, HOA, year built, property type, recency, listing-text
  keywords and more; up to 200 rows per call), `property` (price and tax
  history, valuations, schools, risk, listing agent), `locations`, `market`,
  `agents` and `agent`.
- **New `rightmove` namespace, 7 methods, 1 credit each.** `locations`,
  `search` (buy or rent by location, place name or branch), `property`, `sold`
  (sale history since 1995 per address plus an area summary), `sold_property`,
  `agents` and `agent`. See example 22 above.

### Changed in 0.19.1

- `trustpilot.category(min_trust_score=...)` docstring corrected: the filter
  is a minimum star rating (3, 4 or 4.5). Trustpilot rounds TrustScore to
  stars, so 4 includes TrustScore 3.8 and up. No code changes.

### Changed in 0.19.0

- **New `trustpilot` namespace, 6 methods, 2 credits each.** `search`
  (businesses by keyword, up to 100 per page), `business` (full profile by
  domain or Trustpilot URL), `reviews` (stars, language, date range, sort,
  verified-only, with-replies, topics and text filters; up to 200 per filter
  combination), `categories` (the tree or a name lookup), `category` (ranked
  businesses with sort, minimum star rating and claimed-only) and `review` (one
  review by id). See example 21 above.

### Changed in 0.18.1

- Documentation links only; no code changes. The client already identifies
  itself on every call with `User-Agent: scavio-python/<version>` and
  `X-Client-Source: scavio-python`.

### Changed in 0.18.0

- **New `costco` namespace, 13 methods.** `search`, `category`, `categories`,
  `product` (up to 20 ids per call), `prices` (online vs in-warehouse price at up
  to 10 warehouses), `availability` (in-warehouse stock status), `reviews`,
  `warehouses`, `gas`, `coupons` (the member coupon book), `deals`
  (new, while_supplies_last, treasure_hunt, member_favorites, online_only,
  on_sale), `clearance` (price-code markdown finder) and `autocomplete`. See
  example 20 above.

### Changed in 0.17.0

- **Walmart store targeting.** `walmart.stores(zipcode, domain=...)` is new: it
  returns the Walmart stores near a US ZIP (walmart.com) or a Canadian postal
  code (`domain="ca"`, walmart.ca), nearest first, each with its `store_id`.
  Pass that `store_id` together with `delivery_zip` to `walmart.search()` or
  `walmart.product()` on the same domain to get that store's assortment and
  availability; `data.location` echoes the store used. Store-targeted calls
  cost 2 credits and take 10-60 seconds, so give them a generous timeout.
  `walmart.product()` also accepts `domain="ca"`, together with a store pair.

  ```python
  stores = client.walmart.stores("50036")
  store_id = stores["data"]["stores"][0]["store_id"]  # "1389", Boone Supercenter
  milk = client.walmart.search("whole milk", delivery_zip="50036", store_id=store_id)
  print(milk["data"]["location"])  # {"city": "Boone", "state": "IA", "store_id": "1389", ...}
  ```
- `delivery_zip` and `store_id` are no longer retired; `device` is now the only
  retired Walmart parameter.

### Changed in 0.16.0

- **`max_requests_per_second` now accepts up to 50** (it was capped at 10),
  matching the raised per-plan request limits -- the top plan allows 50, so
  the old ceiling rejected a value the plan entitled you to. The default is
  still 1, and the bound now lives in one place
  (`scavio._ratelimit.MAX_REQUESTS_PER_SECOND`) shared by the sync and async
  clients.

### Changed in 0.15.0

- **21 new namespaces with 85 endpoints**: Threads, Kuaishou, eBay, Target,
  Home Depot, Zillow, Redfin, Booking.com, Tripadvisor, Airbnb, Yelp, Indeed,
  Glassdoor, Apple App Store, Google Play, SEC EDGAR, Companies House, G2,
  Capterra, Google Ads Transparency and the Meta Ad Library. With the Walmart
  rebuild and `extract` below, that is 93 endpoints in this batch and 195 in the
  SDK. Every method is typed and documented inline, on both the sync and async
  clients.
- **`client.extract(url, format=..., mode=...)` is new, and is a top-level
  method, not a namespace.** Reading an arbitrary URL is a core capability
  rather than a platform, so it is `client.extract(...)`, never
  `client.extract.extract(...)`.
- **Walmart grew from 2 endpoints to 7** (`reviews`, `category`, `offers`,
  `seller`, `seller_products` are new) and `search`/`product` changed shape.
  `device`, `delivery_zip` and `store_id` are retired: the API answers 200 with
  a top-level `warnings` array if you send them through `**extra`. `domain`
  (`com` | `ca` | `com.mx`) is new on `search` and `category`, and it is the
  price-bearing parameter. `page` supersedes `start_page`, which stays as a
  deprecated alias.
- **Walmart `min_price` / `max_price` widened from `int` to `float`.** The
  backend was always `z.number()`, so `19.99` was always accepted; the old
  annotation was simply wrong. No runtime behaviour changed.
- **Four surfaces are body-priced and their docstrings say so** instead of
  quoting a flat price: Walmart (`com.mx` costs 2), Threads (4 credits when
  addressed by `username` instead of `user_id`), Kuaishou (1, 2, 10 or 40 per
  endpoint) and `extract` (`mode="ultra"` costs 2).
- Some caveats worth knowing before you write a loop: eBay `sold=True` returns
  `total_results: null`; Meta Ad Library pages are 30 ads then 10, and the
  cursor ignores every other filter; Capterra `search` does not paginate at all;
  Apple App Store `search` has no pagination either (raise `limit`, up to 200);
  Airbnb prices exist only on `search`, never on `listing`.

### Changed in 0.14.0

- `reddit.post()` now takes `post_id` as well as `url` -- pass either one. `url`
  stays the first positional argument, so existing calls are unaffected.
  The response is a flat post object and carries no comments; use
  `reddit.post_comments()` for those.
- `youtube.shorts(sort_by=...)` is now typed as
  `relevance | date | view_count | rating` instead of a free-form string.
- `youtube.search()` lost its `location` flag. It was never part of the backend
  schema, so it was silently dropped rather than filtering anything.

### Amazon changed in 0.12.0 (breaking)

The Amazon API now returns a normalized shape instead of the previous raw
payload.

- `search` returns `{query, page, total_results, total_results_text, count, products[], filters[], related_searches[]}`.
  Each product is `{asin, title, url, image, price, currency, rating, reviews_count, is_sponsored, position, badge, sales_volume, delivery{is_free, date, fastest_date}}`.
- `product` returns flat fields: `price`, `list_price`, `currency`, `rating`, `reviews_count`, `features`, `images`, `videos`, `variants`, `specifications`, `best_sellers_rank`, `shipping`, and more. The old `buybox[]` array no longer exists -- use `offers` for per-seller pricing.
- `offers` is new: every seller for one ASIN, with `price`, `condition`, `seller_name`, `is_buy_box_winner`, `is_fulfilled_by_amazon`, and delivery windows.
- `country` (ISO 3166-1 alpha-2: `us`, `gb`, `de`) is the marketplace selector and replaces `domain`. `page` replaces `start_page`. The old names still work as deprecated aliases.
- Nine parameters were removed: `language`, `currency`, `device`, `sort_by`, `pages`, `category_id`, `merchant_id`, `zip_code`, `autoselect_variant`. `sort_by` in particular was verified to be ignored by the marketplace, so result sorting is not available at any layer. Sending one of them anyway (via `**extra`) still returns 200, with a top-level `warnings` array explaining what was ignored.
- `options` still returns `domains` and `countries`; `languages` and `currencies` are now always empty, because neither is a request parameter any more.

## Links

- [Website](https://scavio.dev?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
- [Documentation](https://docs.scavio.dev)
- [Dashboard & API Keys](https://dashboard.scavio.dev/sign-up?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)
- [API Reference](https://docs.scavio.dev/api-reference)
- [Compare Scavio vs alternatives](https://scavio.dev/compare?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme)

## License

MIT


## About Scavio

[Scavio](https://scavio.dev?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme) is a unified [search API](https://scavio.dev/docs/search-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme) built for AI agents — one API key, structured JSON. A real-time [Tavily alternative](https://scavio.dev/alternatives/tavily?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme) and [SerpAPI alternative](https://scavio.dev/alternatives/serpapi?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme) with data from:

- [Google Search API](https://scavio.dev/google-search-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme) — SERP results, news, images, maps, and knowledge graph
- [Amazon Product API](https://scavio.dev/amazon-product-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme) and [Walmart Product API](https://scavio.dev/walmart-product-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme) — product search and details
- [YouTube API](https://scavio.dev/youtube-transcript-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme), [TikTok API](https://scavio.dev/tiktok-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme), and [Instagram API](https://scavio.dev/instagram-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme) — video and social media data
- [TikTok Shop API](https://scavio.dev/docs/tiktok-shop-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme) — product search, detail, reviews, categories, and shop catalogs
- [Reddit API](https://scavio.dev/reddit-api?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme) — posts, comments, subreddits, and trending
- [X API](https://scavio.dev/docs/x-search?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme) and [LinkedIn API](https://scavio.dev/docs/linkedin-person?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme) — tweets, profiles, companies, and jobs

For a detailed head-to-head breakdown, see [Tavily vs Scavio](https://scavio.dev/compare/tavily/vs-scavio?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).

Get a free [API key](https://dashboard.scavio.dev/sign-up?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme) and explore the [documentation](https://scavio.dev/docs/introduction?utm_source=pypi-scavio&utm_medium=package&utm_campaign=readme).
