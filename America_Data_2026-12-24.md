# American AI Ecosystem — Network Map Data (as of 24 Dec 2026)

## Summary
Index-only research (read 2026-12-24; no live verification). The Dec-2026 web index is dominated by secondary aggregators/trackers summarising filings/releases; figures below are **as sourced, with date**, not independently audited. Core structure: NVIDIA/AMD/Broadcom + hyperscaler custom silicon → TSMC (Arizona+Taiwan) + HBM trio → hyperscalers/neoclouds → OpenAI/Anthropic/Google DeepMind/Meta/xAI(SpaceXAI) → enterprise/defense adopters, financed circularly by hyperscalers, sovereign (MGX/QIA/SoftBank), VC and private credit, powered increasingly via nuclear/gas PPAs, governed by BIS export controls + state AI laws (no comprehensive federal AI statute per sources). **Conflicts flagged** where sources disagree; do not merge conflicting valuations.

Node schema: `id,name,layer,role,scale,scale_date,source_url,confidence`
Edge schema: `source_id,verb,target_id,detail,date,status,source_url,confidence`
Verbs: supplies / manufactures_for / hosts / invests_in / commits_to_buy / licenses / partners / regulates / powers / finances / hires_from / distributes

## Findings

### 1. Nodes — key players by layer

#### Chip designers / accelerators
| id | name | layer | role | scale (sourced) | source |
|---|---|---|---|---|---|
|nvidia|NVIDIA|chip_designer|GPU systems+CUDA, dominant AI accelerator|Q2 2026 rev $91.16B, 64% top-10 fabless|https://www.thecodew.com/2026/11/evergreen-key-players-semiconductor-supply-chain.html|
|amd|AMD|chip_designer|Instinct GPUs, EPYC CPUs|6GW OpenAI deal, warrant 160M shares|https://fourweekmba.com/ai-openais-chip-deals-compared-26gw-and-who-pays-whom/|
|broadcom|Broadcom|chip_designer|Custom XPUs (Google TPU, OpenAI), networking|10GW OpenAI; ~3.5GW Anthropic TPU from 2027|https://aimagazine.com/news/inside-broadcom-anthropic-googles-ai-compute-partnership|
|intel|Intel|chip_designer+fab|Xeon/Gaudi, Intel Foundry|US gov ~9.9% Aug 2025|https://compute-monitor.com/deals/intel-usgov|
|qualcomm|Qualcomm|chip_designer|Edge/mobile AI silicon, TSMC 2nm design|TSMC Arizona customer|https://asia.nikkei.com/business/tech/semiconductors/tsmc-to-accelerate-us-expansion-at-265bn-site-with-trump-s-backing|
|apple_si|Apple|chip_designer+adopter|Apple silicon, Private Cloud Compute; licenses Gemini|~$1B/yr Gemini reported, unverified|https://ai2.work/blog/apple-s-new-ceo-inherits-a-hardware-empire-without-a-frontier-model|
|cerebras|Cerebras|chip_designer|Wafer-scale inference/training|Nasdaq IPO May 2026, $5.55B raised|https://aifundingtracker.com/ai-chip-startups/|
|groq|Groq|chip_designer|Deterministic LPU inference; tech licensed to NVIDIA|~$17-20B licence Dec 2025 (conflict)|https://www.salientpr.com/blog/ai-infrastructure-companies-where-the-story-is|
|sambanova|SambaNova|chip_designer|Reconfigurable dataflow systems|$1B at $11B val. Jul 2026|https://tensorcore.si/ai-chip-startups/|
|tenstorrent|Tenstorrent|chip_designer|RISC-V AI IP/chips|$1.5B Series E, $6.2B val. Oct 2026|https://aifundingtracker.com/ai-chip-startups/|
|etched|Etched|chip_designer|Transformer-only ASIC|~$21B reported Aug 2026, unverified|https://tensorcore.si/ai-chip-startups/|
|google_tpu|Google TPU|chip_designer (in-house)|TPU 8t/8i training/inference|Anthropic up to 1M chips / multi-GW|https://cryptobriefing.com/google-anthropic-broadcom-tpu-deal/|
|aws_trainium|AWS Trainium/Inferentia|chip_designer (in-house)|AWS custom accelerators|Trainium+Graviton >$10B annualised (Mar 2026)|https://www.zacks.com/stock/news/2889010/apple-vs-amazon-which-ai-driven-tech-stock-has-an-edge-now|
|ms_maia|Microsoft Maia|chip_designer (in-house)|Maia 200 inference accelerator|Production Oct 2026 reported|https://www.business-standard.com/amp/technology/tech-news/ai-in-2026-big-tech-business-strategy-competition-126120300771_1.html|

#### Fabs / manufacturing / memory / equipment (incl. foreign nodes essential to US map)
|tsmc|TSMC|fab|Leading-edge foundry, Phoenix Arizona|Official $265B Arizona plan Dec 2026; >90% leading-edge logic claimed|https://asia.nikkei.com/business/tech/semiconductors/tsmc-to-accelerate-us-expansion-at-265bn-site-with-trump-s-backing|
|samsung|Samsung Electronics|fab+memory|Foundry + HBM|HBM4 shipments Feb 2026|https://whatledto.com/events/hbm-memory-supply|
|sk_hynix|SK hynix|memory|HBM leader; Indiana packaging plant|~50-62% HBM share estimates vary|https://www.kovaragrid.com/research/hbm-supply-sk-hynix-samsung-micron|
|micron|Micron|memory|Only US HBM maker|HBM4 volume for Vera Rubin Q1 2026; ~18-22% share est.|https://whatledto.com/events/hbm-memory-supply|
|asml|ASML|equipment|Sole EUV lithography|2026 rev est. $34.5B|https://www.thecodew.com/2026/11/evergreen-key-players-semiconductor-supply-chain.html|
|amat|Applied Materials|equipment|Deposition/etch/CMP|Q rev $10.41B|https://worldmoneyroadmap.com/en/guides/ai-chip-supply-chain/|
|lam|Lam Research|equipment|Etch/deposition, HBM stacking|Q rev $8.22B|https://worldmoneyroadmap.com/en/guides/ai-chip-supply-chain/|
|kla|KLA|equipment|Inspection/metrology|Q rev $4.14B|https://worldmoneyroadmap.com/en/guides/ai-chip-supply-chain/|
|arm|Arm|chip IP|CPU IP, Stargate tech partner|—|https://aiwiki.ai/wiki/mgx|

#### Cloud / hyperscalers / neoclouds / data-centre developers
|aws|Amazon AWS|hyperscaler|Largest cloud, Bedrock model marketplace|26-28% share Q2-Q3 2026; Q3 rev $46.0B; 2026 capex ~$220B|https://kurums.com/hyperscalers-data-center-footprint-aws-microsoft-google-meta/|
|azure|Microsoft Azure|hyperscaler|Cloud + Copilot, OpenAI anchor|19-20% share; Azure +48% Sep qtr; capex ~$175B|https://kurums.com/hyperscalers-data-center-footprint-aws-microsoft-google-meta/|
|gcp|Google Cloud|hyperscaler|Cloud + TPU/Gemini distribution|15-16% share; Q3 rev $30.7B +103%; capex $195-205B|https://kurums.com/hyperscalers-data-center-footprint-aws-microsoft-google-meta/|
|meta_dc|Meta (compute)|hyperscaler-internal|Own AI campuses Hyperion/Prometheus|Capex $135-145B 2026|https://kurums.com/hyperscalers-data-center-footprint-aws-microsoft-google-meta/|
|oracle|Oracle OCI|hyperscaler|Stargate landlord/cloud|OCI $7.4B +121%; RPO $664B; FY26 capex $55.7B|https://kurums.com/hyperscalers-data-center-footprint-aws-microsoft-google-meta/|
|coreweave|CoreWeave|neocloud|NVIDIA GPU cloud|Backlog $132.5B Sep 2026; Q3 rev $3.66B|https://olympusservices.net/ai-gpu-clouds-coreweave-vs-nebius-vs-crusoe/|
|nebius|Nebius|neocloud|GPU cloud (non-US origin, US contracts)|Q3 rev $981M; contracted $38.7B|https://olympusservices.net/ai-gpu-clouds-coreweave-vs-nebius-vs-crusoe/|
|crusoe|Crusoe|neocloud+developer|Builds power+campuses, Stargate Abilene|$30.9B val. Sep 2026; ~1GW operational|https://olympusservices.net/ai-gpu-clouds-coreweave-vs-nebius-vs-crusoe/|
|lambda|Lambda|neocloud|GPU cloud|Named in neocloud tier|https://sepahsalar.org/research/neoclouds/|
|fluidstack|Fluidstack|neocloud/developer|Modular DC, Anthropic lease backstop context|—|https://compute-monitor.com/deals/avgo-anth-tpu|
|equinix|Equinix|dc_developer|Colocation/interconnection xScale|280 DCs; 2026 rev guide $10.2B|https://www.strategicrevenueinsights.com/blogs/largest-data-center-companies|
|digital_realty|Digital Realty|dc_developer|Wholesale/colocation|3.1GW IT load; rev guide $6.9B|https://www.strategicrevenueinsights.com/blogs/largest-data-center-companies|
|qts|QTS (Blackstone)|dc_developer|Hyperscale campuses|>2GW under contract claimed|https://physicalailab.io/en/ai-infrastructure-companies-by-layer/|
|vantage|Vantage|dc_developer|Gigawatt campuses, Stargate WI/TX|1.4GW Frontier Texas|https://physicalailab.io/en/ai-infrastructure-companies-by-layer/|
|aligned|Aligned Data Centers|dc_developer|Hyperscale developer|~$40B acquisition 2026|https://beinsure.com/news/blackstone-apollo-and-blue-owl-expand-private-credit-financing-for-ai/|
|applied_digital|Applied Digital / IREN|dc_developer|Miner-turned AI hosts|IREN $9.7B Microsoft deal reported|https://rackshore.com/guides/ai-data-center-companies/|

#### Frontier model labs
|openai|OpenAI|frontier_lab|GPT/ChatGPT/Codex|$852B val. Mar 2026 $122B round; $1.25T reported Nov 2026 — CONFLICT/unverified; ~900M WAU claimed|https://www.siliconreport.com/who-is-winning-ai-venture-capital-2026-8c606248|
|anthropic|Anthropic|frontier_lab|Claude/Claude Code|$965B Series H May 2026; IPO Nov 2026 ~$1.5T reported; run-rate $47-65B mid-2026 claims vary|https://www.nextfin.ai/en/news/amazon-google-investors-anthropic-965-billion-bet-cef5ee63a8|
|deepmind|Google DeepMind|frontier_lab|Gemini|Gemini app 950M MAU claimed Q2 2026|https://market.serviceful.com/archive/index-sep-2-26.html|
|meta_msl|Meta Superintelligence Labs|frontier_lab|Muse/Llama, Meta AI|Capex above; Scale stake below|https://aidigested.com/companies/meta-ai|
|xai|xAI / SpaceXAI|frontier_lab|Grok, Colossus Memphis|$230B Series E Jan 2026; SpaceX acquisition $250B Feb 2026 reported|https://www.revenuememo.com/p/xai-funding|
|ssi|Safe Superintelligence|frontier_lab (neolab)|Safe superintelligence, no product|$32B reported Apr 2025|https://tractionwire.com/what-is-an-ai-neolab|
|tml|Thinking Machines Lab|frontier_lab|Tinker API, Inkling open model|$2B seed at $12B Jul 2025|https://tractionwire.com/what-is-an-ai-neolab|
|reflection|Reflection AI|frontier_lab|Open/agentic models|$2B at $8B Oct 2025; ~$25B reported Jun 2026|https://tractionwire.com/what-is-an-ai-neolab|
|periodic|Periodic Labs|frontier_lab|AI scientists, materials|$300M seed Sep 2025|https://tractionwire.com/what-is-an-ai-neolab|
|microsoft_ai|Microsoft AI / MAI|frontier_lab|MAI models, Copilot, Phi|7 MAI models Jun 2026 reported|https://www.peoplematters.in/amp/article/ai-and-emerging-tech/big-techs-biggest-ai-bets-of-2026-who-invested-billions-and-where-did-the-money-go-53777|
|amazon_nova|Amazon Nova/Ergo|frontier_lab|Nova + Ergo open-weight Dec 2026|Ergo 1.1T/55B active|https://www.business-standard.com/amp/technology/tech-news/ai-in-2026-big-tech-business-strategy-competition-126120300771_1.html|

#### Open-model providers (overlap nodes above; distinct where separate)
Meta Llama/Muse Glimmer, OpenAI gpt-oss (Apache 2.0, Aug 2025), Google Gemma 4 (Apache 2.0), NVIDIA Nemotron 3, Microsoft Phi-4, IBM Granite, Ai2 OLMo, Thinking Machines Inkling, Amazon Ergo — catalogue: https://maple.ai/blog/american-open-weight-models
|ibm|IBM|open_model+enterprise|Granite, watsonx|Granite 4.1 Apr 2026|https://www.bajioinvest.com/en/insights/united-states-open-weights-closed-flagships|
|ai2|Allen Institute for AI (Ai2)|open_model+research|OLMo open data/code/models|OLMo 32B Dec 2025|https://maple.ai/blog/american-open-weight-models|
|hf|Hugging Face|open infra|Model hub/Transformers|$4.5B val. 2023; NVIDIA acquisition $11.9B Sep 2026 reported — UNVERIFIED primary|https://sterlingcharts.com/sectors/ai-software/capital|

#### Data / AI infrastructure & applications
|scale|Scale AI|data_infra|Labelling/evals, defence data|$29B val. Jun 2025 Meta deal|https://defillama.com/pre-ipo/scale-ai|
|databricks|Databricks|data_infra|Lakehouse/Mosaic AI|$134B Dec 2025; $236B Dec 2026 reported — date-stamp required|https://sterlingcharts.com/sectors/ai-software/capital|
|snowflake|Snowflake|data_infra|Data cloud + AI|~$68.5B tracked|https://www.techstackipo.com/companies|
|palantir|Palantir|data_infra+defense|AIP, Maven Smart System|US gov rev $687M Q1 2026|https://knowlegic.com/articles/how-defense-money-became-ai-fastest-growing-business|
|salesforce|Salesforce|enterprise_ai|Agentforce CRM AI|Leader tier F500 tracker|https://www.salttechno.ai/datasets/fortune-500-ai-adoption-2026/|
|servicenow|ServiceNow|enterprise_ai|Workflow agents|Leader tier|https://www.salttechno.ai/datasets/fortune-500-ai-adoption-2026/|
|arista_cisco|Arista / Cisco|networking|AI Ethernet/switching|Networking layer listed|https://physicalailab.io/en/ai-infrastructure-companies-by-layer/|
|dell_hpe_smci|Dell / HPE / Supermicro|servers|AI servers/racks|Server layer listed|https://physicalailab.io/en/ai-infrastructure-companies-by-layer/|
|vertiv_etc|Vertiv / Eaton / Schneider|power_cooling|Power/cooling gear|Layer listed|https://physicalailab.io/en/ai-infrastructure-companies-by-layer/|

#### Research universities / labs
|stanford|Stanford SAIL/HAI|university|AI research, talent to labs|HAI >$50M grants claimed|https://collegecliffs.com/ai-research-arms-race-top-us-colleges/|
|mit|MIT CSAIL|university|AI research|—|https://collegecliffs.com/ai-research-arms-race-top-us-colleges/|
|cmu|Carnegie Mellon|university|ML/robotics; Google GPU cloud|Google Public Sector partnership Mar 2025|https://www.cmu.edu/news/stories/archives/2025/March/google-partnership|
|berkeley|UC Berkeley BAIR/CHAI|university|RL/robotics/alignment|—|https://collegecliffs.com/ai-research-arms-race-top-us-colleges/|
|harvard|Harvard|university|AI research (top-5 US list)|—|https://collegecliffs.com/ai-research-arms-race-top-us-colleges/|

#### Venture / sovereign / private capital
|a16z|Andreessen Horowitz|vc|$15B funds Jan 2026; OpenAI/Anthropic/xAI/TML|https://www.siliconreport.com/top-ai-venture-capital-firms-ranked-2026-0b165ebd|
|sequoia|Sequoia Capital|vc|OpenAI+Anthropic+xAI simultaneously|$7B raised 2026 reported|https://www.siliconreport.com/top-ai-venture-capital-firms-ranked-2026-0b165ebd|
|thrive|Thrive Capital|vc|Concentrated OpenAI bet|$10B fund Feb 2026|https://www.siliconreport.com/top-ai-venture-capital-firms-ranked-2026-0b165ebd|
|lightspeed|Lightspeed|vc|Anthropic co-lead|$9B funds 2025|https://waveup.com/blog/top-vc-investing-in-ai/|
|iconiq|ICONIQ|vc|Anthropic concentration|~$4B into Anthropic claimed|https://www.siliconreport.com/who-is-winning-ai-venture-capital-2026-8c606248|
|general_catalyst_khosla|General Catalyst / Khosla / Menlo|vc|Frontier+app bets|—|https://waveup.com/blog/top-vc-investing-in-ai/|
|softbank|SoftBank|sovereign_adjacent_capital|Stargate chair/funder, OpenAI lead|—|https://aiwiki.ai/wiki/mgx|
|mgx|MGX (Abu Dhabi)|sovereign_capital|Stargate, OpenAI/xAI/Anthropic stakes|~$50B fund Jun 2026 claimed|https://aiwiki.ai/wiki/mgx|
|qia|Qatar Investment Authority|sovereign_capital|xAI/Anthropic investor|—|https://www.datacenterdynamics.com/en/news/elon-musks-xai-raises-20bn-to-fund-data-center-build-out/|
|blackstone|Blackstone|private_capital|QTS, CoreWeave debt, Anthropic XPV|AI ~7% of $1.4T AUM Q3 2026|https://beinsure.com/news/blackstone-apollo-and-blue-owl-expand-private-credit-financing-for-ai/|
|apollo|Apollo|private_capital|Anthropic XPV, SpaceX GPU lease $40B claimed|—|https://beinsure.com/news/blackstone-apollo-and-blue-owl-expand-private-credit-financing-for-ai/|
|blue_owl|Blue Owl|private_capital|Meta Hyperion 80% JV|$20B digital infra AUM|https://beinsure.com/news/blackstone-apollo-and-blue-owl-expand-private-credit-financing-for-ai/|
|brookfield|Brookfield|private_capital|$100B AI infra programme w/ NVIDIA+KIA|—|https://beinsure.com/news/blackstone-apollo-and-blue-owl-expand-private-credit-financing-for-ai/|
|blackrock_gip|BlackRock GIP|private_capital|AIP/Aligned acquisition|—|https://beinsure.com/news/blackstone-apollo-and-blue-owl-expand-private-credit-financing-for-ai/|

#### Government / regulators / export controls
|bis|Commerce BIS|regulator|Export Administration Regulations, chip licences|H200 case-by-case rule 15 Jan 2026|https://www.federalregister.gov/documents/full_text/html/2026/01/15/2026-00789.html|
|white_house|White House / OSTP|government|AI Action Plan, executive orders|EO14179 Jan 2025; EO14365 Dec 2025; EO14409 Jun 2026|https://9to5ai.tech/topic/us-ai-policy|
|doj_ftc|DOJ / FTC|regulator|Antitrust, consumer protection, state-law challenges|No comprehensive federal AI statute (Dec 2026)|https://www.devjpt.com/en/blog/us-ai-regulation/|
|dod|Dept of Defense / CDAO|government_adopter|$200M ceilings each OpenAI/Anthropic/Google/xAI Jul 2025|https://techjournal.org/federal-ai-spending|
|nist_nsf_doe|NIST / NSF / DOE / NRC / FERC|government|Standards, research, nuclear/grid licensing|NRC Crane review pending 2027|https://enorb.com/articles/nuclear-ppas-data-centres/|
|states|California / New York / Colorado etc.|regulator|SB53, RAISE Act, high-risk AI laws|CA Sep 2025; NY Dec 2025|https://9to5ai.tech/topic/us-ai-policy|
|chips_office|CHIPS Program Office / US Investment Accelerator|government|Fab subsidies, Intel equity|Intel/TSMC/Micron/Samsung awards|https://physicalailab.io/en/chips-act-explained-funding-recipients-what-changed/|

#### Energy / power
|constellation|Constellation Energy|energy|Nuclear Crane/Clinton/Calvert Cliffs|835MW Microsoft; 1.1GW Meta|https://enorb.com/articles/nuclear-ppas-data-centres/|
|talen|Talen Energy|energy|Susquehanna nuclear to Amazon|1,920MW full quantity|https://enorb.com/articles/nuclear-ppas-data-centres/|
|vistra|Vistra|energy|Nuclear to Meta/Amazon|Meta 2,609MW largest signed claimed|https://heartipedia.com/page/nuclear-power-deals-for-data-centers|
|entergy|Entergy Louisiana|energy|Gas plants for Meta Hyperion|~2.3GW approved Aug 2025|http://aiinfrastructureledger.com/blog/data-center-power-plant-owners|
|kairos|Kairos Power|energy_tech|SMR for Google/TVA|Up to 500MW, first 2030|https://enorb.com/articles/nuclear-ppas-data-centres/|
|xenergy|X-energy|energy_tech|Xe-100 SMR for Amazon|320MW option 960MW, 2030s|https://enorb.com/articles/nuclear-ppas-data-centres/|
|terrapower_oklo|TerraPower / Oklo|energy_tech|SMR for Meta|Part of Meta up to 6.6GW package Jan 2026|https://en.fairufy.com/2026/12/ai-data-center-power-nuclear-geothermal.html|
|nextera_tva|NextEra / TVA / Georgia Power|energy|Duane Arnold restart, Hermes 2, uprates|615MW Google Duane Arnold|https://heartipedia.com/page/nuclear-power-deals-for-data-centers|

#### Major enterprise / defence adopters
|jpmorgan|JPMorgan Chase|enterprise_adopter|LLM Suite, finance agents|200K daily users claimed; 400+ use cases|https://www.salttechno.ai/datasets/fortune-500-ai-adoption-2026/|
|walmart|Walmart|enterprise_adopter|Retail agents, Azure/NVIDIA|100K+ associates trained claimed|https://www.salttechno.ai/datasets/fortune-500-ai-adoption-2026/|
|morgan_stanley_goldman|Morgan Stanley / Goldman / Citi / Visa|enterprise_adopter|Finance Claude/GPT deployments|Named deployments list|https://market.serviceful.com/archive/index-sep-2-26.html|
|anduril|Anduril|defense_adopter/supplier|Lattice, counter-drone, CCA|Army up to $20B/10yr Mar 2026; $61B val. May 2026 claimed|https://knowlegic.com/articles/how-defense-money-became-ai-fastest-growing-business|
|shield_lockheed|Shield AI / Lockheed Martin / Booz Allen|defense|Autonomy, Llama defence use|—|https://thebostonreport.com/ai-news/defense/|

### 2. Edges — relationships within US ecosystem (core network)
|source|verb|target|detail|date|status|source_url|
|---|---|---|---|---|---|---|
|tsmc|manufactures_for|nvidia,amd,broadcom,qualcomm,apple_si|Phoenix fabs 4nm in production, 3nm 2027, 2nm/A14 planned; Blackwell wafers still CoWoS-packaged Taiwan claimed|2024-2026|active/expanding, $265B official|https://asia.nikkei.com/business/tech/semiconductors/tsmc-to-accelerate-us-expansion-at-265bn-site-with-trump-s-backing|
|sk_hynix,samsung,micron|supplies|nvidia|HBM3E/HBM4 stacks, qualification-gated|2024-2026|active, sold-out claims|https://www.kovaragrid.com/research/hbm-supply-sk-hynix-samsung-micron|
|asml,amat,lam,kla|supplies|tsmc,samsung,micron,intel|Fab equipment ~70% WFE for top-5 incl Tokyo Electron|2025-2026|active|https://www.thecodew.com/2026/11/evergreen-key-players-semiconductor-supply-chain.html|
|nvidia|invests_in+supplies|openai|LOI up to $100B, ≥10GW Vera Rubin from H2 2026; later ~$30B in 2026 round reported|2025-09-22|LOI, final terms unverified in index|https://techxplore.com/news/2025-09-nvidia-invest-billion-openai-chatgpt.pdf|
|amd|supplies+warrant_to|openai|6GW MI450 from H2 2026, warrant up to 160M shares, none vested Sep 2026|2025-10-06|announced|https://fourweekmba.com/ai-openais-chip-deals-compared-26gw-and-who-pays-whom/|
|broadcom|co_designs_supplies|openai|10GW OpenAI-designed accelerators H2 2026-2029, no financial terms|2025-10-13|term sheet|https://fourweekmba.com/ai-openais-chip-deals-compared-26gw-and-who-pays-whom/|
|microsoft|invests_in|openai|$13B committed, ~24-27% as-converted (date varies)|2019-2025|active, restructured Oct 2025|https://l0g.fr/en/analysis/ai-circular-funding-customer-demand/|
|openai|commits_to_buy|azure|$250B incremental Azure, no timetable disclosed|2025-10-28|signed claimed|https://www.outliertechnology.co.uk/ai-market-watch/deals/openai|
|openai|commits_to_buy|oracle|>$300B/5yr, up to 4.5GW Stargate from 2027|2025-07/09|signed reported|https://www.outliertechnology.co.uk/ai-market-watch/deals/openai|
|openai,oracle,softbank,mgx|partners (Stargate)|vantage,crusoe|Up to $500B/10GW US programme, Abilene flagship NVIDIA GB200|2025-01-21|plan, sites expanding Sep 2025|https://www.geekwire.com/2025/microsoft-and-openai-tweak-the-terms-of-their-cloud-deal-enabling-500b-stargate-ai-project/|
|openai|commits_to_buy|aws|$38B/7yr Nov 2025 + $100B/8yr Feb 2026 reported|2025-11|signed reported|https://stockties.com/who-supplies-openai/|
|openai|commits_to_buy|coreweave|~$22.4B cumulative contracts|2025-03 to 09|signed|https://github.com/pq-cybarg/bubble-map/blob/HEAD/research/fin-coreweave-oracle.md|
|amazon|invests_in|anthropic|$8B by 2024 + $5B/up to $25B Apr 2026; ~14.5% at IPO reported|2023-2026|active|https://www.nextfin.ai/en/news/amazon-google-investors-anthropic-965-billion-bet-cef5ee63a8|
|anthropic|commits_to_buy|aws|>$100B/10yr, up to 5GW Trainium|2026-04-20|announced|https://aifundflows.com/company/anthropic/|
|google|invests_in|anthropic|Up to $40B Apr 2026 ($10B cash + $30B contingent); ~13.3% at IPO reported|2026-04|announced|https://www.nextfin.ai/en/news/amazon-google-investors-anthropic-965-billion-bet-cef5ee63a8|
|anthropic|commits_to_buy|gcp/broadcom|TPU capacity ~1GW 2026, ~3.5GW (5GW claimed elsewhere) from 2027; Broadcom TPU supply to Google through 2031|2025-10 / 2026-04|active, GW conflict|https://aimagazine.com/news/inside-broadcom-anthropic-googles-ai-compute-partnership|
|microsoft,nvidia|invests_in|anthropic|$1B / ~$10B private placement at IPO reported; Anthropic commits ≥$47.2B Microsoft compute to 2033|2026-11|reported filing summary|https://www.schwab.wallst.com/schwab/Prospect/research/stocks/news.asp?symbol=MSFT&doc=3200-nL6N46R0WT-7|
|aws,gcp,azure|distributes|anthropic,openai|Claude/GPT via Bedrock/Vertex/Azure marketplaces; ~44% Anthropic rev via clouds claimed|2026|active|https://bestaibroker.com/news/5269160|
|meta_msl|invests_in+hires_from|scale|$14.3B for 49% non-voting, Alexandr Wang joins Meta|2025-06|closed|https://aidigested.com/companies/meta-ai|
|blue_owl|finances|meta_dc|80% Hyperion JV, ~$27B development, Meta 20%|2025-10|closed|https://beinsure.com/news/blackstone-apollo-and-blue-owl-expand-private-credit-financing-for-ai/|
|nvidia|invests_in+backstops|coreweave|~11% stake, $2B Jan 2026, $6.3B unsold-capacity obligation to 2032|2025-09/2026-01|filed claimed|https://sepahsalar.org/research/neoclouds/|
|nvidia|invests_in|nebius,xai,ssi,tml|Nebius $2B Mar 2026; xAI strategic Series E; SSI/TML reported|2026|reported|https://sepahsalar.org/research/neoclouds/|
|microsoft|commits_to_buy|nebius,coreweave,iren,crusoe|Nebius $17.4-19.4B; CoreWeave ~67% 2025 rev from Microsoft|2025|signed|https://olympusservices.net/ai-gpu-clouds-coreweave-vs-nebius-vs-crusoe/|
|apple_si|licenses|deepmind|Gemini-based Apple Foundation Models/Siri, multi-year|2026-01-12|announced|https://www.business-standard.com/amp/technology/tech-news/ai-in-2026-big-tech-business-strategy-competition-126120300771_1.html|
|nvidia|licenses+hires_from|groq|Inference tech licence, founders join NVIDIA|2025-12-24|closed reported, $17 vs $20B conflict|https://www.salientpr.com/blog/ai-infrastructure-companies-where-the-story-is|
|cerebras|supplies|openai|Capacity deal $10B/750MW reported Jan 2026 ($20B elsewhere — conflict)|2026-01|reported|https://tensorcore.si/ai-chip-startups/|
|us_gov|invests_in|intel|9.9% for $8.9B converted CHIPS/Secure Enclave, passive, foundry warrant|2025-08-22|closed|https://compute-monitor.com/deals/intel-usgov|
|nvidia|invests_in+partners|intel|$5B stock, custom x86 for NVIDIA systems + NVLink PCs|2025-09-18|announced|https://promptandpower.com/us-government-intel-stake-9-9-percent-explained/?utm_source=rss&utm_medium=rss&utm_campaign=us-government-intel-stake-9-9-percent-explained|
|bis|regulates|nvidia,amd|H20 licence Apr 2025; H200/MI325X case-by-case, TPP<21,000, US testing, ≤50% US shipments|2026-01-15|in force|https://www.federalregister.gov/documents/full_text/html/2026/01/15/2026-00789.html|
|bis|regulates|openai,anthropic,google|AI Diffusion rescinded formally 19 Nov 2026, remote-access/D:5 rules added|2026-11-19|interim final rule|https://superintelligencelicensing.com/guides/ai-export-controls|
|white_house,doj_ftc,states|regulates|frontier labs|EO preemption push vs CA SB53/NY RAISE; voluntary pre-release access EO14409, no mandatory licensing|2025-2026|contested/active|https://9to5ai.tech/topic/us-ai-policy|
|constellation|powers|microsoft,meta,amazon|Crane 835MW/20yr, Clinton 1.1GW, Calvert Cliffs uprate|2024-2026|signed, mostly not flowing|https://enorb.com/articles/nuclear-ppas-data-centres/|
|talen,vistra,entergy|powers|amazon,meta|Susquehanna 1.92GW, Vistra Meta 2.6GW, Entergy Hyperion gas ~2.3GW|2024-2026|signed/approved|https://heartipedia.com/page/nuclear-power-deals-for-data-centers|
|kairos,xenergy,terrapower_oklo|powers (future)|google,amazon,meta|SMR PPAs 500MW / 320-960MW / Meta 6.6GW package|2024-2026|development, 2030s|https://enorb.com/articles/nuclear-ppas-data-centres/|
|mgx,softbank,qia|invests_in|openai,xai,anthropic,stargate|Sovereign capital into all three labs + Stargate equity ~$7B MGX reported|2025-2026|active|https://aiwiki.ai/wiki/mgx|
|a16z,sequoia,thrive,lightspeed,iconiq|invests_in|openai,anthropic,xai,tml|Mega-round VC, overlapping rival stakes|2025-2026|active|https://www.siliconreport.com/top-ai-venture-capital-firms-ranked-2026-0b165ebd|
|blackstone,apollo,broadcom|finances|anthropic|AI XPV platform $35B initial tranche claimed|2026-06|reported|https://beinsure.com/news/blackstone-apollo-and-blue-owl-expand-private-credit-financing-for-ai/|
|brookfield,nvidia|finances|dc developers|$100B global AI infra programme with KIA|2025-11|announced|https://beinsure.com/news/blackstone-apollo-and-blue-owl-expand-private-credit-financing-for-ai/|
|google|partners/hosts|cmu,stanford|CMU GPU cloud Mar 2025; Stanford HAI-DeepMind challenge|2025|active|https://www.cmu.edu/news/stories/archives/2025/March/google-partnership|
|openai,deepmind,anthropic,meta|hires_from / spinouts|ssi,tml,periodic,reflection|Founder exodus: Sutskever, Murati, Fedus etc.|2024-2026|active|https://www.edgepedia.org/frontier-lab-talent-exodus|
|dod|commits_to_buy|openai,google,xai| $200M prototype ceilings Jul 2025; Anthropic dispute/designation Mar 2026, courts split reported|2025-2026|contested for Anthropic|https://thebostonreport.com/ai-news/defense/|
|palantir,anduril|partners/supplies|dod|Lattice→Maven, Army enterprise deals up to $10B/$20B|2024-2026|active|https://knowlegic.com/articles/how-defense-money-became-ai-fastest-growing-business|
|anthropic,aws,palantir|partners|dod/intelligence|Claude in Palantir AIP on AWS IL6 (Nov 2024), later dispute|2024-2026|status changed 2026|https://claude.ai/public/artifacts/f1c3dd80-a3eb-49eb-9d92-867705526437|
|openai,anthropic,google|supplies|jpmorgan,walmart,morgan_stanley|Enterprise deployments, finance/retail agents|2025-2026|active, ROI unverified|https://market.serviceful.com/archive/index-sep-2-26.html|

## Could not verify / open questions
- **All Dec-2026 figures index-only, mostly secondary.** Primary filings/releases should replace aggregator URLs before publication, especially Anthropic IPO, OpenAI $122B/$1.25T, xAI-SpaceX merger, NVIDIA-Hugging Face, Meta Muse models, Amazon Ergo.
- Conflicts: OpenAI valuation $852B (Mar) vs $1.25T (Nov reported); Anthropic IPO price/valuation/stakes; TSMC Arizona $265B official vs $365B claimed at ceremony; Broadcom-Anthropic 3.5 vs 5GW; Groq $17 vs $20B; Cerebras-OpenAI $10 vs $20B; hyperscaler capex guidance revised repeatedly; cloud share Q2 vs Q3.
- LOI/term-sheet vs signed vs flowing: NVIDIA-OpenAI, Broadcom-OpenAI, Stargate $500B, nuclear SMRs, chip GW deals — status column must be retained in JSON.
- No exhaustive census possible: 128 neolabs claimed by one tracker; enterprise adopters and VC portfolios are representative, not ALL.
- Foreign nodes (TSMC, SK hynix, Samsung, ASML, MGX, SoftBank, QIA) included only where they are load-bearing in US network.

## Sources
All URLs in tables above, read via search index 2026-12-24 (`index`, not verified live). Strongest: Federal Register BIS rule; CMU release. Others secondary trackers/news summaries citing filings/releases.
