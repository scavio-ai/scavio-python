from __future__ import annotations

from typing import Any, Optional, Sequence

from ._batch import BatchNamespace
from ._exceptions import ScavioError
from ._extract import ExtractNamespace
from ._http import BASE_URL, DEFAULT_TIMEOUT, _resolve_api_key, sync_request
from ._namespaces_sync import (
    _AbercrombieNamespace,
    _AcademyNamespace,
    _AcehardwareNamespace,
    _ActionNamespace,
    _AdidasNamespace,
    _AdoramaNamespace,
    _AdsNamespace,
    _AffordablehousingNamespace,
    _AirbnbNamespace,
    _AlbertHeijnNamespace,
    _AlbertsonsNamespace,
    _AldiNamespace,
    _Alibaba1688Namespace,
    _AlibabaNamespace,
    _AliExpressNamespace,
    _AllegroNamespace,
    _AmazonNamespace,
    _AmericaneagleNamespace,
    _AnkorstoreNamespace,
    _AntonlineNamespace,
    _ApartmentlistNamespace,
    _AppStoreNamespace,
    _ArgosNamespace,
    _AsdaNamespace,
    _AshleyNamespace,
    _AsicsNamespace,
    _AsosNamespace,
    _AsusNamespace,
    _AtacadaoNamespace,
    _AutotraderNamespace,
    _AutozoneNamespace,
    _BarnesandnobleNamespace,
    _BathandbodyworksNamespace,
    _BedbathbeyondNamespace,
    _BehanceNamespace,
    _BelkNamespace,
    _BestBuyNamespace,
    _BhphotoNamespace,
    _BigWNamespace,
    _BjsNamespace,
    _BlueskyNamespace,
    _BolcomNamespace,
    _BonanzaNamespace,
    _BookingNamespace,
    _BooksamillionNamespace,
    _BootbarnNamespace,
    _BootsNamespace,
    _BoseNamespace,
    _BoticarioNamespace,
    _BringatrailerNamespace,
    _BrotherNamespace,
    _BstockNamespace,
    _BuildabearNamespace,
    _BunningsNamespace,
    _BuscapeNamespace,
    _CanadacomputersNamespace,
    _CanadianTireNamespace,
    _CanakitNamespace,
    _CanonNamespace,
    _CapterraNamespace,
    _CargurusNamespace,
    _CarmaxNamespace,
    _CarrefourbrNamespace,
    _CarrefourNamespace,
    _CarscomNamespace,
    _CarvanaNamespace,
    _CasasbahiaNamespace,
    _CdiscountNamespace,
    _CeaNamespace,
    _CentauroNamespace,
    _ChatGPTNamespace,
    _ChewyNamespace,
    _CoachNamespace,
    _CobasiNamespace,
    _ColesNamespace,
    _ColumbiaNamespace,
    _CompaniesHouseNamespace,
    _CompanyNamespace,
    _CompassNamespace,
    _CorsairNamespace,
    _CostcoNamespace,
    _CostwayNamespace,
    _CrocsNamespace,
    _CultbeautyNamespace,
    _CurrysNamespace,
    _CurtsyNamespace,
    _CvsNamespace,
    _DafitiNamespace,
    _DartyNamespace,
    _DecathlonNamespace,
    _DellNamespace,
    _DepopNamespace,
    _DermstoreNamespace,
    _DeviantArtNamespace,
    _DhgateNamespace,
    _DicksNamespace,
    _DigikeyNamespace,
    _DiscogsNamespace,
    _DiscordNamespace,
    _DiscountTireNamespace,
    _DiscourseNamespace,
    _DisneystoreNamespace,
    _DollarGeneralNamespace,
    _DollarTreeNamespace,
    _DoordashNamespace,
    _DoubanNamespace,
    _DouglasNamespace,
    _DouyinNamespace,
    _DribbbleNamespace,
    _DysonNamespace,
    _EbayNamespace,
    _EbidNamespace,
    _EdmundsNamespace,
    _ElCorteInglesNamespace,
    _EnjoeiNamespace,
    _EntertainmentearthNamespace,
    _EstantevirtualNamespace,
    _EstatesalesNamespace,
    _EtsyNamespace,
    _ExpediaNamespace,
    _ExtraspaceNamespace,
    _FacebookNamespace,
    _FamilydollarNamespace,
    _FanaticsNamespace,
    _FarmandfleetNamespace,
    _FashionnovaNamespace,
    _FergusonNamespace,
    _FivebelowNamespace,
    _FnacNamespace,
    _FootlockerNamespace,
    _G2Namespace,
    _GabNamespace,
    _GapNamespace,
    _GeminiNamespace,
    _GithubNamespace,
    _GlassdoorNamespace,
    _GlobalindustrialNamespace,
    _GoatNamespace,
    _GoodreadsNamespace,
    _GoogleAdsNamespace,
    _GoogleNamespace,
    _GooglePlayNamespace,
    _GrailedNamespace,
    _HackerNewsNamespace,
    _HallmarkNamespace,
    _HarborFreightNamespace,
    _HarleydavidsonNamespace,
    _HebNamespace,
    _HemaNamespace,
    _HersheysNamespace,
    _HmNamespace,
    _HmvNamespace,
    _HomeDepotNamespace,
    _HotpadsNamespace,
    _HottopicNamespace,
    _HpstoreNamespace,
    _IherbNamespace,
    _IkeaNamespace,
    _IlvaNamespace,
    _IndeedNamespace,
    _InstacartNamespace,
    _InstagramNamespace,
    _JbHifiNamespace,
    _JcpenneyNamespace,
    _JellycatNamespace,
    _JourneysNamespace,
    _JuejinNamespace,
    _JumboNamespace,
    _KabumNamespace,
    _KbbNamespace,
    _KleinanzeigenNamespace,
    _KohlsNamespace,
    _KrogerNamespace,
    _KuaishouNamespace,
    _LandsendNamespace,
    _LemmyNamespace,
    _LennarNamespace,
    _LenovoNamespace,
    _LeroymerlinNamespace,
    _LgNamespace,
    _LinkedInNamespace,
    _LiquidationNamespace,
    _LlbeanNamespace,
    _LobstersNamespace,
    _LondondrugsNamespace,
    _LookfantasticNamespace,
    _LouisvuittonNamespace,
    _LowEndTalkNamespace,
    _LowesNamespace,
    _LululemonNamespace,
    _MacysNamespace,
    _MagaluNamespace,
    _MaisonsDuMondeNamespace,
    _MarksNamespace,
    _MarktplaatsNamespace,
    _MastodonNamespace,
    _McmasterNamespace,
    _MediaExpertNamespace,
    _MediaMarktNamespace,
    _MediumNamespace,
    _MeijerNamespace,
    _MenardsNamespace,
    _MercadoLibreNamespace,
    _MercariNamespace,
    _MercatoNamespace,
    _MetaAdsNamespace,
    _MetroNamespace,
    _MichaelkorsNamespace,
    _MichaelsNamespace,
    _MicroCenterNamespace,
    _MicrosoftstoreNamespace,
    _MouserNamespace,
    _MovotoNamespace,
    _MscNamespace,
    _MsiNamespace,
    _NaturaNamespace,
    _NeimanmarcusNamespace,
    _NellisNamespace,
    _NetshoesNamespace,
    _NeweggNamespace,
    _NextdoorNamespace,
    _NikeNamespace,
    _NintendoNamespace,
    _NodeSeekNamespace,
    _NordstromNamespace,
    _NordstromRackNamespace,
    _NotinoNamespace,
    _OfferupNamespace,
    _OfficedepotNamespace,
    _OlxNamespace,
    _OnbuyNamespace,
    _OnrunningNamespace,
    _OreillyNamespace,
    _OttoNamespace,
    _OverclockersNamespace,
    _OverstockNamespace,
    _PacsunNamespace,
    _PandoraNamespace,
    _PartycityNamespace,
    _PatreonNamespace,
    _PcComponentesNamespace,
    _PcexpressNamespace,
    _PetcoNamespace,
    _PetsmartNamespace,
    _PetzNamespace,
    _PichauNamespace,
    _PinterestNamespace,
    _PishopNamespace,
    _PlaystationdirectNamespace,
    _PokemoncenterNamespace,
    _PoshmarkNamespace,
    _ProductHuntNamespace,
    _PttNamespace,
    _PublicstorageNamespace,
    _PublixNamespace,
    _QuillNamespace,
    _QvcNamespace,
    _RackroomshoesNamespace,
    _RakutenNamespace,
    _RalphlaurenNamespace,
    _RazerNamespace,
    _RdsaudeNamespace,
    _RealtorNamespace,
    _ReclameaquiNamespace,
    _RedditNamespace,
    _RedfinNamespace,
    _ReiNamespace,
    _RennerNamespace,
    _RentcafeNamespace,
    _RentcomNamespace,
    _ReverbNamespace,
    _RevolveNamespace,
    _RiachueloNamespace,
    _RightmoveNamespace,
    _RockautoNamespace,
    _RonaNamespace,
    _RscomponentsNamespace,
    _SainsburysNamespace,
    _SaksNamespace,
    _SallybeautyNamespace,
    _SamsClubNamespace,
    _SamsungNamespace,
    _ScanNamespace,
    _ScheelsNamespace,
    _SECNamespace,
    _SephoraNamespace,
    _SharkninjaNamespace,
    _ShopeeNamespace,
    _ShopifyNamespace,
    _ShoppersdrugmartNamespace,
    _SimilarwebNamespace,
    _SkatewarehouseNamespace,
    _SkechersNamespace,
    _SnapchatNamespace,
    _SpacenkNamespace,
    _SparkfunNamespace,
    _SpecsNamespace,
    _SpencersNamespace,
    _SportchekNamespace,
    _SportsmansNamespace,
    _SsenseNamespace,
    _SspaiNamespace,
    _StackOverflowNamespace,
    _StaplesNamespace,
    _StockXNamespace,
    _StoneislandNamespace,
    _StreeteasyNamespace,
    _SubitoNamespace,
    _SubstackNamespace,
    _SupplyhouseNamespace,
    _SupremeNamespace,
    _SweetwaterNamespace,
    _TackledirectNamespace,
    _TalabatNamespace,
    _TargetNamespace,
    _TaylormadeNamespace,
    _TcgplayerNamespace,
    _TelegramNamespace,
    _TemuNamespace,
    _TerabyteNamespace,
    _TescoNamespace,
    _TheworksNamespace,
    _ThreadsNamespace,
    _ThredupNamespace,
    _ThriftbooksNamespace,
    _TikTokNamespace,
    _TikTokShopNamespace,
    _TitleistNamespace,
    _TjmaxxNamespace,
    _ToutiaoNamespace,
    _TractorsupplyNamespace,
    _TrademeNamespace,
    _TraderaNamespace,
    _TrendyolNamespace,
    _TripadvisorNamespace,
    _TruecarNamespace,
    _TruliaNamespace,
    _TrustpilotNamespace,
    _TruthSocialNamespace,
    _TumblrNamespace,
    _TwitchNamespace,
    _UbereatsNamespace,
    _UbiquitiNamespace,
    _UggNamespace,
    _UhaulNamespace,
    _UltaNamespace,
    _UnderarmourNamespace,
    _UniqloNamespace,
    _V2exNamespace,
    _VeepeeNamespace,
    _VerizonNamespace,
    _VestiaireNamespace,
    _VevorNamespace,
    _VictoriassecretNamespace,
    _VidaxlNamespace,
    _VintedNamespace,
    _VkNamespace,
    _VrboNamespace,
    _WalgreensNamespace,
    _WallapopNamespace,
    _WalmartNamespace,
    _WaterstonesNamespace,
    _WayfairNamespace,
    _WechatChannelsNamespace,
    _WechatNamespace,
    _WeiboNamespace,
    _WhatnotNamespace,
    _WholeFoodsNamespace,
    _WilliamssonomaNamespace,
    _WoolworthsNamespace,
    _WootNamespace,
    _WorldmarketNamespace,
    _XiaohongshuNamespace,
    _XNamespace,
    _YelpNamespace,
    _YesstyleNamespace,
    _YetiNamespace,
    _YouTubeNamespace,
    _ZapposNamespace,
    _ZaraNamespace,
    _ZhihuNamespace,
    _ZillowNamespace,
    _ZoroNamespace,
)
from ._params import build_body
from ._ratelimit import MAX_REQUESTS_PER_SECOND, SyncRateLimiter
from ._retry import RetryConfig
from ._spec import ENDPOINTS
from ._tools import ToolsNamespace
from ._types import UsageResponse


class ScavioClient:
    """Synchronous client for the Scavio Search API.

    A unified API over 31 providers: search and SERP (Google), retail (Amazon,
    Walmart, eBay, Target, Home Depot), social and video (YouTube, Reddit, X,
    TikTok, TikTok Shop, Instagram, LinkedIn, Threads, Kuaishou), travel and
    local (Booking.com, Tripadvisor, Airbnb, Yelp), real estate (Zillow,
    Redfin), jobs and employers (Indeed, Glassdoor), app stores (Apple App
    Store, Google Play), business registries (SEC EDGAR, Companies House),
    software reviews (G2, Capterra), and ad transparency (Google Ads, Meta Ad
    Library). Every provider is exposed as a namespace (``client.google``,
    ``client.amazon``, ...) whose methods return the raw JSON response as a
    ``dict``.

    ``client.extract`` is the one exception: reading arbitrary URLs is a core
    capability rather than a platform. Call it for one page
    (``client.extract(url)``) or use ``client.extract.map`` / ``.crawl`` /
    ``.batch`` (and their status and cancel calls) for whole sites and URL lists.

    Args:
        api_key: Your Scavio API key. Falls back to the ``SCAVIO_API_KEY``
            environment variable when omitted.
        base_url: API base URL (default ``https://api.scavio.dev``).
        timeout: Per-request timeout in seconds.
        max_requests_per_second: Client-side rate limit; must be 1-50.
        max_retries: Automatic retries for 429/5xx and network errors
            (exponential backoff with jitter). ``0`` disables retries.

    Example:
        >>> from scavio import ScavioClient
        >>> with ScavioClient(api_key="sk_...") as client:
        ...     results = client.google.search("openai", gl="us", hl="en")
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        *,
        base_url: str = BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        max_requests_per_second: int = 1,
        max_retries: int = 2,
    ) -> None:
        if not 1 <= max_requests_per_second <= MAX_REQUESTS_PER_SECOND:
            raise ScavioError(
                f"max_requests_per_second must be between 1 and {MAX_REQUESTS_PER_SECOND}"
            )
        self._api_key = _resolve_api_key(api_key)
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout
        self._rate_limiter = SyncRateLimiter(max_requests_per_second)
        self._retry = RetryConfig(max_retries=max_retries)

        self.google = _GoogleNamespace(self)
        self.amazon = _AmazonNamespace(self)
        self.walmart = _WalmartNamespace(self)
        self.youtube = _YouTubeNamespace(self)
        self.reddit = _RedditNamespace(self)
        self.x = _XNamespace(self)
        self.tiktok = _TikTokNamespace(self)
        self.instagram = _InstagramNamespace(self)
        self.linkedin = _LinkedInNamespace(self)
        self.tiktok_shop = _TikTokShopNamespace(self)
        self.threads = _ThreadsNamespace(self)
        self.kuaishou = _KuaishouNamespace(self)
        self.ebay = _EbayNamespace(self)
        self.target = _TargetNamespace(self)
        self.home_depot = _HomeDepotNamespace(self)
        self.zillow = _ZillowNamespace(self)
        self.booking = _BookingNamespace(self)
        self.tripadvisor = _TripadvisorNamespace(self)
        self.indeed = _IndeedNamespace(self)
        self.airbnb = _AirbnbNamespace(self)
        self.glassdoor = _GlassdoorNamespace(self)
        self.yelp = _YelpNamespace(self)
        self.app_store = _AppStoreNamespace(self)
        self.google_play = _GooglePlayNamespace(self)
        self.sec = _SECNamespace(self)
        self.redfin = _RedfinNamespace(self)
        self.companies_house = _CompaniesHouseNamespace(self)
        self.g2 = _G2Namespace(self)
        self.capterra = _CapterraNamespace(self)
        self.google_ads = _GoogleAdsNamespace(self)
        self.meta_ads = _MetaAdsNamespace(self)
        self.costco = _CostcoNamespace(self)
        self.decathlon = _DecathlonNamespace(self)
        self.specs = _SpecsNamespace(self)
        self.lowes = _LowesNamespace(self)
        self.sams_club = _SamsClubNamespace(self)
        self.canadian_tire = _CanadianTireNamespace(self)
        self.dollar_general = _DollarGeneralNamespace(self)
        self.sephora = _SephoraNamespace(self)
        self.ulta = _UltaNamespace(self)
        self.aldi = _AldiNamespace(self)
        self.micro_center = _MicroCenterNamespace(self)
        self.walgreens = _WalgreensNamespace(self)
        self.cvs = _CvsNamespace(self)
        self.whole_foods = _WholeFoodsNamespace(self)
        self.harbor_freight = _HarborFreightNamespace(self)
        self.petsmart = _PetsmartNamespace(self)
        self.petco = _PetcoNamespace(self)
        self.iherb = _IherbNamespace(self)
        self.chewy = _ChewyNamespace(self)
        self.menards = _MenardsNamespace(self)
        self.nordstrom = _NordstromNamespace(self)
        self.nordstrom_rack = _NordstromRackNamespace(self)
        self.best_buy = _BestBuyNamespace(self)
        self.tcgplayer = _TcgplayerNamespace(self)
        self.vinted = _VintedNamespace(self)
        self.macys = _MacysNamespace(self)
        self.saks = _SaksNamespace(self)
        self.kohls = _KohlsNamespace(self)
        self.jcpenney = _JcpenneyNamespace(self)
        self.dicks = _DicksNamespace(self)
        self.footlocker = _FootlockerNamespace(self)
        self.fanatics = _FanaticsNamespace(self)
        self.carrefour = _CarrefourNamespace(self)
        self.allegro = _AllegroNamespace(self)
        self.olx = _OlxNamespace(self)
        self.company = _CompanyNamespace(self)
        self.trustpilot = _TrustpilotNamespace(self)
        self.realtor = _RealtorNamespace(self)
        self.rightmove = _RightmoveNamespace(self)
        self.mercadolibre = _MercadoLibreNamespace(self)
        self.chatgpt = _ChatGPTNamespace(self)
        self.gemini = _GeminiNamespace(self)
        self.heb = _HebNamespace(self)
        self.kroger = _KrogerNamespace(self)
        self.publix = _PublixNamespace(self)
        self.ikea = _IkeaNamespace(self)
        self.wayfair = _WayfairNamespace(self)
        self.ashley = _AshleyNamespace(self)
        self.maisonsdumonde = _MaisonsDuMondeNamespace(self)
        self.trendyol = _TrendyolNamespace(self)
        self.nintendo = _NintendoNamespace(self)
        self.hm = _HmNamespace(self)
        self.zara = _ZaraNamespace(self)
        self.asos = _AsosNamespace(self)
        self.mercari = _MercariNamespace(self)
        self.bolcom = _BolcomNamespace(self)
        self.uniqlo = _UniqloNamespace(self)
        self.depop = _DepopNamespace(self)
        self.poshmark = _PoshmarkNamespace(self)
        self.thredup = _ThredupNamespace(self)
        self.fashionnova = _FashionnovaNamespace(self)
        self.argos = _ArgosNamespace(self)
        self.mediaexpert = _MediaExpertNamespace(self)
        self.action = _ActionNamespace(self)
        self.hema = _HemaNamespace(self)
        self.autozone = _AutozoneNamespace(self)
        self.instacart = _InstacartNamespace(self)
        self.oreilly = _OreillyNamespace(self)
        self.acehardware = _AcehardwareNamespace(self)
        self.tractorsupply = _TractorsupplyNamespace(self)
        self.michaels = _MichaelsNamespace(self)
        self.nike = _NikeNamespace(self)
        self.staples = _StaplesNamespace(self)
        self.dollartree = _DollarTreeNamespace(self)
        self.discounttire = _DiscountTireNamespace(self)
        self.vevor = _VevorNamespace(self)
        self.nellis = _NellisNamespace(self)
        self.dermstore = _DermstoreNamespace(self)
        self.offerup = _OfferupNamespace(self)
        self.sportchek = _SportchekNamespace(self)
        self.marks = _MarksNamespace(self)
        self.rona = _RonaNamespace(self)
        self.pcexpress = _PcexpressNamespace(self)
        self.spacenk = _SpacenkNamespace(self)
        self.lookfantastic = _LookfantasticNamespace(self)
        self.cultbeauty = _CultbeautyNamespace(self)
        self.yesstyle = _YesstyleNamespace(self)
        self.notino = _NotinoNamespace(self)
        self.douglas = _DouglasNamespace(self)
        self.boots = _BootsNamespace(self)
        self.rockauto = _RockautoNamespace(self)
        self.carscom = _CarscomNamespace(self)
        self.autotrader = _AutotraderNamespace(self)
        self.cargurus = _CargurusNamespace(self)
        self.carmax = _CarmaxNamespace(self)
        self.carvana = _CarvanaNamespace(self)
        self.bringatrailer = _BringatrailerNamespace(self)
        self.rentcom = _RentcomNamespace(self)
        self.trulia = _TruliaNamespace(self)
        self.streeteasy = _StreeteasyNamespace(self)
        self.rentcafe = _RentcafeNamespace(self)
        self.vrbo = _VrboNamespace(self)
        self.truecar = _TruecarNamespace(self)
        self.edmunds = _EdmundsNamespace(self)
        self.kbb = _KbbNamespace(self)
        self.movoto = _MovotoNamespace(self)
        self.hotpads = _HotpadsNamespace(self)
        self.apartmentlist = _ApartmentlistNamespace(self)
        self.compass = _CompassNamespace(self)
        self.affordablehousing = _AffordablehousingNamespace(self)
        self.lennar = _LennarNamespace(self)
        self.extraspace = _ExtraspaceNamespace(self)
        self.publicstorage = _PublicstorageNamespace(self)
        self.estatesales = _EstatesalesNamespace(self)
        self.goodreads = _GoodreadsNamespace(self)
        self.expedia = _ExpediaNamespace(self)
        self.academy = _AcademyNamespace(self)
        self.bathandbodyworks = _BathandbodyworksNamespace(self)
        self.gap = _GapNamespace(self)
        self.rakuten = _RakutenNamespace(self)
        self.bjs = _BjsNamespace(self)
        self.zappos = _ZapposNamespace(self)
        self.newegg = _NeweggNamespace(self)
        self.rei = _ReiNamespace(self)
        self.qvc = _QvcNamespace(self)
        self.barnesandnoble = _BarnesandnobleNamespace(self)
        self.thriftbooks = _ThriftbooksNamespace(self)
        self.uhaul = _UhaulNamespace(self)
        self.williamssonoma = _WilliamssonomaNamespace(self)
        self.belk = _BelkNamespace(self)
        self.abercrombie = _AbercrombieNamespace(self)
        self.llbean = _LlbeanNamespace(self)
        self.sweetwater = _SweetwaterNamespace(self)
        self.bedbathbeyond = _BedbathbeyondNamespace(self)
        self.kabum = _KabumNamespace(self)
        self.magalu = _MagaluNamespace(self)
        self.casasbahia = _CasasbahiaNamespace(self)
        self.buscape = _BuscapeNamespace(self)
        self.rdsaude = _RdsaudeNamespace(self)
        self.reclameaqui = _ReclameaquiNamespace(self)
        self.leroymerlin = _LeroymerlinNamespace(self)
        self.natura = _NaturaNamespace(self)
        self.boticario = _BoticarioNamespace(self)
        self.centauro = _CentauroNamespace(self)
        self.enjoei = _EnjoeiNamespace(self)
        self.atacadao = _AtacadaoNamespace(self)
        self.carrefourbr = _CarrefourbrNamespace(self)
        self.terabyte = _TerabyteNamespace(self)
        self.cobasi = _CobasiNamespace(self)
        self.netshoes = _NetshoesNamespace(self)
        self.estantevirtual = _EstantevirtualNamespace(self)
        self.cea = _CeaNamespace(self)
        self.renner = _RennerNamespace(self)
        self.pichau = _PichauNamespace(self)
        self.dafiti = _DafitiNamespace(self)
        self.riachuelo = _RiachueloNamespace(self)
        self.petz = _PetzNamespace(self)
        self.globalindustrial = _GlobalindustrialNamespace(self)
        self.msc = _MscNamespace(self)
        self.zoro = _ZoroNamespace(self)
        self.bstock = _BstockNamespace(self)
        self.mcmaster = _McmasterNamespace(self)
        self.sallybeauty = _SallybeautyNamespace(self)
        self.liquidation = _LiquidationNamespace(self)
        self.ferguson = _FergusonNamespace(self)
        self.supplyhouse = _SupplyhouseNamespace(self)
        self.digikey = _DigikeyNamespace(self)
        self.mouser = _MouserNamespace(self)
        self.rscomponents = _RscomponentsNamespace(self)
        self.meijer = _MeijerNamespace(self)
        self.aliexpress = _AliExpressNamespace(self)
        self.metro = _MetroNamespace(self)
        self.ankorstore = _AnkorstoreNamespace(self)
        self.veepee = _VeepeeNamespace(self)
        self.alibaba = _AlibabaNamespace(self)
        self.alibaba1688 = _Alibaba1688Namespace(self)
        self.mercato = _MercatoNamespace(self)
        self.coles = _ColesNamespace(self)
        self.woolworths = _WoolworthsNamespace(self)
        self.bunnings = _BunningsNamespace(self)
        self.tesco = _TescoNamespace(self)
        self.sainsburys = _SainsburysNamespace(self)
        self.asda = _AsdaNamespace(self)
        self.marktplaats = _MarktplaatsNamespace(self)
        self.cdiscount = _CdiscountNamespace(self)
        self.otto = _OttoNamespace(self)
        self.mediamarkt = _MediaMarktNamespace(self)
        self.fnac = _FnacNamespace(self)
        self.darty = _DartyNamespace(self)
        self.currys = _CurrysNamespace(self)
        self.pccomponentes = _PcComponentesNamespace(self)
        self.albertheijn = _AlbertHeijnNamespace(self)
        self.jumbo = _JumboNamespace(self)
        self.jbhifi = _JbHifiNamespace(self)
        self.elcorteingles = _ElCorteInglesNamespace(self)
        self.bigw = _BigWNamespace(self)
        self.goat = _GoatNamespace(self)
        self.stockx = _StockXNamespace(self)
        self.ssense = _SsenseNamespace(self)
        self.vestiaire = _VestiaireNamespace(self)
        self.ebid = _EbidNamespace(self)
        self.bonanza = _BonanzaNamespace(self)
        self.discogs = _DiscogsNamespace(self)
        self.whatnot = _WhatnotNamespace(self)
        self.grailed = _GrailedNamespace(self)
        self.curtsy = _CurtsyNamespace(self)
        self.reverb = _ReverbNamespace(self)
        self.shopify = _ShopifyNamespace(self)
        self.hottopic = _HottopicNamespace(self)
        self.spencers = _SpencersNamespace(self)
        self.partycity = _PartycityNamespace(self)
        self.fivebelow = _FivebelowNamespace(self)
        self.familydollar = _FamilydollarNamespace(self)
        self.officedepot = _OfficedepotNamespace(self)
        self.quill = _QuillNamespace(self)
        self.tjmaxx = _TjmaxxNamespace(self)
        self.albertsons = _AlbertsonsNamespace(self)
        self.skatewarehouse = _SkatewarehouseNamespace(self)
        self.booksamillion = _BooksamillionNamespace(self)
        self.disneystore = _DisneystoreNamespace(self)
        self.buildabear = _BuildabearNamespace(self)
        self.hallmark = _HallmarkNamespace(self)
        self.entertainmentearth = _EntertainmentearthNamespace(self)
        self.journeys = _JourneysNamespace(self)
        self.pacsun = _PacsunNamespace(self)
        self.rackroomshoes = _RackroomshoesNamespace(self)
        self.scheels = _ScheelsNamespace(self)
        self.farmandfleet = _FarmandfleetNamespace(self)
        self.tackledirect = _TackledirectNamespace(self)
        self.adidas = _AdidasNamespace(self)
        self.coach = _CoachNamespace(self)
        self.crocs = _CrocsNamespace(self)
        self.onrunning = _OnrunningNamespace(self)
        self.underarmour = _UnderarmourNamespace(self)
        self.yeti = _YetiNamespace(self)
        self.sharkninja = _SharkninjaNamespace(self)
        self.titleist = _TitleistNamespace(self)
        self.taylormade = _TaylormadeNamespace(self)
        self.harleydavidson = _HarleydavidsonNamespace(self)
        self.stoneisland = _StoneislandNamespace(self)
        self.louisvuitton = _LouisvuittonNamespace(self)
        self.supreme = _SupremeNamespace(self)
        self.hersheys = _HersheysNamespace(self)
        self.asics = _AsicsNamespace(self)
        self.ilva = _IlvaNamespace(self)
        self.pokemoncenter = _PokemoncenterNamespace(self)
        self.subito = _SubitoNamespace(self)
        self.wallapop = _WallapopNamespace(self)
        self.victoriassecret = _VictoriassecretNamespace(self)
        self.microsoftstore = _MicrosoftstoreNamespace(self)
        self.playstationdirect = _PlaystationdirectNamespace(self)
        self.bhphoto = _BhphotoNamespace(self)
        self.adorama = _AdoramaNamespace(self)
        self.dyson = _DysonNamespace(self)
        self.lenovo = _LenovoNamespace(self)
        self.msi = _MsiNamespace(self)
        self.overclockers = _OverclockersNamespace(self)
        self.michaelkors = _MichaelkorsNamespace(self)
        self.jellycat = _JellycatNamespace(self)
        self.americaneagle = _AmericaneagleNamespace(self)
        self.scan = _ScanNamespace(self)
        self.lg = _LgNamespace(self)
        self.lululemon = _LululemonNamespace(self)
        self.woot = _WootNamespace(self)
        self.ugg = _UggNamespace(self)
        self.revolve = _RevolveNamespace(self)
        self.asus = _AsusNamespace(self)
        self.dell = _DellNamespace(self)
        self.corsair = _CorsairNamespace(self)
        self.canadacomputers = _CanadacomputersNamespace(self)
        self.ubiquiti = _UbiquitiNamespace(self)
        self.sparkfun = _SparkfunNamespace(self)
        self.pishop = _PishopNamespace(self)
        self.hpstore = _HpstoreNamespace(self)
        self.verizon = _VerizonNamespace(self)
        self.canon = _CanonNamespace(self)
        self.brother = _BrotherNamespace(self)
        self.antonline = _AntonlineNamespace(self)
        self.canakit = _CanakitNamespace(self)
        self.samsung = _SamsungNamespace(self)
        self.razer = _RazerNamespace(self)
        self.onbuy = _OnbuyNamespace(self)
        self.waterstones = _WaterstonesNamespace(self)
        self.theworks = _TheworksNamespace(self)
        self.vidaxl = _VidaxlNamespace(self)
        self.hmv = _HmvNamespace(self)
        self.costway = _CostwayNamespace(self)
        self.overstock = _OverstockNamespace(self)
        self.kleinanzeigen = _KleinanzeigenNamespace(self)
        self.tradera = _TraderaNamespace(self)
        self.dhgate = _DhgateNamespace(self)
        self.londondrugs = _LondondrugsNamespace(self)
        self.trademe = _TrademeNamespace(self)
        self.shoppersdrugmart = _ShoppersdrugmartNamespace(self)
        self.similarweb = _SimilarwebNamespace(self)
        self.shopee = _ShopeeNamespace(self)
        self.ads = _AdsNamespace(self)
        self.douyin = _DouyinNamespace(self)
        self.etsy = _EtsyNamespace(self)
        self.facebook = _FacebookNamespace(self)
        self.github = _GithubNamespace(self)
        self.pinterest = _PinterestNamespace(self)
        self.twitch = _TwitchNamespace(self)
        self.weibo = _WeiboNamespace(self)
        self.behance = _BehanceNamespace(self)
        self.bluesky = _BlueskyNamespace(self)
        self.deviantart = _DeviantArtNamespace(self)
        self.discord = _DiscordNamespace(self)
        self.discourse = _DiscourseNamespace(self)
        self.douban = _DoubanNamespace(self)
        self.dribbble = _DribbbleNamespace(self)
        self.gab = _GabNamespace(self)
        self.hackernews = _HackerNewsNamespace(self)
        self.juejin = _JuejinNamespace(self)
        self.lemmy = _LemmyNamespace(self)
        self.lobsters = _LobstersNamespace(self)
        self.lowendtalk = _LowEndTalkNamespace(self)
        self.mastodon = _MastodonNamespace(self)
        self.medium = _MediumNamespace(self)
        self.nextdoor = _NextdoorNamespace(self)
        self.nodeseek = _NodeSeekNamespace(self)
        self.patreon = _PatreonNamespace(self)
        self.producthunt = _ProductHuntNamespace(self)
        self.ptt = _PttNamespace(self)
        self.snapchat = _SnapchatNamespace(self)
        self.sspai = _SspaiNamespace(self)
        self.stackoverflow = _StackOverflowNamespace(self)
        self.substack = _SubstackNamespace(self)
        self.telegram = _TelegramNamespace(self)
        self.toutiao = _ToutiaoNamespace(self)
        self.truthsocial = _TruthSocialNamespace(self)
        self.tumblr = _TumblrNamespace(self)
        self.v2ex = _V2exNamespace(self)
        self.vk = _VkNamespace(self)
        self.wechat_channels = _WechatChannelsNamespace(self)
        self.wechat = _WechatNamespace(self)
        self.xiaohongshu = _XiaohongshuNamespace(self)
        self.zhihu = _ZhihuNamespace(self)
        self.temu = _TemuNamespace(self)
        self.worldmarket = _WorldmarketNamespace(self)
        self.skechers = _SkechersNamespace(self)
        self.pandora = _PandoraNamespace(self)
        self.bose = _BoseNamespace(self)
        self.landsend = _LandsendNamespace(self)
        self.neimanmarcus = _NeimanmarcusNamespace(self)
        self.ralphlauren = _RalphlaurenNamespace(self)
        self.columbia = _ColumbiaNamespace(self)
        self.bootbarn = _BootbarnNamespace(self)
        self.sportsmans = _SportsmansNamespace(self)
        self.doordash = _DoordashNamespace(self)
        self.ubereats = _UbereatsNamespace(self)
        self.talabat = _TalabatNamespace(self)
        self._extract = ExtractNamespace(self)
        # Every endpoint by name: search, describe, call, agent tools (_tools.py).
        self._tools = ToolsNamespace(self)
        # Batch API: any data endpoint as one background job (_batch.py).
        self._batch = BatchNamespace(self)

    # -- transport ---------------------------------------------------------

    def _post(
        self,
        path: str,
        body: dict[str, Any],
        timeout: Optional[float] = None,
        no_retry: Sequence[int] = (),
    ) -> dict[str, Any]:
        return sync_request(
            "POST",
            path,
            api_key=self._api_key,
            base_url=self._base_url,
            timeout=timeout if timeout is not None else self._timeout,
            rate_limiter=self._rate_limiter,
            retry=self._retry.without(no_retry) if no_retry else self._retry,
            json=body,
        )

    def _get(self, path: str) -> dict[str, Any]:
        return sync_request(
            "GET",
            path,
            api_key=self._api_key,
            base_url=self._base_url,
            timeout=self._timeout,
            rate_limiter=self._rate_limiter,
            retry=self._retry,
        )

    def _send(
        self,
        method: str,
        path: str,
        *,
        json: Optional[dict[str, Any]] = None,
        params: Optional[dict[str, str]] = None,
        headers: Optional[dict[str, str]] = None,
    ) -> dict[str, Any]:
        """Any method, with an optional query string and extra headers (extract jobs)."""
        return sync_request(
            method,
            path,
            api_key=self._api_key,
            base_url=self._base_url,
            timeout=self._timeout,
            rate_limiter=self._rate_limiter,
            retry=self._retry,
            json=json,
            params=params,
            extra_headers=headers,
        )

    def _call(
        self,
        key: str,
        values: dict[str, Any],
        extra: dict[str, Any],
    ) -> dict[str, Any]:
        endpoint = ENDPOINTS[key]
        if endpoint.http == "GET":
            return self._get(endpoint.path)
        body = build_body(endpoint, values, extra)
        timeout = endpoint.timeout_for(body, self._timeout)
        return self._post(endpoint.path, body, timeout, endpoint.no_retry)

    # -- convenience -------------------------------------------------------

    def search(self, query: str, **extra: Any) -> dict[str, Any]:
        """Shortcut for :meth:`google.search` (Google SERP via /api/v2/google)."""
        return self.google.search(query, **extra)

    @property
    def tools(self) -> ToolsNamespace:
        """Every endpoint by name, including ones with no named method yet.

        ``search`` (rank tools for a plain-language request), ``list``, ``describe``
        (inputs as JSON Schema), ``definitions`` (function definitions for an LLM
        API), ``call`` (run one by name, billed like the endpoint), and
        ``agent_tools`` / ``run_agent_tool``: search_tools, get_tool_details and
        call_tool, three tools that give an agent every endpoint.
        """
        return self._tools

    @property
    def batch(self) -> BatchNamespace:
        """The Batch API: many calls to any data endpoint as one background job.

        ``create`` (requests and/or a matrix), ``get`` (progress + paged items),
        ``wait``, ``results`` (streamed JSON lines), ``cancel`` and ``list``.
        Each item is billed like the single call; failed items are free.
        """
        return self._batch

    @property
    def extract(self) -> ExtractNamespace:
        """Read any URL and return it as raw HTML, readability Markdown, or plain text.

        ``client.extract(url, format=..., mode=...)`` is the single-page call it
        has always been. The same object carries the Extract family's multi-page
        operations: ``map``, ``crawl``, ``crawl_status``, ``cancel_crawl``,
        ``batch``, ``batch_status`` and ``cancel_batch``.

        Tier-priced by ``mode`` - 'normal' and 'advanced' cost 1 credit,
        'ultra' costs 2 - and only a successful extraction is billed, so a dead
        link, bot wall, or timeout costs nothing. Crawl and batch bill the same
        price per successful page; map costs 1 credit on the normal tier.
        """
        return self._extract

    def get_usage(self) -> UsageResponse:
        """Return the account's plan, credit balance, and usage for the period."""
        return self._get("/api/v1/usage")  # type: ignore[return-value]

    def __enter__(self) -> ScavioClient:
        return self

    def __exit__(self, *args: Any) -> None:
        return None
