# China–UAE–America AI Ecosystem Network Data (as of 24 Dec 2026)

## Summary
Index research (read 2026-12-24), with OpenAI Stargate UAE page **verified live** 2026-12-24. This is a map-ready starter dataset, not an exhaustive census: China alone was reported >6,600 AI companies in June 2026 [S1]. Nodes are the key players named in sources below; scale is given only where sourced. **Do not render announced capacity as operating.** Key conflicts flagged §8.

**JSON schema:** `nodes:[{id,country,layer,role,scale,source}]`, `edges:[{source_id,verb,target_id,date,status,source}]` where `status∈{announced,contracted,operating,reported,ended/divested,unverified}` and `source` = key in Sources (exact URL there).

## 1. China nodes
|id|layer|role|scale (sourced)|source|
|---|---|---|---|---|
|cn-huawei|chip_designer/cloud/model|Ascend accelerators, HiSilicon, Huawei Cloud, Pangu|~572k accelerators H1 2026 (IDC via Reuters, reported); 28% China DC accelerator share H1 2026|S2,S1|
|cn-cambricon|chip_designer|AI accelerators (Siyuan)|2025 rev RMB6.50bn|S2|
|cn-biren,cn-moore-threads,cn-metax,cn-enflame|chip_designer|GPUs/accelerators; listed Dec2025–Sep2026 (reported)|—|S2|
|cn-hygon|chip_designer|server CPUs/accelerators|—|S2|
|cn-t-head|chip_designer|Alibaba in-house chips (Zhenwu)|10,000 Zhenwu 810E in a China Telecom DC (reported Jul2026)|S3|
|cn-kunlunxin|chip_designer|Baidu AI chips|chip sales ~RMB8bn expected 2026 (reported)|S3|
|cn-smic|fab|China's largest foundry; makes Ascend-class chips, 7nm-class|2025 rev ~US$9.33–9.37bn (sources differ slightly)|S2,S4|
|cn-hua-hong|fab|specialty/mature foundry|2025 rev US$2.40bn|S4|
|cn-cxmt|memory|DRAM, early HBM|2025 rev RMB61.8bn; STAR-listed 27Jul2026|S4,S2|
|cn-ymtc|memory|NAND flash (Xtacking)|parent CCSH 2025 rev RMB63.2bn|S4|
|cn-naura|equipment|etch/deposition/cleaning; largest domestic toolmaker|2025 rev RMB39.35bn|S4|
|cn-amec|equipment|plasma etch, MOCVD|2025 rev RMB12.38bn|S4|
|cn-alibaba-cloud|cloud/model|Alibaba Cloud + Qwen/Tongyi; T-Head|35.8% China AI-cloud H1 2025 (Omdia); 37% infra Q4 2025|S5|
|cn-volcano-engine|cloud/model|ByteDance cloud/MaaS; Doubao/Seed|14.8% AI-cloud H1 2025; Doubao ~420m MAU Sep2026 (QuestMobile, reported)|S5,S6|
|cn-huawei-cloud|cloud|Huawei Cloud|13.1% AI-cloud H1 2025|S5|
|cn-tencent-cloud|cloud/model|Tencent Cloud + Hunyuan|7% AI-cloud H1 2025|S5|
|cn-baidu-cloud|cloud/model|Baidu AI Cloud + ERNIE; Apollo Go|6.1% AI-cloud H1 2025|S5|
|cn-china-telecom,cn-china-mobile,cn-china-unicom|cloud/telecom|state carrier clouds (Tianyi etc.); govt workloads|carrier cloud rev ~RMB290bn 2025 combined (company-defined, reported)|S7|
|cn-deepseek|model_lab|open-weight DeepSeek V/R series|~120m MAU Sep2026 (reported)|S6,S8|
|cn-moonshot|model_lab|Kimi|Alibaba-backed (reported)|S8|
|cn-zhipu|model_lab|GLM (Z.ai); Tsinghua spinout; HK-listed Jan2026|—|S8|
|cn-minimax|model_lab|MiniMax M/Hailuo; HK-listed Jan2026|—|S8|
|cn-stepfun,cn-baichuan,cn-iflytek,cn-sensetime,cn-xiaomi|model_lab|Step / Baichuan (medical pivot) / speech / vision / MiMo|—|S8,S6|
|cn-gds,cn-vnet,cn-chindata,cn-range,cn-sinnet,cn-dayone|data_infra|third-party IDC/AIDC operators|VNET 1,007MW in service; Chindata 27% tracked operational MW (tracker, Dec2026)|S9,S10|
|cn-tsinghua,cn-peking-u,cn-zhejiang-u,cn-sjtu,cn-ustc,cn-nanjing-u|university|AI research/talent|—|S11|
|cn-cas,cn-baai,cn-shanghai-ai-lab,cn-zhejiang-lab,cn-caiict|research|CAS institutes, BAAI (2018), Shanghai AI Lab, Zhejiang Lab, CAICT (MIIT)|—|S11|
|cn-big-fund|state_capital|National IC Industry Investment Fund; Phase III May2024|Phase III RMB344bn registered capital|S12|
|cn-national-ai-fund,cn-national-vc-guidance-fund|state_capital|AI industry fund; VC guidance fund (26Dec2025, RMB100bn central, 20yr)|RMB60.06bn / RMB100bn (reported)|S12,S13|
|cn-hongshan,cn-idg,cn-hillhouse,cn-qiming,cn-zhenfund,cn-legend|vc_capital|private VC/PE|HongShan >US$56bn AUM (reported)|S13,S14|
|cn-hubble|vc_capital|Huawei investment arm, chip supply chain|—|S13|
|cn-state-council,cn-ndrc|government|AI Plus opinions 21Aug2025; NDRC coordinates|>70% terminal/agent adoption by 2027, >90% 2030 (targets)|S15|
|cn-cac,cn-miit,cn-mps,cn-samr,cn-nda,cn-nea|regulator|CAC genAI/algorithm/labelling rules; MIIT industry/ethics; MPS; SAMR; National Data Admin; NEA energy|1,245 genAI services CAC-filed by 31Oct2026 (reported)|S16|
|cn-state-grid,cn-southern-grid|energy|grid operators; AI+energy pilots|93 NEA pilots Nov2026; grid units scenario providers on 28|S17|
|cn-catl,cn-byd|energy/enterprise|battery/EV; AI adopters/investors|—|S13,S18|
|cn-icbc,cn-ping-an-bank,cn-cmb|enterprise_adopter|bank LLM deployment|ICBC >600 scenarios; CMB >1,500 scenarios, >80bn tokens/day (Q3 2026, reported)|S19|
|cn-jd,cn-meituan,cn-pinduoduo|enterprise_adopter|commerce/logistics AI|—|S18|

## 2. China internal edges
|source_id|verb|target_id|date|status|source|
|---|---|---|---|---|---|
|cn-smic|fabricates accelerators for|cn-huawei|2026|operating (reported)|S6,S2|
|cn-smic|fabricates for|cn-cambricon,cn-biren,cn-moore-threads,cn-metax,cn-t-head,cn-kunlunxin|Dec2025|reported|S2|
|cn-cxmt|supplies DRAM/HBM to (bottleneck)|cn-huawei|2026|reported; HBM caps output|S6|
|cn-naura,cn-amec|supply fab equipment to|cn-smic,cn-hua-hong,cn-cxmt|2026|operating (sector-level; contract detail unverified)|S4|
|cn-deepseek|serves models on|cn-huawei (Ascend)|2026|reported|S6|
|cn-alibaba-cloud|hosts/sells|Qwen models; cn-volcano-engine sells Doubao; cn-tencent-cloud sells Hunyuan; cn-baidu-cloud sells ERNIE|2025-26|operating|S8,S5|
|cn-cac|files/registers & regulates|public genAI services (all labs)|2023–2026|operating|S16|
|cn-state-council|sets AI Plus targets via|cn-ndrc|21Aug2025|operating (policy)|S15|
|cn-nda,cn-ndrc|steer East-Data-West-Compute hubs for|cn-gds,cn-vnet,cn-chindata,carrier clouds|2022–2026|operating|S9,S10|
|cn-big-fund|invests in|cn-smic,cn-ymtc,equipment suppliers|2014–2026|operating|S14|
|cn-national-ai-fund|led round in|Unitree Robotics (RMB2.5bn)|Mar2026|reported|S12|
|cn-tsinghua|spun out|cn-zhipu|2019|operating|S8|
|cn-baai|hubs collaboration among|universities, companies, institutes|2018–|operating|S11|
|cn-huawei|technology provider on 31/93 NEA AI+energy pilots with|cn-state-grid,cn-southern-grid|24Nov2026|contracted/announced|S17|
|cn-alibaba,cn-tencent (platforms)|backed rounds in|cn-deepseek,cn-moonshot,cn-minimax|2026|reported — verify per-round before rendering|S13|

## 3. UAE nodes
|id|layer|role|scale|source|
|---|---|---|---|---|
|ae-g42|compute/model holding|Abu Dhabi AI holding (2018)|Microsoft US$1.5bn minority stake 2024|S20|
|ae-core42|compute/cloud|sovereign cloud/AI infra (G42 Cloud+Injazat+Inception merger Oct2023)|—|S21|
|ae-khazna|data_centre|G42 DC operator; builds Stargate UAE|~74% UAE DC market Oct2024; >500MW 2025 (reported, conflicts §8)|S22|
|ae-inception42|models|Jais Arabic LLM with MBZUAI/Cerebras|Jais 2023; Jais 2 Dec2025; Jais 3 Oct2026 (reported)|S23|
|ae-presight,ae-space42,ae-aiq,ae-cpx|applied_ai|analytics / geospatial / energy AI (Presight–ADNOC JV) / cybersecurity|—|S21|
|ae-m42|health|Mubadala Health+G42 Healthcare (Apr2023); Cleveland Clinic Abu Dhabi|~480 facilities, >25 countries (reported 2026)|S24|
|ae-tii,ae-atrc|research/models|TII (ATRC pillar) — Falcon open models|Falcon 40B/180B 2023; Falcon-H1R Jan2026|S23,S25|
|ae-mbzuai|university|graduate AI university (2019); K2 Think with G42/Cerebras|140 faculty, 900 students (Dec2026 govt page)|S23|
|ae-khalifa-u,ae-uaeu,ae-aus,ae-nyuad|university|AI research/talent|—|S26|
|ae-mgx|sovereign_capital|AI investor, Mubadala+G42 founding partners, Mar2024|Fund I ~US$49bn closed Jul2026 (CNBC via secondary); ~US$100bn AUM target|S27|
|ae-mubadala,ae-adia,ae-adq-limad,ae-icd,ae-ihc|sovereign_capital|SWFs / holding cos|ADIA ~US$1.1tn est. (not disclosed); Mubadala ~US$330–385bn (estimates differ)|S28|
|ae-aiatc|government|Abu Dhabi AI & Advanced Tech Council (Law 3/2024); announced MGX|2024|S25|
|ae-ai-data-authority|government/regulator|Federal AI & Data Authority (14Jun2026) absorbing AI Office, UAE Data Office, TDRA digital-govt sector|—|S29|
|ae-tdra,ae-difc,ae-adgm,ae-cbuae|regulator|telecom/digital; free-zone data regimes (DIFC Reg.10); Central Bank (insurance + AI/ML guidance Feb2026)|—|S29,S30|
|ae-eand,ae-du,ae-moro-hub|telecom/data_centre|e& and du: connectivity, sovereign cloud, DCs; Moro Hub Dubai|du: 5 Tier III facilities (Dec2026)|S31,S32|
|ae-adnoc,ae-masdar|energy|ADNOC (AI adopter, AIQ JV); Masdar renewables for DCs|—|S33|
|ae-dha,ae-doh,ae-mohap,ae-sha|health_regulator|Dubai / Abu Dhabi / federal-northern / Sharjah health authorities|—|S34|
|ae-dhic|health_regulator|Dubai Health Insurance Corporation (claims directive eff. Nov2025)|—|S34|
|ae-eclaimlink,ae-nabidh|health_platform|Dubai e-claims / Dubai HIE (DHA)|mandatory connection, licence condition|S34|
|ae-shafafiya,ae-malaffi|health_platform|Abu Dhabi e-claims / HIE (DoH; Malaffi via Abu Dhabi Health Data Services)|mandatory|S34|
|ae-riayati|health_platform|MOHAP National Unified Medical Record + e-Claims Post Office|linked to Malaffi/NABIDH (reported)|S34|
|ae-daman|payer|National Insurance Co. (Daman), PureHealth; Thiqa administrator|>3m members (reported)|S35|
|ae-orient,ae-sukoon,ae-adnic,ae-gig-gulf,ae-salama,ae-takaful-emarat,ae-dubai-insurance,ae-emirates-insurance,ae-cigna,ae-metlife|payer|health insurers/takaful (DHA-permitted list: 45 insurers, 11Nov2026)|20 can sell Essential Benefits Plan|S36|
|ae-nas,ae-neuron,ae-mednet,ae-nextcare,ae-almadallah,ae-inayah,ae-globemed,ae-msh|tpa|claims administrators/networks (do not carry risk)|—|S36,S35|
|ae-purehealth,ae-seha|provider|PureHealth group; SEHA 14 hospitals/46 clinics (reported)|9M2026 rev AED22.4bn (reported)|S24|
|ae-dubai-health,ae-ehs|provider|Dubai public academic system; Emirates Health Services (north)|—|S24|
|ae-burjeel,ae-nmc,ae-mediclinic,ae-aster,ae-thumbay,ae-zulekha,ae-prime|provider|private hospital groups|—|S24|
|us-microsoft,us-openai,us-nvidia,us-oracle,us-cisco,us-aws,us-google,us-anthropic,us-xai,us-blackrock,us-cerebras,us-uber|america (for edges)|cloud/models/chips/capital/robotaxi platform|see edges|below|

## 4. UAE internal edges
|source_id|verb|target_id|date|status|source|
|---|---|---|---|---|---|
|ae-mubadala|transferred Injazat+Khazna into, took stake in|ae-g42|2Nov2020|operating|S22|
|ae-mubadala + ae-g42|founded|ae-mgx|11Mar2024|operating|S22|
|ae-g42|owns/controls|ae-core42,ae-khazna,ae-inception42,ae-presight,ae-space42,ae-cpx|2026|operating (stakes vary; Presight/Space42 listed)|S21|
|ae-mubadala + ae-g42|combined health arms into|ae-m42|Apr2023|operating|S24|
|ae-presight + ae-adnoc|joint-venture|ae-aiq|—|operating|S21|
|ae-inception42 + ae-mbzuai|co-developed|Jais / Jais 2 / Jais 3|2023/2025/2026|operating|S23|
|ae-tii|released|Falcon models|2023–2026|operating|S23|
|ae-eand + ae-core42|launched Sovereign AI Compute platform|UAE organisations|Jul2026|announced/operating (reported)|S37|
|ae-du|launched|du Data Centres sub-brand|Dec2026|announced|S32|
|ae-cbuae|regulates onshore insurers/TPAs (Federal Decree-Law 6/2025)|ae-daman,ae-orient,ae-sukoon,TPAs|16Sep2025|operating|S30|
|ae-dha|licenses & mandates NABIDH+eClaimLink for|Dubai providers/payers|2021–2026|operating|S34|
|ae-doh|licenses & mandates Malaffi+Shafafiya for|Abu Dhabi providers/payers/TPAs|—|operating|S34|
|ae-mohap|runs Riayati for|northern-emirate providers|—|operating|S34|
|ae-daman|administers Thiqa for|ae-doh / Abu Dhabi nationals|—|operating|S30|
|payers (ae-orient etc.)|delegate claims/networks to|ae-nas,ae-neuron,ae-mednet,ae-nextcare etc.|—|operating (pairings vary by plan — do not draw specific pairs without plan source)|S35|
|ae-purehealth|owns|ae-seha,ae-daman,Rafed,PureLab|2026|operating|S24|
|ae-ai-data-authority|absorbed|AI Office, UAE Data Office, TDRA digital-govt sector|14Jun2026|operating|S29|

## 5. UAE–China edges
|source_id|verb|target_id|date|status|source|
|---|---|---|---|---|---|
|cn-sensetime|agreed EMEA R&D HQ in Abu Dhabi, supported by|ADIO (Abu Dhabi Investment Office)|23Jul2019|announced (current scale unverified)|S38|
|cn-alibaba-cloud|operates Dubai region; launched 2nd Dubai DC with Qwen/PAI|UAE customers (Wio Bank, ACCUMED named)|2016; 14Oct2025|operating / announced (MoUs for some)|S39|
|cn-huawei|jointly released IntelligentRAN with|ae-eand,ae-du|13Jun2022|announced|S39|
|ae-du|signed MoU with|cn-china-mobile-international|Dec2026|announced (MoU)|S32|
|ae-du|signed cybersecurity MoU with|cn-huawei|Dec2026|announced (MoU)|S32|
|cn-baidu (Apollo Go)|permitted/tested, then commercial robotaxis via Dubai RTA; ops centre Dubai|Dubai RTA, Dubai Taxi Co., us-uber|2025–2026|operating (reported; fleet size conflicts)|S40|
|cn-weride|driverless paid robotaxis in Dubai with Tawasul +|us-uber|31Mar2026|operating (reported)|S40|
|cn-pony-ai|road-test permit in|Dubai|Sep2025|announced/testing|S40|
|ae-g42|divested China investments / phased out Huawei equipment under US pressure|Chinese suppliers|Dec2023–Feb2024|ended/divested (reported)|S22|
|China–UAE "$5bn partnership"|targets AI/renewables/infra, G42 with Chinese tech giants|—|2025|**unverified** — only low-authority secondary source found; no primary confirmation|S41|

## 6. UAE–America edges
|source_id|verb|target_id|date|status|source|
|---|---|---|---|---|---|
|us-microsoft|invested US$1.5bn minority stake + board seat in|ae-g42|15–16Apr2024|contracted/operating|S20|
|ae-g42|migrates data platform to / runs AI on|us-microsoft Azure; Jais in Azure catalog|2024|operating|S20|
|us-microsoft|committed US$15.2bn UAE investment 2023–2029 (incl. G42 stake, DC capex)|UAE|3Nov2025|announced/contracted|S42|
|us-openai + ae-g42 + us-oracle + us-nvidia + us-cisco + SoftBank (JP)|build Stargate UAE 1GW cluster, Abu Dhabi; 200MW expected live 2026|UAE-US AI Campus (5GW plan)|22May2025|announced; **live status unverified Dec2026 — no commissioning announcement found in one tracker**|S43 (verified live),S44|
|ae-mgx|initial equity funder of US Stargate with|us-openai,us-oracle,SoftBank|Jan2025|contracted|S45|
|ae-mgx + us-blackrock/GIP + us-microsoft|co-founded AI Infrastructure Partnership (US$30bn equity target, up to US$100bn)|US/partner DCs|Sep2024|operating|S27|
|ae-mgx|holds equity in|us-openai,us-anthropic,us-xai|2025–2026|reported (amounts undisclosed/conflicting)|S27|
|us-aws|operates Middle East (UAE) region me-central-1|UAE customers|Aug2022|operating; **reported disrupted after Mar2026 strikes — verify current status**|S46|
|us-microsoft Azure|operates UAE North (Dubai) + UAE Central (Abu Dhabi)|UAE customers|Jun2019|operating|S46|
|us-oracle|operates UAE East (Dubai) + UAE Central (Abu Dhabi); du National Hypercloud (Oracle Alloy)|UAE, ae-du|2020/2021; Jul2025|operating|S46,S39|
|us-google|no UAE cloud region; serves from Doha/Dammam|UAE|Dec2026|operating (absence verified by trackers)|S46|
|ae-du|builds/operates hyperscale DC, Microsoft main tenant (AED2bn)|us-microsoft|2025|contracted/announced|S47|
|ae-adnoc + ae-masdar + us-microsoft|evaluate Masdar renewable supply to Microsoft DCs; AI for CCS|UAE|2024–2025|announced|S33|
|us-cerebras|compute partner for Jais/K2 Think with|ae-inception42,ae-mbzuai,ae-g42|2023–2026|operating|S23|
|ae-adnoc + ae-g42|signed OpenAI frontier deployment deal|us-openai|2Nov2026|announced (Reuters via secondary)|S22|

## 7. Reading the map
China = full-stack domestic substitution (chips→cloud→open models) under CAC filing + AI Plus targets, HBM/memory as bottleneck. UAE = sovereign capital (MGX/Mubadala) + G42 operating stack + US chips/cloud/models, with a parallel, thinner China layer (Alibaba Cloud Dubai, Huawei/CMI telecom MoUs, SenseTime, Chinese robotaxis) that was deliberately cut back at G42 in 2023–24. Health is a separate regulated subgraph: CBUAE (solvency/licensing) × DHA/DoH/MOHAP (mandates, HIE, e-claims) × payers × TPAs × providers, with PureHealth/Daman/SEHA and M42 as the AI-relevant integrators.

## 8. Could not verify / conflicts
- **$5bn China–UAE AI partnership (2025)**: only uecn.org-type secondary pages; no government/company primary found. Treat as unverified, do not draw as contracted.
- **Stargate UAE / Khazna capacity**: 1GW/200MW-2026 announced [S43]; tracker says two 100MW buildings enclosed Aug2026, no commissioning announced, Khazna ~300MW live vs >500MW claimed elsewhere. Status = announced/under construction, not operating.
- **MGX scale/deals**: US$49bn Fund I, OpenAI/Anthropic/xAI stakes, Aligned ~US$40bn — secondary reporting of CNBC; amounts per lab undisclosed/conflicting.
- **China 2026 model versions, DeepSeek external rounds, chip shares**: fast-moving secondary trackers disagree; use lab-level nodes, not version-level, unless re-verified.
- **AWS UAE disruption (Mar–Sep2026)** and July2026 US export-control easing for UAE/G42: reported in trackers; needs primary BIS/AWS confirmation before rendering as fact.
- Specific payer↔TPA pairings, SenseTime Abu Dhabi current headcount, and G42 ownership % in listed subsidiaries: not sourced here.
- No exhaustive census attempted (6,600+ China AI firms; 45 DHA insurers alone).

## Sources (all index, read 2026-12-24, except S43 verified live)
S1 https://asiaai.fyi/guides/china-ai-industry-map/ · S2 https://www.icmintelligence.com/p/chinas-semiconductor-landscape-2026 · S3 https://mkefactsettd.maybank-ke.com/PDFS/545878.pdf · S4 https://www.vlsi.kr/en/china-semiconductor-ranking-top20-en/ · S5 https://www.scmp.com/tech/big-tech/article/3325034/alibaba-holds-wide-lead-over-rivals-bytedance-huawei-tencent-chinas-ai-cloud-market · S6 https://seanposition.com/blog/china-ai-companies-chips-export-controls-stocks/ · S7 https://www.tapereader.us/studies/ai-buildout-atlas/china/C08-cloud.html · S8 https://vivarium.sh/wiki/wiki/Chinese_AI_labs.html · S9 https://behindthewall.be/industry-reports/china-ai-data-centres · S10 https://www.dcmarketinsights.com/data/data-centers/china?pg=1 · S11 https://www.cnaisi.cn/gywm · S12 https://www.apick.net/articles/how-china-funds-ai-not-venture-capital/ · S13 https://asiaai.fyi/guides/asia-startup-funding-watch/ · S14 https://www.greathandshake.com/en/chinas-private-equity-and-venture-capital-industry-how-hongshan-hillhouse-and-idg-capital-became-global-investment-powerhouses/ · S15 https://www.nuvora.studio/china-ai/guide/regulation/ai-plus-action-plan · S16 https://asiaai.fyi/guides/china-ai-policy-and-regulation/ · S17 https://www.thetechbag.com/blog/china-93-ai-energy-pilots-huawei-31-deepseek-none · S18 https://peoplesdaily.pdnews.cn/china/er/30053671971 · S19 https://bccci.net/blog/ai-integration-scenarios-expanding-across-banking-sector/ · S20 https://blogs.microsoft.com/blog/2024/04/15/microsoft-and-g42-partner-to-accelerate-ai-innovation-in-uae-and-beyond/ · S21 https://aiwiki.ai/wiki/g42 · S22 https://www.arageek.com/en/company/g42 · S23 https://www.mediaoffice.abudhabi/en/abu-dhabi-emerging-global-ai-hub/developing-open-source-ai-models-in-abu-dhabi-through-advanced-research-and-international-partnerships/ · S24 https://outlookmiddleeast.com/top-lists/healthcare-companies-abu-dhabi/ · S25 https://epicuae.org/research/algorithmic-state · S26 https://www.uaeaicenter.com/blog/mbzuai-uae-ai-research · S27 https://www.uaeaicenter.com/blog/mgx-uae-ai-investment · S28 https://epicuae.org/research/sovereign-capital · S29 https://theuaedaily.com/2026/12/04/who-regulates-ai-in-the-uae/ · S30 https://www.kayrouzandassociates.com/insights/uae-health-insurance-employer-obligations-claims-disputes · S31 https://www.technologysage.com/uae-data-residency-cloud-providers/ · S32 https://www.du.ae/about/media-centre/newsdetail/du-wraps-gitex-global-2026-with-new-data-centres · S33 https://aimagazine.com/news/the-rise-of-renewable-ai-data-centres-adnoc-microsoft · S34 https://www.xamun.ai/blog/nabidh-malaffi-riayati-which-applies · S35 https://en.insurancear.org/health-insurance-companies-uae/ · S36 https://medicalinsurance.ae/dha/ · S37 https://datacentremagazine.com/news/inside-e-uae-and-core42s-sovereign-ai-cloud-strategy · S38 https://www.sensetime.com/en/news/3911 · S39 https://hq-haiwhen.vercel.app/en/market-intel/AE-01 · S40 https://techfinder.ae/blog/dubais-robotaxis-went-commercial-in-2026-heres-the-real-timeline · S41 https://uecn.org/investment-and-innovation-ecosystems-a-new-era-of-china-uae-ai-cooperation/ · S42 https://blogs.microsoft.com/on-the-issues/2025/11/03/microsofts-15-2-billion-usd-investment-in-the-uae/ · S43 https://openai.com/index/introducing-stargate-uae/ · S44 https://DatacentersX.com/deployment-uae-us-ai-campus.html · S45 https://openai.com/index/announcing-the-stargate-project/ · S46 https://webmaster.ae/blog/uae-cloud-hosting-data-centres · S47 https://datacentremagazine.com/hyperscale/what-the-du-hyperscale-data-centre-deal-means-for-microsoft
