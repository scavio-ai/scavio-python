from __future__ import annotations

from typing import Any, Optional, Sequence

import httpx

from ._batch import AsyncBatchNamespace
from ._exceptions import ScavioError
from ._extract import AsyncExtractNamespace
from ._http import BASE_URL, DEFAULT_TIMEOUT, _resolve_api_key, async_request
from ._namespaces_async import (
    _AsyncAbercrombieNamespace,
    _AsyncAcademyNamespace,
    _AsyncAcehardwareNamespace,
    _AsyncActionNamespace,
    _AsyncAdidasNamespace,
    _AsyncAdoramaNamespace,
    _AsyncAdsNamespace,
    _AsyncAffordablehousingNamespace,
    _AsyncAirbnbNamespace,
    _AsyncAlbertHeijnNamespace,
    _AsyncAlbertsonsNamespace,
    _AsyncAldiNamespace,
    _AsyncAlibaba1688Namespace,
    _AsyncAlibabaNamespace,
    _AsyncAliExpressNamespace,
    _AsyncAllegroNamespace,
    _AsyncAmazonNamespace,
    _AsyncAmericaneagleNamespace,
    _AsyncAnkorstoreNamespace,
    _AsyncAntonlineNamespace,
    _AsyncApartmentlistNamespace,
    _AsyncAppStoreNamespace,
    _AsyncArgosNamespace,
    _AsyncAsdaNamespace,
    _AsyncAshleyNamespace,
    _AsyncAsicsNamespace,
    _AsyncAsosNamespace,
    _AsyncAsusNamespace,
    _AsyncAtacadaoNamespace,
    _AsyncAutotraderNamespace,
    _AsyncAutozoneNamespace,
    _AsyncBarnesandnobleNamespace,
    _AsyncBathandbodyworksNamespace,
    _AsyncBedbathbeyondNamespace,
    _AsyncBehanceNamespace,
    _AsyncBelkNamespace,
    _AsyncBestBuyNamespace,
    _AsyncBhphotoNamespace,
    _AsyncBigWNamespace,
    _AsyncBjsNamespace,
    _AsyncBlueskyNamespace,
    _AsyncBolcomNamespace,
    _AsyncBonanzaNamespace,
    _AsyncBookingNamespace,
    _AsyncBooksamillionNamespace,
    _AsyncBootbarnNamespace,
    _AsyncBootsNamespace,
    _AsyncBoseNamespace,
    _AsyncBoticarioNamespace,
    _AsyncBringatrailerNamespace,
    _AsyncBrotherNamespace,
    _AsyncBstockNamespace,
    _AsyncBuildabearNamespace,
    _AsyncBunningsNamespace,
    _AsyncBuscapeNamespace,
    _AsyncCanadacomputersNamespace,
    _AsyncCanadianTireNamespace,
    _AsyncCanakitNamespace,
    _AsyncCanonNamespace,
    _AsyncCapterraNamespace,
    _AsyncCargurusNamespace,
    _AsyncCarmaxNamespace,
    _AsyncCarrefourbrNamespace,
    _AsyncCarrefourNamespace,
    _AsyncCarscomNamespace,
    _AsyncCarvanaNamespace,
    _AsyncCasasbahiaNamespace,
    _AsyncCdiscountNamespace,
    _AsyncCeaNamespace,
    _AsyncCentauroNamespace,
    _AsyncChatGPTNamespace,
    _AsyncChewyNamespace,
    _AsyncCoachNamespace,
    _AsyncCobasiNamespace,
    _AsyncColesNamespace,
    _AsyncColumbiaNamespace,
    _AsyncCompaniesHouseNamespace,
    _AsyncCompanyNamespace,
    _AsyncCompassNamespace,
    _AsyncCorsairNamespace,
    _AsyncCostcoNamespace,
    _AsyncCostwayNamespace,
    _AsyncCrocsNamespace,
    _AsyncCultbeautyNamespace,
    _AsyncCurrysNamespace,
    _AsyncCurtsyNamespace,
    _AsyncCvsNamespace,
    _AsyncDafitiNamespace,
    _AsyncDartyNamespace,
    _AsyncDecathlonNamespace,
    _AsyncDellNamespace,
    _AsyncDepopNamespace,
    _AsyncDermstoreNamespace,
    _AsyncDeviantArtNamespace,
    _AsyncDhgateNamespace,
    _AsyncDicksNamespace,
    _AsyncDigikeyNamespace,
    _AsyncDiscogsNamespace,
    _AsyncDiscordNamespace,
    _AsyncDiscountTireNamespace,
    _AsyncDiscourseNamespace,
    _AsyncDisneystoreNamespace,
    _AsyncDollarGeneralNamespace,
    _AsyncDollarTreeNamespace,
    _AsyncDoordashNamespace,
    _AsyncDoubanNamespace,
    _AsyncDouglasNamespace,
    _AsyncDouyinNamespace,
    _AsyncDribbbleNamespace,
    _AsyncDysonNamespace,
    _AsyncEbayNamespace,
    _AsyncEbidNamespace,
    _AsyncEdmundsNamespace,
    _AsyncElCorteInglesNamespace,
    _AsyncEnjoeiNamespace,
    _AsyncEntertainmentearthNamespace,
    _AsyncEstantevirtualNamespace,
    _AsyncEstatesalesNamespace,
    _AsyncEtsyNamespace,
    _AsyncExpediaNamespace,
    _AsyncExtraspaceNamespace,
    _AsyncFacebookNamespace,
    _AsyncFamilydollarNamespace,
    _AsyncFanaticsNamespace,
    _AsyncFarmandfleetNamespace,
    _AsyncFashionnovaNamespace,
    _AsyncFergusonNamespace,
    _AsyncFivebelowNamespace,
    _AsyncFnacNamespace,
    _AsyncFootlockerNamespace,
    _AsyncG2Namespace,
    _AsyncGabNamespace,
    _AsyncGapNamespace,
    _AsyncGeminiNamespace,
    _AsyncGithubNamespace,
    _AsyncGlassdoorNamespace,
    _AsyncGlobalindustrialNamespace,
    _AsyncGoatNamespace,
    _AsyncGoodreadsNamespace,
    _AsyncGoogleAdsNamespace,
    _AsyncGoogleNamespace,
    _AsyncGooglePlayNamespace,
    _AsyncGrailedNamespace,
    _AsyncHackerNewsNamespace,
    _AsyncHallmarkNamespace,
    _AsyncHarborFreightNamespace,
    _AsyncHarleydavidsonNamespace,
    _AsyncHebNamespace,
    _AsyncHemaNamespace,
    _AsyncHersheysNamespace,
    _AsyncHmNamespace,
    _AsyncHmvNamespace,
    _AsyncHomeDepotNamespace,
    _AsyncHotpadsNamespace,
    _AsyncHottopicNamespace,
    _AsyncHpstoreNamespace,
    _AsyncIherbNamespace,
    _AsyncIkeaNamespace,
    _AsyncIlvaNamespace,
    _AsyncIndeedNamespace,
    _AsyncInstacartNamespace,
    _AsyncInstagramNamespace,
    _AsyncJbHifiNamespace,
    _AsyncJcpenneyNamespace,
    _AsyncJellycatNamespace,
    _AsyncJourneysNamespace,
    _AsyncJuejinNamespace,
    _AsyncJumboNamespace,
    _AsyncKabumNamespace,
    _AsyncKbbNamespace,
    _AsyncKleinanzeigenNamespace,
    _AsyncKohlsNamespace,
    _AsyncKrogerNamespace,
    _AsyncKuaishouNamespace,
    _AsyncLandsendNamespace,
    _AsyncLemmyNamespace,
    _AsyncLennarNamespace,
    _AsyncLenovoNamespace,
    _AsyncLeroymerlinNamespace,
    _AsyncLgNamespace,
    _AsyncLinkedInNamespace,
    _AsyncLiquidationNamespace,
    _AsyncLlbeanNamespace,
    _AsyncLobstersNamespace,
    _AsyncLondondrugsNamespace,
    _AsyncLookfantasticNamespace,
    _AsyncLouisvuittonNamespace,
    _AsyncLowEndTalkNamespace,
    _AsyncLowesNamespace,
    _AsyncLululemonNamespace,
    _AsyncMacysNamespace,
    _AsyncMagaluNamespace,
    _AsyncMaisonsDuMondeNamespace,
    _AsyncMarksNamespace,
    _AsyncMarktplaatsNamespace,
    _AsyncMastodonNamespace,
    _AsyncMcmasterNamespace,
    _AsyncMediaExpertNamespace,
    _AsyncMediaMarktNamespace,
    _AsyncMediumNamespace,
    _AsyncMeijerNamespace,
    _AsyncMenardsNamespace,
    _AsyncMercadoLibreNamespace,
    _AsyncMercariNamespace,
    _AsyncMercatoNamespace,
    _AsyncMetaAdsNamespace,
    _AsyncMetroNamespace,
    _AsyncMichaelkorsNamespace,
    _AsyncMichaelsNamespace,
    _AsyncMicroCenterNamespace,
    _AsyncMicrosoftstoreNamespace,
    _AsyncMouserNamespace,
    _AsyncMovotoNamespace,
    _AsyncMscNamespace,
    _AsyncMsiNamespace,
    _AsyncNaturaNamespace,
    _AsyncNeimanmarcusNamespace,
    _AsyncNellisNamespace,
    _AsyncNetshoesNamespace,
    _AsyncNeweggNamespace,
    _AsyncNextdoorNamespace,
    _AsyncNikeNamespace,
    _AsyncNintendoNamespace,
    _AsyncNodeSeekNamespace,
    _AsyncNordstromNamespace,
    _AsyncNordstromRackNamespace,
    _AsyncNotinoNamespace,
    _AsyncOfferupNamespace,
    _AsyncOfficedepotNamespace,
    _AsyncOlxNamespace,
    _AsyncOnbuyNamespace,
    _AsyncOnrunningNamespace,
    _AsyncOreillyNamespace,
    _AsyncOttoNamespace,
    _AsyncOverclockersNamespace,
    _AsyncOverstockNamespace,
    _AsyncPacsunNamespace,
    _AsyncPandoraNamespace,
    _AsyncPartycityNamespace,
    _AsyncPatreonNamespace,
    _AsyncPcComponentesNamespace,
    _AsyncPcexpressNamespace,
    _AsyncPetcoNamespace,
    _AsyncPetsmartNamespace,
    _AsyncPetzNamespace,
    _AsyncPichauNamespace,
    _AsyncPinterestNamespace,
    _AsyncPishopNamespace,
    _AsyncPlaystationdirectNamespace,
    _AsyncPokemoncenterNamespace,
    _AsyncPoshmarkNamespace,
    _AsyncProductHuntNamespace,
    _AsyncPttNamespace,
    _AsyncPublicstorageNamespace,
    _AsyncPublixNamespace,
    _AsyncQuillNamespace,
    _AsyncQvcNamespace,
    _AsyncRackroomshoesNamespace,
    _AsyncRakutenNamespace,
    _AsyncRalphlaurenNamespace,
    _AsyncRazerNamespace,
    _AsyncRdsaudeNamespace,
    _AsyncRealtorNamespace,
    _AsyncReclameaquiNamespace,
    _AsyncRedditNamespace,
    _AsyncRedfinNamespace,
    _AsyncReiNamespace,
    _AsyncRennerNamespace,
    _AsyncRentcafeNamespace,
    _AsyncRentcomNamespace,
    _AsyncReverbNamespace,
    _AsyncRevolveNamespace,
    _AsyncRiachueloNamespace,
    _AsyncRightmoveNamespace,
    _AsyncRockautoNamespace,
    _AsyncRonaNamespace,
    _AsyncRscomponentsNamespace,
    _AsyncSainsburysNamespace,
    _AsyncSaksNamespace,
    _AsyncSallybeautyNamespace,
    _AsyncSamsClubNamespace,
    _AsyncSamsungNamespace,
    _AsyncScanNamespace,
    _AsyncScheelsNamespace,
    _AsyncSECNamespace,
    _AsyncSephoraNamespace,
    _AsyncSharkninjaNamespace,
    _AsyncShopeeNamespace,
    _AsyncShopifyNamespace,
    _AsyncShoppersdrugmartNamespace,
    _AsyncSimilarwebNamespace,
    _AsyncSkatewarehouseNamespace,
    _AsyncSkechersNamespace,
    _AsyncSnapchatNamespace,
    _AsyncSpacenkNamespace,
    _AsyncSparkfunNamespace,
    _AsyncSpecsNamespace,
    _AsyncSpencersNamespace,
    _AsyncSportchekNamespace,
    _AsyncSportsmansNamespace,
    _AsyncSsenseNamespace,
    _AsyncSspaiNamespace,
    _AsyncStackOverflowNamespace,
    _AsyncStaplesNamespace,
    _AsyncStockXNamespace,
    _AsyncStoneislandNamespace,
    _AsyncStreeteasyNamespace,
    _AsyncSubitoNamespace,
    _AsyncSubstackNamespace,
    _AsyncSupplyhouseNamespace,
    _AsyncSupremeNamespace,
    _AsyncSweetwaterNamespace,
    _AsyncTackledirectNamespace,
    _AsyncTalabatNamespace,
    _AsyncTargetNamespace,
    _AsyncTaylormadeNamespace,
    _AsyncTcgplayerNamespace,
    _AsyncTelegramNamespace,
    _AsyncTemuNamespace,
    _AsyncTerabyteNamespace,
    _AsyncTescoNamespace,
    _AsyncTheworksNamespace,
    _AsyncThreadsNamespace,
    _AsyncThredupNamespace,
    _AsyncThriftbooksNamespace,
    _AsyncTikTokNamespace,
    _AsyncTikTokShopNamespace,
    _AsyncTitleistNamespace,
    _AsyncTjmaxxNamespace,
    _AsyncToutiaoNamespace,
    _AsyncTractorsupplyNamespace,
    _AsyncTrademeNamespace,
    _AsyncTraderaNamespace,
    _AsyncTrendyolNamespace,
    _AsyncTripadvisorNamespace,
    _AsyncTruecarNamespace,
    _AsyncTruliaNamespace,
    _AsyncTrustpilotNamespace,
    _AsyncTruthSocialNamespace,
    _AsyncTumblrNamespace,
    _AsyncTwitchNamespace,
    _AsyncUbereatsNamespace,
    _AsyncUbiquitiNamespace,
    _AsyncUggNamespace,
    _AsyncUhaulNamespace,
    _AsyncUltaNamespace,
    _AsyncUnderarmourNamespace,
    _AsyncUniqloNamespace,
    _AsyncV2exNamespace,
    _AsyncVeepeeNamespace,
    _AsyncVerizonNamespace,
    _AsyncVestiaireNamespace,
    _AsyncVevorNamespace,
    _AsyncVictoriassecretNamespace,
    _AsyncVidaxlNamespace,
    _AsyncVintedNamespace,
    _AsyncVkNamespace,
    _AsyncVrboNamespace,
    _AsyncWalgreensNamespace,
    _AsyncWallapopNamespace,
    _AsyncWalmartNamespace,
    _AsyncWaterstonesNamespace,
    _AsyncWayfairNamespace,
    _AsyncWechatChannelsNamespace,
    _AsyncWechatNamespace,
    _AsyncWeiboNamespace,
    _AsyncWhatnotNamespace,
    _AsyncWholeFoodsNamespace,
    _AsyncWilliamssonomaNamespace,
    _AsyncWoolworthsNamespace,
    _AsyncWootNamespace,
    _AsyncWorldmarketNamespace,
    _AsyncXiaohongshuNamespace,
    _AsyncXNamespace,
    _AsyncYelpNamespace,
    _AsyncYesstyleNamespace,
    _AsyncYetiNamespace,
    _AsyncYouTubeNamespace,
    _AsyncZapposNamespace,
    _AsyncZaraNamespace,
    _AsyncZhihuNamespace,
    _AsyncZillowNamespace,
    _AsyncZoroNamespace,
)
from ._params import build_body
from ._ratelimit import MAX_REQUESTS_PER_SECOND, AsyncRateLimiter
from ._retry import RetryConfig
from ._spec import ENDPOINTS
from ._tools import AsyncToolsNamespace
from ._types import UsageResponse


class AsyncScavioClient:
    """Asynchronous client for the Scavio Search API.

    Mirrors :class:`~scavio.ScavioClient` method-for-method. A single pooled
    ``httpx.AsyncClient`` is created lazily on first request and reused for the
    client's lifetime; close it with ``await client.aclose()`` or use the async
    context manager.

    Args:
        api_key: Your Scavio API key. Falls back to the ``SCAVIO_API_KEY``
            environment variable when omitted.
        base_url: API base URL (default ``https://api.scavio.dev``).
        timeout: Per-request timeout in seconds.
        max_requests_per_second: Client-side rate limit; must be 1-50.
        max_retries: Automatic retries for 429/5xx and network errors
            (exponential backoff with jitter). ``0`` disables retries.

    Example:
        >>> import asyncio
        >>> from scavio import AsyncScavioClient
        >>> async def main():
        ...     async with AsyncScavioClient(api_key="sk_...") as client:
        ...         return await client.google.search("openai")
        >>> asyncio.run(main())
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
        self._rate_limiter = AsyncRateLimiter(max_requests_per_second)
        self._retry = RetryConfig(max_retries=max_retries)
        self._http_client: Optional[httpx.AsyncClient] = None

        self.google = _AsyncGoogleNamespace(self)
        self.amazon = _AsyncAmazonNamespace(self)
        self.walmart = _AsyncWalmartNamespace(self)
        self.youtube = _AsyncYouTubeNamespace(self)
        self.reddit = _AsyncRedditNamespace(self)
        self.x = _AsyncXNamespace(self)
        self.tiktok = _AsyncTikTokNamespace(self)
        self.instagram = _AsyncInstagramNamespace(self)
        self.linkedin = _AsyncLinkedInNamespace(self)
        self.tiktok_shop = _AsyncTikTokShopNamespace(self)
        self.threads = _AsyncThreadsNamespace(self)
        self.kuaishou = _AsyncKuaishouNamespace(self)
        self.ebay = _AsyncEbayNamespace(self)
        self.target = _AsyncTargetNamespace(self)
        self.home_depot = _AsyncHomeDepotNamespace(self)
        self.zillow = _AsyncZillowNamespace(self)
        self.booking = _AsyncBookingNamespace(self)
        self.tripadvisor = _AsyncTripadvisorNamespace(self)
        self.indeed = _AsyncIndeedNamespace(self)
        self.airbnb = _AsyncAirbnbNamespace(self)
        self.glassdoor = _AsyncGlassdoorNamespace(self)
        self.yelp = _AsyncYelpNamespace(self)
        self.app_store = _AsyncAppStoreNamespace(self)
        self.google_play = _AsyncGooglePlayNamespace(self)
        self.sec = _AsyncSECNamespace(self)
        self.redfin = _AsyncRedfinNamespace(self)
        self.companies_house = _AsyncCompaniesHouseNamespace(self)
        self.g2 = _AsyncG2Namespace(self)
        self.capterra = _AsyncCapterraNamespace(self)
        self.google_ads = _AsyncGoogleAdsNamespace(self)
        self.meta_ads = _AsyncMetaAdsNamespace(self)
        self.costco = _AsyncCostcoNamespace(self)
        self.decathlon = _AsyncDecathlonNamespace(self)
        self.specs = _AsyncSpecsNamespace(self)
        self.lowes = _AsyncLowesNamespace(self)
        self.sams_club = _AsyncSamsClubNamespace(self)
        self.canadian_tire = _AsyncCanadianTireNamespace(self)
        self.dollar_general = _AsyncDollarGeneralNamespace(self)
        self.sephora = _AsyncSephoraNamespace(self)
        self.ulta = _AsyncUltaNamespace(self)
        self.aldi = _AsyncAldiNamespace(self)
        self.micro_center = _AsyncMicroCenterNamespace(self)
        self.walgreens = _AsyncWalgreensNamespace(self)
        self.cvs = _AsyncCvsNamespace(self)
        self.whole_foods = _AsyncWholeFoodsNamespace(self)
        self.harbor_freight = _AsyncHarborFreightNamespace(self)
        self.petsmart = _AsyncPetsmartNamespace(self)
        self.petco = _AsyncPetcoNamespace(self)
        self.iherb = _AsyncIherbNamespace(self)
        self.chewy = _AsyncChewyNamespace(self)
        self.menards = _AsyncMenardsNamespace(self)
        self.nordstrom = _AsyncNordstromNamespace(self)
        self.nordstrom_rack = _AsyncNordstromRackNamespace(self)
        self.best_buy = _AsyncBestBuyNamespace(self)
        self.tcgplayer = _AsyncTcgplayerNamespace(self)
        self.vinted = _AsyncVintedNamespace(self)
        self.macys = _AsyncMacysNamespace(self)
        self.saks = _AsyncSaksNamespace(self)
        self.kohls = _AsyncKohlsNamespace(self)
        self.jcpenney = _AsyncJcpenneyNamespace(self)
        self.dicks = _AsyncDicksNamespace(self)
        self.footlocker = _AsyncFootlockerNamespace(self)
        self.fanatics = _AsyncFanaticsNamespace(self)
        self.carrefour = _AsyncCarrefourNamespace(self)
        self.allegro = _AsyncAllegroNamespace(self)
        self.olx = _AsyncOlxNamespace(self)
        self.company = _AsyncCompanyNamespace(self)
        self.trustpilot = _AsyncTrustpilotNamespace(self)
        self.realtor = _AsyncRealtorNamespace(self)
        self.rightmove = _AsyncRightmoveNamespace(self)
        self.mercadolibre = _AsyncMercadoLibreNamespace(self)
        self.chatgpt = _AsyncChatGPTNamespace(self)
        self.gemini = _AsyncGeminiNamespace(self)
        self.heb = _AsyncHebNamespace(self)
        self.kroger = _AsyncKrogerNamespace(self)
        self.publix = _AsyncPublixNamespace(self)
        self.ikea = _AsyncIkeaNamespace(self)
        self.wayfair = _AsyncWayfairNamespace(self)
        self.ashley = _AsyncAshleyNamespace(self)
        self.maisonsdumonde = _AsyncMaisonsDuMondeNamespace(self)
        self.trendyol = _AsyncTrendyolNamespace(self)
        self.nintendo = _AsyncNintendoNamespace(self)
        self.hm = _AsyncHmNamespace(self)
        self.zara = _AsyncZaraNamespace(self)
        self.asos = _AsyncAsosNamespace(self)
        self.mercari = _AsyncMercariNamespace(self)
        self.bolcom = _AsyncBolcomNamespace(self)
        self.uniqlo = _AsyncUniqloNamespace(self)
        self.depop = _AsyncDepopNamespace(self)
        self.poshmark = _AsyncPoshmarkNamespace(self)
        self.thredup = _AsyncThredupNamespace(self)
        self.fashionnova = _AsyncFashionnovaNamespace(self)
        self.argos = _AsyncArgosNamespace(self)
        self.mediaexpert = _AsyncMediaExpertNamespace(self)
        self.action = _AsyncActionNamespace(self)
        self.hema = _AsyncHemaNamespace(self)
        self.autozone = _AsyncAutozoneNamespace(self)
        self.instacart = _AsyncInstacartNamespace(self)
        self.oreilly = _AsyncOreillyNamespace(self)
        self.acehardware = _AsyncAcehardwareNamespace(self)
        self.tractorsupply = _AsyncTractorsupplyNamespace(self)
        self.michaels = _AsyncMichaelsNamespace(self)
        self.nike = _AsyncNikeNamespace(self)
        self.staples = _AsyncStaplesNamespace(self)
        self.dollartree = _AsyncDollarTreeNamespace(self)
        self.discounttire = _AsyncDiscountTireNamespace(self)
        self.vevor = _AsyncVevorNamespace(self)
        self.nellis = _AsyncNellisNamespace(self)
        self.dermstore = _AsyncDermstoreNamespace(self)
        self.offerup = _AsyncOfferupNamespace(self)
        self.sportchek = _AsyncSportchekNamespace(self)
        self.marks = _AsyncMarksNamespace(self)
        self.rona = _AsyncRonaNamespace(self)
        self.pcexpress = _AsyncPcexpressNamespace(self)
        self.spacenk = _AsyncSpacenkNamespace(self)
        self.lookfantastic = _AsyncLookfantasticNamespace(self)
        self.cultbeauty = _AsyncCultbeautyNamespace(self)
        self.yesstyle = _AsyncYesstyleNamespace(self)
        self.notino = _AsyncNotinoNamespace(self)
        self.douglas = _AsyncDouglasNamespace(self)
        self.boots = _AsyncBootsNamespace(self)
        self.rockauto = _AsyncRockautoNamespace(self)
        self.carscom = _AsyncCarscomNamespace(self)
        self.autotrader = _AsyncAutotraderNamespace(self)
        self.cargurus = _AsyncCargurusNamespace(self)
        self.carmax = _AsyncCarmaxNamespace(self)
        self.carvana = _AsyncCarvanaNamespace(self)
        self.bringatrailer = _AsyncBringatrailerNamespace(self)
        self.rentcom = _AsyncRentcomNamespace(self)
        self.trulia = _AsyncTruliaNamespace(self)
        self.streeteasy = _AsyncStreeteasyNamespace(self)
        self.rentcafe = _AsyncRentcafeNamespace(self)
        self.vrbo = _AsyncVrboNamespace(self)
        self.truecar = _AsyncTruecarNamespace(self)
        self.edmunds = _AsyncEdmundsNamespace(self)
        self.kbb = _AsyncKbbNamespace(self)
        self.movoto = _AsyncMovotoNamespace(self)
        self.hotpads = _AsyncHotpadsNamespace(self)
        self.apartmentlist = _AsyncApartmentlistNamespace(self)
        self.compass = _AsyncCompassNamespace(self)
        self.affordablehousing = _AsyncAffordablehousingNamespace(self)
        self.lennar = _AsyncLennarNamespace(self)
        self.extraspace = _AsyncExtraspaceNamespace(self)
        self.publicstorage = _AsyncPublicstorageNamespace(self)
        self.estatesales = _AsyncEstatesalesNamespace(self)
        self.goodreads = _AsyncGoodreadsNamespace(self)
        self.expedia = _AsyncExpediaNamespace(self)
        self.academy = _AsyncAcademyNamespace(self)
        self.bathandbodyworks = _AsyncBathandbodyworksNamespace(self)
        self.gap = _AsyncGapNamespace(self)
        self.rakuten = _AsyncRakutenNamespace(self)
        self.bjs = _AsyncBjsNamespace(self)
        self.zappos = _AsyncZapposNamespace(self)
        self.newegg = _AsyncNeweggNamespace(self)
        self.rei = _AsyncReiNamespace(self)
        self.qvc = _AsyncQvcNamespace(self)
        self.barnesandnoble = _AsyncBarnesandnobleNamespace(self)
        self.thriftbooks = _AsyncThriftbooksNamespace(self)
        self.uhaul = _AsyncUhaulNamespace(self)
        self.williamssonoma = _AsyncWilliamssonomaNamespace(self)
        self.belk = _AsyncBelkNamespace(self)
        self.abercrombie = _AsyncAbercrombieNamespace(self)
        self.llbean = _AsyncLlbeanNamespace(self)
        self.sweetwater = _AsyncSweetwaterNamespace(self)
        self.bedbathbeyond = _AsyncBedbathbeyondNamespace(self)
        self.kabum = _AsyncKabumNamespace(self)
        self.magalu = _AsyncMagaluNamespace(self)
        self.casasbahia = _AsyncCasasbahiaNamespace(self)
        self.buscape = _AsyncBuscapeNamespace(self)
        self.rdsaude = _AsyncRdsaudeNamespace(self)
        self.reclameaqui = _AsyncReclameaquiNamespace(self)
        self.leroymerlin = _AsyncLeroymerlinNamespace(self)
        self.natura = _AsyncNaturaNamespace(self)
        self.boticario = _AsyncBoticarioNamespace(self)
        self.centauro = _AsyncCentauroNamespace(self)
        self.enjoei = _AsyncEnjoeiNamespace(self)
        self.atacadao = _AsyncAtacadaoNamespace(self)
        self.carrefourbr = _AsyncCarrefourbrNamespace(self)
        self.terabyte = _AsyncTerabyteNamespace(self)
        self.cobasi = _AsyncCobasiNamespace(self)
        self.netshoes = _AsyncNetshoesNamespace(self)
        self.estantevirtual = _AsyncEstantevirtualNamespace(self)
        self.cea = _AsyncCeaNamespace(self)
        self.renner = _AsyncRennerNamespace(self)
        self.pichau = _AsyncPichauNamespace(self)
        self.dafiti = _AsyncDafitiNamespace(self)
        self.riachuelo = _AsyncRiachueloNamespace(self)
        self.petz = _AsyncPetzNamespace(self)
        self.globalindustrial = _AsyncGlobalindustrialNamespace(self)
        self.msc = _AsyncMscNamespace(self)
        self.zoro = _AsyncZoroNamespace(self)
        self.bstock = _AsyncBstockNamespace(self)
        self.mcmaster = _AsyncMcmasterNamespace(self)
        self.sallybeauty = _AsyncSallybeautyNamespace(self)
        self.liquidation = _AsyncLiquidationNamespace(self)
        self.ferguson = _AsyncFergusonNamespace(self)
        self.supplyhouse = _AsyncSupplyhouseNamespace(self)
        self.digikey = _AsyncDigikeyNamespace(self)
        self.mouser = _AsyncMouserNamespace(self)
        self.rscomponents = _AsyncRscomponentsNamespace(self)
        self.meijer = _AsyncMeijerNamespace(self)
        self.aliexpress = _AsyncAliExpressNamespace(self)
        self.metro = _AsyncMetroNamespace(self)
        self.ankorstore = _AsyncAnkorstoreNamespace(self)
        self.veepee = _AsyncVeepeeNamespace(self)
        self.alibaba = _AsyncAlibabaNamespace(self)
        self.alibaba1688 = _AsyncAlibaba1688Namespace(self)
        self.mercato = _AsyncMercatoNamespace(self)
        self.coles = _AsyncColesNamespace(self)
        self.woolworths = _AsyncWoolworthsNamespace(self)
        self.bunnings = _AsyncBunningsNamespace(self)
        self.tesco = _AsyncTescoNamespace(self)
        self.sainsburys = _AsyncSainsburysNamespace(self)
        self.asda = _AsyncAsdaNamespace(self)
        self.marktplaats = _AsyncMarktplaatsNamespace(self)
        self.cdiscount = _AsyncCdiscountNamespace(self)
        self.otto = _AsyncOttoNamespace(self)
        self.mediamarkt = _AsyncMediaMarktNamespace(self)
        self.fnac = _AsyncFnacNamespace(self)
        self.darty = _AsyncDartyNamespace(self)
        self.currys = _AsyncCurrysNamespace(self)
        self.pccomponentes = _AsyncPcComponentesNamespace(self)
        self.albertheijn = _AsyncAlbertHeijnNamespace(self)
        self.jumbo = _AsyncJumboNamespace(self)
        self.jbhifi = _AsyncJbHifiNamespace(self)
        self.elcorteingles = _AsyncElCorteInglesNamespace(self)
        self.bigw = _AsyncBigWNamespace(self)
        self.goat = _AsyncGoatNamespace(self)
        self.stockx = _AsyncStockXNamespace(self)
        self.ssense = _AsyncSsenseNamespace(self)
        self.vestiaire = _AsyncVestiaireNamespace(self)
        self.ebid = _AsyncEbidNamespace(self)
        self.bonanza = _AsyncBonanzaNamespace(self)
        self.discogs = _AsyncDiscogsNamespace(self)
        self.whatnot = _AsyncWhatnotNamespace(self)
        self.grailed = _AsyncGrailedNamespace(self)
        self.curtsy = _AsyncCurtsyNamespace(self)
        self.reverb = _AsyncReverbNamespace(self)
        self.shopify = _AsyncShopifyNamespace(self)
        self.hottopic = _AsyncHottopicNamespace(self)
        self.spencers = _AsyncSpencersNamespace(self)
        self.partycity = _AsyncPartycityNamespace(self)
        self.fivebelow = _AsyncFivebelowNamespace(self)
        self.familydollar = _AsyncFamilydollarNamespace(self)
        self.officedepot = _AsyncOfficedepotNamespace(self)
        self.quill = _AsyncQuillNamespace(self)
        self.tjmaxx = _AsyncTjmaxxNamespace(self)
        self.albertsons = _AsyncAlbertsonsNamespace(self)
        self.skatewarehouse = _AsyncSkatewarehouseNamespace(self)
        self.booksamillion = _AsyncBooksamillionNamespace(self)
        self.disneystore = _AsyncDisneystoreNamespace(self)
        self.buildabear = _AsyncBuildabearNamespace(self)
        self.hallmark = _AsyncHallmarkNamespace(self)
        self.entertainmentearth = _AsyncEntertainmentearthNamespace(self)
        self.journeys = _AsyncJourneysNamespace(self)
        self.pacsun = _AsyncPacsunNamespace(self)
        self.rackroomshoes = _AsyncRackroomshoesNamespace(self)
        self.scheels = _AsyncScheelsNamespace(self)
        self.farmandfleet = _AsyncFarmandfleetNamespace(self)
        self.tackledirect = _AsyncTackledirectNamespace(self)
        self.adidas = _AsyncAdidasNamespace(self)
        self.coach = _AsyncCoachNamespace(self)
        self.crocs = _AsyncCrocsNamespace(self)
        self.onrunning = _AsyncOnrunningNamespace(self)
        self.underarmour = _AsyncUnderarmourNamespace(self)
        self.yeti = _AsyncYetiNamespace(self)
        self.sharkninja = _AsyncSharkninjaNamespace(self)
        self.titleist = _AsyncTitleistNamespace(self)
        self.taylormade = _AsyncTaylormadeNamespace(self)
        self.harleydavidson = _AsyncHarleydavidsonNamespace(self)
        self.stoneisland = _AsyncStoneislandNamespace(self)
        self.louisvuitton = _AsyncLouisvuittonNamespace(self)
        self.supreme = _AsyncSupremeNamespace(self)
        self.hersheys = _AsyncHersheysNamespace(self)
        self.asics = _AsyncAsicsNamespace(self)
        self.ilva = _AsyncIlvaNamespace(self)
        self.pokemoncenter = _AsyncPokemoncenterNamespace(self)
        self.subito = _AsyncSubitoNamespace(self)
        self.wallapop = _AsyncWallapopNamespace(self)
        self.victoriassecret = _AsyncVictoriassecretNamespace(self)
        self.microsoftstore = _AsyncMicrosoftstoreNamespace(self)
        self.playstationdirect = _AsyncPlaystationdirectNamespace(self)
        self.bhphoto = _AsyncBhphotoNamespace(self)
        self.adorama = _AsyncAdoramaNamespace(self)
        self.dyson = _AsyncDysonNamespace(self)
        self.lenovo = _AsyncLenovoNamespace(self)
        self.msi = _AsyncMsiNamespace(self)
        self.overclockers = _AsyncOverclockersNamespace(self)
        self.michaelkors = _AsyncMichaelkorsNamespace(self)
        self.jellycat = _AsyncJellycatNamespace(self)
        self.americaneagle = _AsyncAmericaneagleNamespace(self)
        self.scan = _AsyncScanNamespace(self)
        self.lg = _AsyncLgNamespace(self)
        self.lululemon = _AsyncLululemonNamespace(self)
        self.woot = _AsyncWootNamespace(self)
        self.ugg = _AsyncUggNamespace(self)
        self.revolve = _AsyncRevolveNamespace(self)
        self.asus = _AsyncAsusNamespace(self)
        self.dell = _AsyncDellNamespace(self)
        self.corsair = _AsyncCorsairNamespace(self)
        self.canadacomputers = _AsyncCanadacomputersNamespace(self)
        self.ubiquiti = _AsyncUbiquitiNamespace(self)
        self.sparkfun = _AsyncSparkfunNamespace(self)
        self.pishop = _AsyncPishopNamespace(self)
        self.hpstore = _AsyncHpstoreNamespace(self)
        self.verizon = _AsyncVerizonNamespace(self)
        self.canon = _AsyncCanonNamespace(self)
        self.brother = _AsyncBrotherNamespace(self)
        self.antonline = _AsyncAntonlineNamespace(self)
        self.canakit = _AsyncCanakitNamespace(self)
        self.samsung = _AsyncSamsungNamespace(self)
        self.razer = _AsyncRazerNamespace(self)
        self.onbuy = _AsyncOnbuyNamespace(self)
        self.waterstones = _AsyncWaterstonesNamespace(self)
        self.theworks = _AsyncTheworksNamespace(self)
        self.vidaxl = _AsyncVidaxlNamespace(self)
        self.hmv = _AsyncHmvNamespace(self)
        self.costway = _AsyncCostwayNamespace(self)
        self.overstock = _AsyncOverstockNamespace(self)
        self.kleinanzeigen = _AsyncKleinanzeigenNamespace(self)
        self.tradera = _AsyncTraderaNamespace(self)
        self.dhgate = _AsyncDhgateNamespace(self)
        self.londondrugs = _AsyncLondondrugsNamespace(self)
        self.trademe = _AsyncTrademeNamespace(self)
        self.shoppersdrugmart = _AsyncShoppersdrugmartNamespace(self)
        self.similarweb = _AsyncSimilarwebNamespace(self)
        self.shopee = _AsyncShopeeNamespace(self)
        self.ads = _AsyncAdsNamespace(self)
        self.douyin = _AsyncDouyinNamespace(self)
        self.etsy = _AsyncEtsyNamespace(self)
        self.facebook = _AsyncFacebookNamespace(self)
        self.github = _AsyncGithubNamespace(self)
        self.pinterest = _AsyncPinterestNamespace(self)
        self.twitch = _AsyncTwitchNamespace(self)
        self.weibo = _AsyncWeiboNamespace(self)
        self.behance = _AsyncBehanceNamespace(self)
        self.bluesky = _AsyncBlueskyNamespace(self)
        self.deviantart = _AsyncDeviantArtNamespace(self)
        self.discord = _AsyncDiscordNamespace(self)
        self.discourse = _AsyncDiscourseNamespace(self)
        self.douban = _AsyncDoubanNamespace(self)
        self.dribbble = _AsyncDribbbleNamespace(self)
        self.gab = _AsyncGabNamespace(self)
        self.hackernews = _AsyncHackerNewsNamespace(self)
        self.juejin = _AsyncJuejinNamespace(self)
        self.lemmy = _AsyncLemmyNamespace(self)
        self.lobsters = _AsyncLobstersNamespace(self)
        self.lowendtalk = _AsyncLowEndTalkNamespace(self)
        self.mastodon = _AsyncMastodonNamespace(self)
        self.medium = _AsyncMediumNamespace(self)
        self.nextdoor = _AsyncNextdoorNamespace(self)
        self.nodeseek = _AsyncNodeSeekNamespace(self)
        self.patreon = _AsyncPatreonNamespace(self)
        self.producthunt = _AsyncProductHuntNamespace(self)
        self.ptt = _AsyncPttNamespace(self)
        self.snapchat = _AsyncSnapchatNamespace(self)
        self.sspai = _AsyncSspaiNamespace(self)
        self.stackoverflow = _AsyncStackOverflowNamespace(self)
        self.substack = _AsyncSubstackNamespace(self)
        self.telegram = _AsyncTelegramNamespace(self)
        self.toutiao = _AsyncToutiaoNamespace(self)
        self.truthsocial = _AsyncTruthSocialNamespace(self)
        self.tumblr = _AsyncTumblrNamespace(self)
        self.v2ex = _AsyncV2exNamespace(self)
        self.vk = _AsyncVkNamespace(self)
        self.wechat_channels = _AsyncWechatChannelsNamespace(self)
        self.wechat = _AsyncWechatNamespace(self)
        self.xiaohongshu = _AsyncXiaohongshuNamespace(self)
        self.zhihu = _AsyncZhihuNamespace(self)
        self.temu = _AsyncTemuNamespace(self)
        self.worldmarket = _AsyncWorldmarketNamespace(self)
        self.skechers = _AsyncSkechersNamespace(self)
        self.pandora = _AsyncPandoraNamespace(self)
        self.bose = _AsyncBoseNamespace(self)
        self.landsend = _AsyncLandsendNamespace(self)
        self.neimanmarcus = _AsyncNeimanmarcusNamespace(self)
        self.ralphlauren = _AsyncRalphlaurenNamespace(self)
        self.columbia = _AsyncColumbiaNamespace(self)
        self.bootbarn = _AsyncBootbarnNamespace(self)
        self.sportsmans = _AsyncSportsmansNamespace(self)
        self.doordash = _AsyncDoordashNamespace(self)
        self.ubereats = _AsyncUbereatsNamespace(self)
        self.talabat = _AsyncTalabatNamespace(self)
        self._extract = AsyncExtractNamespace(self)
        # Every endpoint by name: search, describe, call, agent tools (_tools.py).
        self._tools = AsyncToolsNamespace(self)
        # Batch API: any data endpoint as one background job (_batch.py).
        self._batch = AsyncBatchNamespace(self)

    # -- transport ---------------------------------------------------------

    def _ensure_client(self) -> httpx.AsyncClient:
        # Safe without a lock: there is no ``await`` between the check and the
        # assignment, so concurrent coroutines cannot interleave here.
        if self._http_client is None:
            self._http_client = httpx.AsyncClient()
        return self._http_client

    async def _post(
        self,
        path: str,
        body: dict[str, Any],
        timeout: Optional[float] = None,
        no_retry: Sequence[int] = (),
    ) -> dict[str, Any]:
        return await async_request(
            "POST",
            path,
            api_key=self._api_key,
            base_url=self._base_url,
            timeout=timeout if timeout is not None else self._timeout,
            http_client=self._ensure_client(),
            rate_limiter=self._rate_limiter,
            retry=self._retry.without(no_retry) if no_retry else self._retry,
            json=body,
        )

    async def _get(self, path: str) -> dict[str, Any]:
        return await async_request(
            "GET",
            path,
            api_key=self._api_key,
            base_url=self._base_url,
            timeout=self._timeout,
            http_client=self._ensure_client(),
            rate_limiter=self._rate_limiter,
            retry=self._retry,
        )

    async def _send(
        self,
        method: str,
        path: str,
        *,
        json: Optional[dict[str, Any]] = None,
        params: Optional[dict[str, str]] = None,
        headers: Optional[dict[str, str]] = None,
    ) -> dict[str, Any]:
        """Any method, with an optional query string and extra headers (extract jobs)."""
        return await async_request(
            method,
            path,
            api_key=self._api_key,
            base_url=self._base_url,
            timeout=self._timeout,
            http_client=self._ensure_client(),
            rate_limiter=self._rate_limiter,
            retry=self._retry,
            json=json,
            params=params,
            extra_headers=headers,
        )

    async def _call(
        self,
        key: str,
        values: dict[str, Any],
        extra: dict[str, Any],
    ) -> dict[str, Any]:
        endpoint = ENDPOINTS[key]
        if endpoint.http == "GET":
            return await self._get(endpoint.path)
        body = build_body(endpoint, values, extra)
        timeout = endpoint.timeout_for(body, self._timeout)
        return await self._post(endpoint.path, body, timeout, endpoint.no_retry)

    # -- convenience -------------------------------------------------------

    async def search(self, query: str, **extra: Any) -> dict[str, Any]:
        """Shortcut for :meth:`google.search` (Google SERP via /api/v2/google)."""
        return await self.google.search(query, **extra)

    @property
    def tools(self) -> AsyncToolsNamespace:
        """Every endpoint by name, including ones with no named method yet.

        ``search`` (rank tools for a plain-language request), ``list``, ``describe``
        (inputs as JSON Schema), ``definitions`` (function definitions for an LLM
        API), ``call`` (run one by name, billed like the endpoint), and
        ``agent_tools`` / ``run_agent_tool``: search_tools, get_tool_details and
        call_tool, three tools that give an agent every endpoint.
        """
        return self._tools

    @property
    def batch(self) -> AsyncBatchNamespace:
        """The Batch API: many calls to any data endpoint as one background job.

        ``create`` (requests and/or a matrix), ``get`` (progress + paged items),
        ``wait``, ``results`` (streamed JSON lines), ``cancel`` and ``list``.
        Each item is billed like the single call; failed items are free.
        """
        return self._batch

    @property
    def extract(self) -> AsyncExtractNamespace:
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

    async def get_usage(self) -> UsageResponse:
        """Return the account's plan, credit balance, and usage for the period."""
        return await self._get("/api/v1/usage")  # type: ignore[return-value]

    async def aclose(self) -> None:
        """Close the underlying HTTP client and release its connection pool."""
        if self._http_client is not None:
            await self._http_client.aclose()
            self._http_client = None

    # Backwards-compatible alias for aclose().
    close = aclose

    async def __aenter__(self) -> AsyncScavioClient:
        return self

    async def __aexit__(self, *args: Any) -> None:
        await self.aclose()
